"""
Pelican plugin: pubs_split

content/pages/pubs.md holds every publication, grouped under "## YYYY"
headings (written by bin/create_pubs.py). At build time this plugin keeps the
last PUBS_RECENT_YEARS calendar years (including this one) on the pubs page
and moves the older year sections onto the pubs-archive page. Each page gets
a row of year links at the top. The cutoff is computed from the build date,
so years roll into the archive on their own.
"""

import re
from datetime import date

from pelican import signals

YEAR_HEADING = re.compile(r'<h2 id="([^"]+)">')


def year_links(years):
    links = " · ".join(f'<a href="#{y}">{y}</a>' for y in years)
    return f'<p class="pubs-years">{links}</p>\n'


def split(generator):
    pages = {p.slug: p for p in generator.pages}
    current, archive = pages.get("pubs"), pages.get("pubs-archive")
    if current is None:
        return

    recent_years = generator.settings.get("PUBS_RECENT_YEARS", 5)
    cutoff = date.today().year - recent_years + 1

    html = current._content
    starts = [m.start() for m in YEAR_HEADING.finditer(html)]
    if not starts:
        return
    intro = html[: starts[0]]
    sections = [html[a:b] for a, b in zip(starts, starts[1:] + [len(html)])]

    def is_old(section):
        key = YEAR_HEADING.match(section).group(1)
        return key.isdigit() and int(key) < cutoff

    keep = [s for s in sections if not is_old(s)]
    old = [s for s in sections if is_old(s)]
    ids = lambda secs: [YEAR_HEADING.match(s).group(1) for s in secs]

    current._content = intro + year_links(ids(keep)) + "".join(keep)
    if archive is not None:
        archive._content += year_links(ids(old)) + "".join(old)


def register():
    signals.page_generator_finalized.connect(split)
