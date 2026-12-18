from types import SimpleNamespace
from app.fit_engine import recommend

def test_missing_measurements_abstains():
    p=SimpleNamespace(category="tshirts")
    r=recommend(p,[],{})
    assert r.status=="needs_measurements"
    assert r.body_size is None

def test_no_chart_abstains():
    p=SimpleNamespace(category="tshirts")
    r=recommend(p,[],{"chest":90})
    assert r.status=="no_chart"

def test_body_chart_match():
    p=SimpleNamespace(category="tshirts")
    rows=[SimpleNamespace(size_label="S",measurement_basis="body",chest_min_cm=84,chest_max_cm=92,
                           waist_min_cm=None,waist_max_cm=None,hip_min_cm=None,hip_max_cm=None)]
    r=recommend(p,rows,{"chest":90})
    assert r.body_size=="S"
    assert r.status=="matched"
