const BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
let csrf = "";
export async function api(path:string, options:RequestInit={}) {
 const method=(options.method||"GET").toUpperCase();
 if (["POST","PUT","DELETE","PATCH"].includes(method) && !csrf) {
   const token=await fetch(`${BASE}/auth/csrf`,{credentials:"include"}).then(r=>r.json());
   csrf=token.csrf_token;
 }
 const headers:Record<string,string>={"Content-Type":"application/json",...(options.headers as Record<string,string>||{})};
 if (csrf && ["POST","PUT","DELETE","PATCH"].includes(method)) headers["X-CSRF-Token"]=csrf;
 const res=await fetch(`${BASE}${path}`,{...options,headers,credentials:"include"});
 const data=await res.json().catch(()=>({detail:"Unexpected server response"}));
 if (!res.ok) throw new Error(data.detail||"Request failed");
 if (data.csrf_token) csrf=data.csrf_token;
 return data;
}
