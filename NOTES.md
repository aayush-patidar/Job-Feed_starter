# Notes

- **What broke:** `normalize_city` was case-sensitive on aliases, `min_years` returned the highest number (`nums[-1]`) instead of the lowest, `dedupe` was case-sensitive and didn't strip URL tracking params, and `pytest -q` lacked `pythonpath = ["."]`.
- **Fixes:** Updated `normalize_city` to collapse spaces and lowercase for alias lookup, `min_years` to return `min(...)`, `dedupe` to normalize `company`/`title`/`city` and strip `?query` from `url`, and added `pyproject.toml`.
- **New functionality:** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` and exposed `GET /jobs` (`city`, `q`, `fresher_only`) sorted newest first by `posted_on` in `jobfeed/api.py`.
- **Tests & verification:** Added `tests/test_search.py` and `tests/test_api.py` (all 11 tests pass via `pytest -q`) and verified `/jobs`, `/jobs?city=Pune`, `/jobs?city=Pune&q=analyst`, `/jobs?fresher_only=false`, and `/docs` locally with `uvicorn`.
- **Discarded:** Nothing was removed or discarded; existing tests in `tests/test_feed.py` were kept untouched.
