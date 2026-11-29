"""Writes each city's Trends page from the Chicago one (docs/trends/index.html is the template: edit it, then run
this; city_pages.py runs it too). Every swap must match exactly once, so a template edit can't silently break a city."""
from __future__ import annotations

import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

PAGES = {
    "sf": [
        ('data-city="chicago"', 'data-city="sf"'),
        ("<title>Chicago 311 trends by neighborhood · CityMoods</title>", "<title>San Francisco 311 trends by neighborhood · CityMoods</title>"),
        ('content="A year of Chicago 311 requests by community area.', 'content="A year of San Francisco 311 requests by neighborhood.'),
        ('content="Chicago 311 trends, neighborhood by neighborhood"', 'content="San Francisco 311 trends, neighborhood by neighborhood"'),
        ("content=\"A year of 311 requests across Chicago's 77 community areas.", "content=\"A year of 311 requests across San Francisco's 41 neighborhoods."),
        ('content="https://citymoods311.com/trends/"', 'content="https://citymoods311.com/trends/sf/"'),
        ('content="https://citymoods311.com/share/chicago.png"', 'content="https://citymoods311.com/share/sf.png"'),
        ('id="t-kicker">Chicago · 311 trends<', 'id="t-kicker">San Francisco · 311 trends<'),
        ('<a href="/trends/" aria-current="page">Chicago</a><a href="/trends/sf/">San Francisco</a>',
         '<a href="/trends/">Chicago</a><a href="/trends/sf/" aria-current="page">San Francisco</a>'),
        ("<h1>What Chicago reports, neighborhood by neighborhood.</h1>", "<h1>What San Francisco reports, neighborhood by neighborhood.</h1>"),
        ("come up most in each Chicago neighborhood", "come up most in each San Francisco neighborhood"),
        ("A request type (rats, potholes, tree trims)", "A request type (street cleaning, graffiti, noise)"),
        ('aria-label="Map of Chicago community areas shaded', 'aria-label="Map of San Francisco neighborhoods shaded'),
        (">Show all 77<", ">Show all 41<"),
        ("Counts come from the City of Chicago's 311 open data, counted by community area on the city's portal",
         "Counts come from San Francisco's 311 open data, counted by neighborhood on the city's portal"),
        ("Requests about people, such as wage or housing complaints, aren't included.", "Requests about people aren't included."),
        ("Population: U.S. Census Bureau American Community Survey 5-year estimates.",
         "Population: U.S. Census Bureau American Community Survey 5-year estimates, as published by SF's Department of Public Health."),
        ("they count requests the city marked completed,", "they count requests the city marked closed,"),
        (re.compile(r"<footer>.*?</footer>", re.S),
         '<footer>\n  <p>Data: <a href="https://data.sfgov.org/City-Infrastructure/311-Cases/vw6y-z8j6">SF 311 Cases</a>, '
         '<a href="https://data.sfgov.org/Geographic-Locations-and-Boundaries/Analysis-Neighborhoods/j2bu-swwd">Analysis Neighborhoods</a> and '
         '<a href="https://data.sfgov.org/d/35v5-seg9">population estimates by neighborhood</a>, from DataSF. '
         'CityMoods is independent and not affiliated with the City and County of San Francisco.</p>\n</footer>'),
    ],
}


def main():
    src = (DOCS / "trends" / "index.html").read_text()
    for key, swaps in PAGES.items():
        page = src
        for a, b in swaps:
            if isinstance(a, re.Pattern):
                page, n = a.subn(lambda m: b, page)
            else:
                n = page.count(a)
                page = page.replace(a, b)
            if n != 1:
                raise SystemExit(f"Trends page {key}: expected one match for {a!r}, found {n}")
        out = DOCS / "trends" / key / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page)
        print("wrote", out.relative_to(DOCS.parent))


if __name__ == "__main__":
    main()
