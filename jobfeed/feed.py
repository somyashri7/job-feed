"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit


CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def clean_url(url):
    """Drop ?utm_source=... and #fragments plus a trailing slash, so the same link compares equal."""
    u = urlsplit(url.strip())
    return (u.netloc + u.path).lower().rstrip("/")


def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city + link (ignoring case and tracking params)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].lower().strip(),
             j["title"].lower().strip(),
             normalize_city(j["city"]).lower(),
             clean_url(j["url"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]
