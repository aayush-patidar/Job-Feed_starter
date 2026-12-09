from jobfeed.feed import dedupe


def test_dedupe_same_job_different_urls():
    a = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "  acme   labs ", "title": "DATA ANALYST", "city": "pune", "url": "https://y/2"}
    assert len(dedupe([a, b])) == 1
