from pathlib import Path
from jobfeed.feed import load, search, fresher_feed

JOBS = load(str(Path(__file__).parent.parent / "data" / "jobs.json"))


def test_default_is_fresher_only_and_newest_first():
    r = search(JOBS)
    assert r
    assert r == sorted(r, key=lambda j: j["posted_on"], reverse=True)
    assert len(r) == len(fresher_feed(JOBS))


def test_city_filter_uses_aliases_and_ignores_case():
    assert {j["city"] for j in search(JOBS, city="bangalore")} == {"Bengaluru"}
    assert {j["city"] for j in search(JOBS, city="PUNE")} == {"Pune"}


def test_role_contains_ignores_case():
    r = search(JOBS, role_contains="ANALYST")
    assert r
    assert all("analyst" in j["title"].lower() for j in r)


def test_fresher_only_false_returns_more_and_input_is_untouched():
    before = [dict(j) for j in JOBS]
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
    assert JOBS == before


def test_no_match_returns_empty_list():
    assert search(JOBS, city="Atlantis") == []


    

def test_endpoint():
    from app import create_app
    c = create_app(JOBS).test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    assert r.get_json() == search(JOBS, city="Pune", role_contains="analyst")
    assert c.get("/health").get_json() == {"status": "ok"}

    

def test_home_route():
    from app import create_app
    r = create_app(JOBS).test_client().get("/")
    assert r.status_code == 200