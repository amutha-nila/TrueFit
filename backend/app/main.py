import uuid, time, re
from collections import defaultdict, deque
from datetime import datetime, timezone
from fastapi import FastAPI, Depends, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.config import settings
from app.db import get_db, SessionLocal, engine, Base
from app.models import User, BodyProfile, Measurement, FitPreference, Product, SizeChartRow, Recommendation, FitFeedback
from app.schemas import Credentials, ProfileCreate, MeasurementInput, PreferenceInput, RecommendInput, FeedbackInput
from app.security import hash_password, verify_password, make_session, read_session, make_csrf, valid_csrf
from app.fit_engine import recommend

app = FastAPI(title="TrueFit API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",") if x.strip()],
                   allow_credentials=True, allow_methods=["GET","POST","PUT","DELETE"], allow_headers=["Content-Type","X-CSRF-Token"])

login_attempts = defaultdict(deque)
ALLOWED_MEASUREMENTS = {"chest", "waist", "hip", "shoulder", "inseam", "underbust"}
ALLOWED_CATEGORIES = {"tops","shirts","tshirts","bottoms","jeans","dresses","innerwear","outerwear","activewear"}

@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Cache-Control"] = "no-store" if request.url.path.startswith("/auth") else "no-cache"
    return response

@app.get("/health")
def health():
    return {"status":"ok", "service":"truefit-api"}

def current_user(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("tf_session")
    uid = read_session(token) if token else None
    user = db.get(User, uuid.UUID(uid)) if uid else None
    if not user:
        raise HTTPException(401, "Authentication required")
    return user

def require_csrf(request: Request):
    token = request.headers.get("X-CSRF-Token", "")
    cookie_token = request.cookies.get("tf_csrf", "")
    if not token or token != cookie_token or not valid_csrf(token):
        raise HTTPException(403, "CSRF validation failed")

@app.post("/auth/register", status_code=201)
def register(data: Credentials, response: Response, db: Session = Depends(get_db)):
    email = data.email.strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise HTTPException(422, "Enter a valid email address")
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(409, "An account with this email already exists")
    user = User(email=email, password_hash=hash_password(data.password))
    db.add(user); db.commit(); db.refresh(user)
    csrf = make_csrf()
    response.set_cookie("tf_session", make_session(str(user.id)), httponly=True, secure=settings.cookie_secure,
                        samesite="lax", max_age=settings.session_ttl_hours*3600, path="/")
    response.set_cookie("tf_csrf", csrf, httponly=False, secure=settings.cookie_secure,
                        samesite="lax", max_age=settings.session_ttl_hours*3600, path="/")
    return {"id":str(user.id), "email":user.email, "csrf_token":csrf}

@app.post("/auth/login")
def login(data: Credentials, request: Request, response: Response, db: Session = Depends(get_db)):
    ip = request.client.host if request.client else "unknown"
    now = time.time(); q = login_attempts[ip]
    while q and now-q[0] > 900: q.popleft()
    if len(q) >= settings.login_rate_limit:
        raise HTTPException(429, "Too many login attempts. Try again later.")
    email = data.email.strip().lower()
    user = db.scalar(select(User).where(User.email == email))
    if not user or not verify_password(user.password_hash, data.password):
        q.append(now)
        raise HTTPException(401, "Invalid email or password")
    q.clear()
    csrf = make_csrf()
    response.set_cookie("tf_session", make_session(str(user.id)), httponly=True, secure=settings.cookie_secure,
                        samesite="lax", max_age=settings.session_ttl_hours*3600, path="/")
    response.set_cookie("tf_csrf", csrf, httponly=False, secure=settings.cookie_secure,
                        samesite="lax", max_age=settings.session_ttl_hours*3600, path="/")
    return {"id":str(user.id), "email":user.email, "csrf_token":csrf}

@app.post("/auth/logout")
def logout(response: Response, request: Request, user: User = Depends(current_user)):
    require_csrf(request)
    response.delete_cookie("tf_session", path="/")
    response.delete_cookie("tf_csrf", path="/")
    return {"ok":True}

@app.get("/auth/me")
def me(user: User = Depends(current_user)):
    return {"id":str(user.id), "email":user.email}

@app.get("/auth/csrf")
def csrf(request: Request):
    token = request.cookies.get("tf_csrf")
    if not token or not valid_csrf(token):
        token = make_csrf()
    response = JSONResponse({"csrf_token":token})
    response.set_cookie("tf_csrf", token, httponly=False, secure=settings.cookie_secure, samesite="lax", path="/")
    return response

@app.post("/profiles", status_code=201)
def create_profile(data: ProfileCreate, request: Request, db: Session=Depends(get_db), user: User=Depends(current_user)):
    require_csrf(request)
    p = BodyProfile(user_id=user.id, name=data.name, height_cm=data.height_cm)
    db.add(p); db.commit(); db.refresh(p)
    return {"id":str(p.id), "name":p.name, "height_cm":p.height_cm}

@app.get("/profiles")
def list_profiles(db: Session=Depends(get_db), user: User=Depends(current_user)):
    rows = db.scalars(select(BodyProfile).where(BodyProfile.user_id==user.id)).all()
    return [{"id":str(p.id),"name":p.name,"height_cm":p.height_cm} for p in rows]

@app.put("/profiles/{profile_id}/measurements")
def save_measurements(profile_id: uuid.UUID, data: MeasurementInput, request: Request, db: Session=Depends(get_db), user: User=Depends(current_user)):
    require_csrf(request)
    profile = db.scalar(select(BodyProfile).where(BodyProfile.id==profile_id, BodyProfile.user_id==user.id))
    if not profile: raise HTTPException(404, "Profile not found")
    if not data.values_cm or len(data.values_cm)>len(ALLOWED_MEASUREMENTS): raise HTTPException(422, "Invalid measurement set")
    for key, value in data.values_cm.items():
        if key not in ALLOWED_MEASUREMENTS or not 10 <= value <= 250: raise HTTPException(422, f"Invalid measurement: {key}")
        row = db.scalar(select(Measurement).where(Measurement.profile_id==profile_id, Measurement.key==key))
        if row: row.value_cm=value
        else: db.add(Measurement(profile_id=profile_id,key=key,value_cm=value))
    db.commit()
    return {"saved":list(data.values_cm.keys()),"unit":"cm"}

@app.get("/profiles/{profile_id}/measurements")
def get_measurements(profile_id: uuid.UUID, db: Session=Depends(get_db), user: User=Depends(current_user)):
    profile = db.scalar(select(BodyProfile).where(BodyProfile.id==profile_id, BodyProfile.user_id==user.id))
    if not profile: raise HTTPException(404, "Profile not found")
    rows = db.scalars(select(Measurement).where(Measurement.profile_id==profile_id)).all()
    return {"profile_id": str(profile_id), "values_cm": {row.key: row.value_cm for row in rows}, "unit": "cm"}

@app.put("/profiles/{profile_id}/preferences")
def save_preference(profile_id: uuid.UUID, data: PreferenceInput, request: Request, db: Session=Depends(get_db), user: User=Depends(current_user)):
    require_csrf(request)
    if data.category not in ALLOWED_CATEGORIES: raise HTTPException(422, "Unsupported category")
    profile=db.scalar(select(BodyProfile).where(BodyProfile.id==profile_id,BodyProfile.user_id==user.id))
    if not profile: raise HTTPException(404,"Profile not found")
    row=db.scalar(select(FitPreference).where(FitPreference.profile_id==profile_id,FitPreference.category==data.category))
    if row: row.fit=data.fit
    else: db.add(FitPreference(profile_id=profile_id,category=data.category,fit=data.fit))
    db.commit()
    return {"category":data.category,"fit":data.fit}

@app.get("/products")
def products(db: Session=Depends(get_db)):
    rows=db.scalars(select(Product).limit(100)).all()
    return [{"id":str(p.id),"brand":p.brand,"name":p.name,"category":p.category,"subcategory":p.subcategory,"cut":p.cut,"source_status":p.source_status} for p in rows]

@app.post("/products/identify")
def identify_product(payload: dict):
    # URL is treated as an identifier only; never fetched server-side (SSRF protection).
    url=str(payload.get("url",""))
    if len(url)>2048 or not url.startswith(("https://","http://")):
        raise HTTPException(422,"Provide a valid http(s) product URL")
    return {"status":"manual_match_required","message":"No retailer adapter is configured. Search the catalogue or confirm product details.","url":url}

@app.post("/recommendations")
def create_recommendation(data: RecommendInput, request: Request, db: Session=Depends(get_db), user: User=Depends(current_user)):
    require_csrf(request)
    profile=db.scalar(select(BodyProfile).where(BodyProfile.id==data.profile_id,BodyProfile.user_id==user.id))
    if not profile: raise HTTPException(404,"Profile not found")
    product=db.get(Product,data.product_id)
    if not product: raise HTTPException(404,"Product not found")
    measurements={m.key:m.value_cm for m in db.scalars(select(Measurement).where(Measurement.profile_id==profile.id)).all()}
    pref=db.scalar(select(FitPreference).where(FitPreference.profile_id==profile.id,FitPreference.category==product.category))
    rows=db.scalars(select(SizeChartRow).where(SizeChartRow.product_id==product.id)).all()
    result=recommend(product,rows,measurements,pref.fit if pref else "regular")
    rec=Recommendation(user_id=user.id,profile_id=profile.id,product_id=product.id,body_size=result.body_size,
                       preferred_size=result.preferred_size,status=result.status,explanation=result.explanation)
    db.add(rec); db.commit(); db.refresh(rec)
    return {"id":str(rec.id),"body_size":rec.body_size,"preferred_size":rec.preferred_size,"status":rec.status,"explanation":rec.explanation}

@app.post("/recommendations/{recommendation_id}/feedback", status_code=201)
def feedback(recommendation_id: uuid.UUID, data: FeedbackInput, request: Request, db: Session=Depends(get_db), user: User=Depends(current_user)):
    require_csrf(request)
    rec=db.scalar(select(Recommendation).where(Recommendation.id==recommendation_id,Recommendation.user_id==user.id))
    if not rec: raise HTTPException(404,"Recommendation not found")
    item=FitFeedback(recommendation_id=rec.id,user_id=user.id,outcome=data.outcome,comment=data.comment)
    db.add(item); db.commit()
    return {"saved":True}

def seed_demo():
    if settings.database_url.startswith("sqlite"):
        Base.metadata.create_all(engine)
    with SessionLocal() as db:
        if db.scalar(select(Product).limit(1)): return
        p=Product(brand="TrueFit Demo",name="Everyday Cotton T-shirt",category="tshirts",subcategory="t-shirt",cut="regular",region="INT",source_status="synthetic_demo")
        db.add(p); db.flush()
        for label, lo, hi in [("S",84,92),("M",92,100),("L",100,108)]:
            db.add(SizeChartRow(product_id=p.id,size_label=label,chest_min_cm=lo,chest_max_cm=hi,measurement_basis="body"))
        db.commit()

@app.on_event("startup")
def startup():
    seed_demo()
