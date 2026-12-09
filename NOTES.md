# NOTES
**What broke:** (1) `normalize_city` looked up aliases case-sensitively, so "Bangalore" never became Bengaluru. (2) `min_years` took the last number in a range, so "0-2 yrs" read as 2 and freshers were dropped. (3) `dedupe` compared raw text, so different capitalisation or `?utm_source=` links counted as different posts.
**What I changed:** lowercase alias lookup; `min()` of the numbers; dedupe key = lowercased company + title + normalised city + URL without tracking params. The original tests are untouched.
**Backend track:** `search(jobs, city, role_contains, fresher_only=True)` returns newest first and does not change the input. Flask `GET /jobs?city=Pune&q=analyst` returns a JSON list (`fresher_only=false` is an extra option).
**Judgment call:** the docstring said company+title+city is a duplicate, but with only 8 companies that merges different posts (a fresher and a 5+ year role), so I added the URL to the key. 325 posts became 300, and 206 are fresher.
**Threw away:** the frontend track (I did one track), and a plain company+title+city dedupe.
**Could not do:** deploy (only tested locally, Procfile and requirements.txt included). Dates are not parsed, ISO strings sort correctly as text. Odd data like a "Senior" role marked Fresher is left as it is. I also added a small `pytest.ini` so `pytest` can import the package.
