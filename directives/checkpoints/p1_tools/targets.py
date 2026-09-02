#!/usr/bin/env python3
"""P-1: the exact set every measurement runs over, and the six queries that define success.

One file so the before-run and the after-run cannot drift apart (B3-L8). Nothing
here is a sample: the page types are the seven shapes the site publishes, and the
queries are the four the brief names plus the two Kaushik added at the P-1 lock.
"""
from __future__ import annotations

# The seven page shapes. Every distinct template on the site is here, so a defect
# that lives in one template cannot hide behind another template's pass (L1).
# `nl` and `en` are paths, always with the trailing slash the server serves.
PAGE_TYPES = [
    ("home",       "/",                        "/en/"),
    ("product",    "/spanplafond/",            "/en/stretch-ceiling/"),
    ("branch",     "/branches/zwembad/",       "/en/sectors/swimming-pool/"),
    ("project",    "/zwembad-aquamar-katwijk/", "/en/references/zwembad-aquamar-katwijk/"),
    ("references", "/referenties/",            "/en/references/"),
    ("faq",        "/faq/",                    "/en/faq/"),
    ("contact",    "/contact/",                "/en/contact/"),
]

# The six queries, locked at P1-3. Four branches, both languages, and every one of
# them has real projects behind it in content/projects.json.
#
# `page` is the page on the NEW site that should win the query. `legacy` is the
# closest page on the live spandesign.nl, which is what Michael has today and
# therefore what the before/after is measured against. A legacy value of None
# means the old site has no page for that query at all, which is itself a finding.
QUERIES = [
    {
        "id": "spanplafond-zwembad",
        "query": "spanplafond zwembad",
        "lang": "nl",
        "intent": "Wie levert spanplafonds voor zwembaden in Nederland, en wat kost het aan onderhoud?",
        "page": "/branches/zwembad/",
        "legacy": "https://spandesign.nl/spanplafond/",
    },
    {
        "id": "akoestisch-kantoor",
        "query": "akoestisch plafond kantoor",
        "lang": "nl",
        "intent": "Welk plafond haalt de galm uit een kantoor of vergaderruimte?",
        "page": "/branches/kantoor/",
        "legacy": "https://spandesign.nl/akoestische-oplossingen/",
    },
    {
        "id": "akoestisch-school",
        "query": "akoestisch plafond school",
        "lang": "nl",
        "intent": "Wat doe je aan galm in een klaslokaal of aula?",
        "page": "/branches/school/",
        "legacy": "https://spandesign.nl/akoestische-oplossingen/",
    },
    {
        "id": "spanplafond-hotel",
        "query": "spanplafond hotel",
        "lang": "nl",
        "intent": "Wie maakt spanplafonds voor hotels, restaurants en horeca?",
        "page": "/branches/hotel-horeca/",
        "legacy": "https://spandesign.nl/spanplafond/",
    },
    {
        "id": "stretch-ceiling-pool",
        "query": "stretch ceiling swimming pool",
        "lang": "en",
        "intent": "Who supplies stretch ceilings for swimming pools in the Netherlands?",
        "page": "/en/sectors/swimming-pool/",
        "legacy": None,
    },
    {
        "id": "acoustic-ceiling-office",
        "query": "acoustic ceiling office",
        "lang": "en",
        "intent": "What ceiling fixes echo in an office?",
        "page": "/en/sectors/office/",
        "legacy": None,
    },
]

# The two crawlers whose access decides whether the site can be quoted at all.
# Named rather than wildcarded, because robots.ts names them and a check that
# does not use the same token is not checking the same rule.
AI_AGENTS = {
    "GPTBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; +https://openai.com/gptbot",
    "ClaudeBot": "Mozilla/5.0 (compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "PerplexityBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot",
}

# Which @type each page shape must publish, and which fields make that type
# eligible for a rich result. Google ignores a node that parses but lacks the
# required fields, so "the block is present" is not the measurement.
REQUIRED_SCHEMA = {
    "home":       {"WebSite": ["name", "url"], "LocalBusiness": ["name", "address", "telephone", "url"]},
    "product":    {"Service": ["name", "provider", "areaServed"], "BreadcrumbList": ["itemListElement"]},
    "branch":     {"Service": ["name", "provider", "areaServed"], "BreadcrumbList": ["itemListElement"]},
    "project":    {"CreativeWork": ["name"], "BreadcrumbList": ["itemListElement"]},
    "references": {"BreadcrumbList": ["itemListElement"]},
    "faq":        {"FAQPage": ["mainEntity"], "BreadcrumbList": ["itemListElement"]},
    "contact":    {"BreadcrumbList": ["itemListElement"]},
}
