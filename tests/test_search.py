from jobfeed.feed import search

SAMPLE_JOBS = [
    {"id": "1", "title": "Data Analyst", "company": "Acme", "city": "bangalore", "experience": "0-2 yrs"},
    {"id": "2", "title": "Senior Data Analyst", "company": "Beta", "city": "Bengaluru", "experience": "4-6 yrs"},
    {"id": "3", "title": "Frontend Developer", "company": "Gamma", "city": "PUNE", "experience": "Fresher"},
    {"id": "4", "title": "Business Analyst", "company": "Delta", "city": "pune", "experience": "1-3 years"},
]


def test_search_fresher_only_default():
    res = search(SAMPLE_JOBS)
    assert [j["id"] for j in res] == ["1", "3", "4"]


def test_search_by_city_case_and_alias():
    res = search(SAMPLE_JOBS, city="Bangalore", fresher_only=False)
    assert [j["id"] for j in res] == ["1", "2"]
    assert all(j["city"] == "Bengaluru" for j in res)


def test_search_by_role_contains():
    res = search(SAMPLE_JOBS, role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in res] == ["1", "2", "4"]


def test_search_combined_filters():
    res = search(SAMPLE_JOBS, city="Pune", role_contains="ANALYST", fresher_only=True)
    assert [j["id"] for j in res] == ["4"]


def test_search_does_not_mutate_input():
    original = [dict(j) for j in SAMPLE_JOBS]
    _ = search(SAMPLE_JOBS, city="bangalore")
    assert SAMPLE_JOBS == original
