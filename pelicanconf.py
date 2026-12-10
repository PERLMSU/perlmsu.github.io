from datetime import date, timedelta

AUTHOR = "PERL"
SITENAME = "PERL@MSU"
SITEURL = ""
SITELOGO = ""

SITE_DESCRIPTION = """
We study how students learn physics and engage in physics practice, from pre-college to post-graduate.
<br><br>
Want to hear about our seminars, or interested in joining us?<br>
See <a href="/getting-involved/">Connect with the Group</a> or<br>
email us at <a href="mailto:perl@msu.edu">perl@msu.edu</a>.
"""

# Theme choice: "msu" or "cerl"
COLOR_SCHEME = "msu"

PATH = "content"
PAGE_PATHS = ["pages"]
ARTICLE_PATHS = ["posts"]
ARTICLE_URL = "news/{date:%Y}/{slug}/"
ARTICLE_SAVE_AS = "news/{date:%Y}/{slug}/index.html"

DIRECT_TEMPLATES = ["news", "news_archive"]
NEWS_SAVE_AS = "news/index.html"
NEWS_ARCHIVE_SAVE_AS = "news/archive/index.html"

# /news/ lists posts from the last NEWS_RECENT_DAYS days; older posts are
# listed at /news/archive/. The cutoff is computed from the build date, and the
# deploy workflow rebuilds weekly, so posts roll into the archive on their own.
NEWS_RECENT_DAYS = 365
NEWS_CUTOFF = date.today() - timedelta(days=NEWS_RECENT_DAYS)


def news_recent(articles):
    return [a for a in articles if a.date.date() >= NEWS_CUTOFF]


def news_archived(articles):
    return [a for a in articles if a.date.date() < NEWS_CUTOFF]


JINJA_FILTERS = {"news_recent": news_recent, "news_archived": news_archived}

# /pubs/ lists the last PUBS_RECENT_YEARS calendar years (including this one);
# older years are moved to /pubs/archive/ by plugins/pubs_split.
PUBS_RECENT_YEARS = 5

STATIC_PATHS = ["assets"]

TIMEZONE = "America/Detroit"
DEFAULT_LANG = "en"

THEME = "themes"

# Each item is (label, url) or (label, url, [(label, url), ...]) for a dropdown
MENUITEMS = [
    ("Home", "/"),
    ("People", "/people/", [
        ("Current Members", "/people/"),
        ("Alumni", "/people/alumni/"),
        ("Community Partnerships", "/people/partnerships/"),
    ]),
    ("Research", "/research/areas/", [
        ("Research Areas", "/research/areas/"),
        ("Research Projects", "/research/projects/"),
        ("Curriculum & Pedagogy", "/research/curriculum/"),
    ]),
    ("News", "/news/", [
        ("Recent News", "/news/"),
        ("News Archive", "/news/archive/"),
    ]),
    ("PERL Seminar", "/seminar/", [
        ("Seminar Schedule", "/seminar/"),
        ("Speaker Information", "/seminar/speakers/"),
        ("Past Speakers", "/seminar/past/"),
    ]),
    ("Publications", "/pubs/", [
        ("Current Publications", "/pubs/"),
        ("Publications Archive", "/pubs/archive/"),
        ("Dissertations", "/pubs/dissertations/"),
    ]),
    ("Getting Involved", "/getting-involved/", [
        ("Prospective PhD Students", "/getting-involved/phd/"),
        ("Current Positions", "/getting-involved/positions/"),
        ("Connect with the Group", "/getting-involved/"),
    ]),
    ("Resources", "/resources/"),
]

PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

# Disable blog/feed features
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
DEFAULT_PAGINATION = False

# Suppress unused output
ARCHIVES_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
AUTHOR_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""
CATEGORY_SAVE_AS = ""
TAGS_SAVE_AS = ""
TAG_SAVE_AS = ""
INDEX_SAVE_AS = ""

PLUGIN_PATHS = ["plugins"]
PLUGINS = ["pelican.plugins.sitemap", "accessible_tables", "pubs_split"]

SITEMAP = {
    "format": "xml",
    "priorities": {"articles": 0.6, "indexes": 0.6, "pages": 0.8},
    "changefreqs": {"articles": "monthly", "indexes": "weekly", "pages": "monthly"},
}

TYPOGRIFY = True

MARKDOWN = {
    "extensions": [
        "markdown.extensions.toc",
        "markdown.extensions.tables",
        "markdown.extensions.fenced_code",
        "markdown.extensions.footnotes",
        "markdown.extensions.abbr",
    ],
    "extension_configs": {
        "markdown.extensions.toc": {
            "anchorlink": False,
        },
    },
    "output_format": "html5",
}
