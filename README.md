# job-feed

A small Python job feed for freshers, built for the Pehla Kadam hiring task. It cleans 325 fictional job posts (data/jobs.json) and serves a fresher-only feed.

## What is here
- jobfeed/feed.py: cleaning and filtering (normalize_city, min_years, is_fresher, dedupe, fresher_feed) and search(jobs, city=None, role_contains=None, fresher_only=True)
- app.py: Flask API, GET /jobs?city=Pune&q=analyst
- tests/: the original tests (unchanged) and my own tests for search and the API
- NOTES.md: what broke, what I changed, what I threw away, and what I could not do
Live API: https://job-feed-sn59.onrender.com
Example: https://job-feed-sn59.onrender.com/jobs?city=Pune&q=analyst
