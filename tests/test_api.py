from fastapi.testclient import TestClient

from jobfeed.api import app
from jobfeed.feed import is_fresher

client = TestClient(app)


def test_get_jobs_default_fresher_and_sorted_newest_first():
    res = client.get("/jobs")
    assert res.status_code == 200
    data = res.json()
    assert len(data) > 0
    assert all(is_fresher(j) for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_filter_by_city_and_query():
    res = client.get("/jobs?city=Pune&q=analyst")
    assert res.status_code == 200
    data = res.json()
    assert len(data) > 0
    for j in data:
        assert j["city"] == "Pune"
        assert "analyst" in j["title"].lower()
        assert is_fresher(j)


def test_get_jobs_fresher_only_false():
    fresher_res = client.get("/jobs?fresher_only=true").json()
    all_res = client.get("/jobs?fresher_only=false").json()
    assert len(all_res) > len(fresher_res)
