#!/usr/bin/env python3
"""
Phase 7B: assemble clean public/ with build-time HTML inlining.
Preserves Seward/Kenai content; strips RED/AMBER cross-port imagery.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public"
DOMAIN = "https://sewardshoreexcursion.com"
SITE = "Seward Shore Excursions"
EMAIL = "hello@sewardshoreexcursion.com"
DATE = "2026-09-16"

# Only verified unique Seward assets deploy
OK_IMAGES = {"fishing.png", "sealife-center.png", "ATTRIBUTION.md"}

# Contaminated filenames (with optional ?v=) — strip from heroes / remove from content
BAD_IMAGE_NAMES = {
    "hero-seward.png",
    "intro.png",
    "kenai-fjords.png",
    "glacier-wildlife-cruise.png",
    "exit-glacier.png",
    "anchorage-transfer.png",
    "best-seward-excursions.png",
    "best-time.png",
    "dog-sled.png",
    "enquire.png",
    "faq.png",
    "planner.png",
    "real-alaska.png",
    "schedule.png",
    "seward-cruise-port.png",
    "seward-scenic.png",
    "seward-wildlife.png",
    "things.png",
    "whittier-comparison.png",
}

NEUTRAL_HERO_BG = (
    "linear-gradient(135deg, rgba(12, 74, 110, 0.92) 0%, "
    "rgba(8, 145, 178, 0.88) 52%, rgba(15, 118, 110, 0.85) 100%)"
)

CTR: dict[str, tuple[str, str]] = {
    "": (
        "Seward Shore Excursions | Kenai Fjords & Cruise Port Tours",
        "Independent Seward shore excursion guide — Kenai Fjords wildlife cruises, Exit Glacier, transfers and cruise-day planning for Resurrection Bay.",
    ),
    "seward-cruise-ship-schedule": (
        "Seward Cruise Ship Schedule | Port-Day Timing Guide",
        "Seward cruise ship schedule guidance for excursion timing — how port calls work, return buffers and planning tips. Verify your ship documents for exact times.",
    ),
    "dog-sled-experience": (
        "Dog Sled Experience Seward | Kenai Peninsula Excursion Guide",
        "Plan a Seward dog sled experience for cruise day or land stay — kennel visits, mushing heritage and fit with Kenai Fjords itineraries.",
    ),
    "things-to-do-in-seward-from-a-cruise-ship": (
        "Things to Do in Seward from a Cruise Ship | Port Day Ideas",
        "Cruise-day things to do in Seward — Kenai Fjords, Exit Glacier, SeaLife Center and schedule-safe sample timelines.",
    ),
    "best-seward-shore-excursions": (
        "Best Seward Shore Excursions | Compare Cruise-Day Options",
        "Compare the best Seward shore excursions — Kenai Fjords wildlife cruises, Exit Glacier, fishing, transfers and more for Alaska cruise passengers.",
    ),
    "enquire": (
        "Enquire About Seward Shore Excursions",
        "Enquire about Seward shore excursions — share cruise dates and interests. Enquiry-only planning help, no online checkout.",
    ),
}

PAGES: list[dict] = [
    {"slug": "", "content": "home.html", "hero": "hero-home.html", "data_page": "home", "name": "Home", "trust": True},
    {"slug": "best-seward-shore-excursions", "content": "best-seward-shore-excursions.html", "hero": "hero-best.html", "data_page": "excursions", "name": "Best Excursions", "trust": True},
    {"slug": "seward-cruise-port-guide", "content": "seward-cruise-port-guide.html", "hero": "hero-port.html", "data_page": "port", "name": "Port Guide", "trust": True},
    {"slug": "things-to-do-in-seward-from-a-cruise-ship", "content": "things-to-do-in-seward-from-a-cruise-ship.html", "hero": "hero-things.html", "data_page": "port", "name": "Things To Do", "trust": True},
    {"slug": "seward-wildlife-guide", "content": "seward-wildlife-guide.html", "hero": "hero-wildlife.html", "data_page": "wildlife", "name": "Wildlife Guide", "trust": True},
    {"slug": "kenai-fjords-cruise-guide", "content": "kenai-fjords-cruise-guide.html", "hero": "hero-kenai_guide.html", "data_page": "wildlife", "name": "Kenai Fjords Guide", "trust": True},
    {"slug": "exit-glacier-guide", "content": "exit-glacier-guide.html", "hero": "hero-exit_guide.html", "data_page": "wildlife", "name": "Exit Glacier Guide", "trust": True},
    {"slug": "seward-to-anchorage-transfer-guide", "content": "seward-to-anchorage-transfer-guide.html", "hero": "hero-transfer_guide.html", "data_page": "port", "name": "Transfer Guide", "trust": True},
    {"slug": "seward-vs-whittier-cruise-port", "content": "seward-vs-whittier-cruise-port.html", "hero": "hero-vs_whittier.html", "data_page": "port", "name": "Seward vs Whittier", "trust": True},
    {"slug": "best-time-to-visit-seward", "content": "best-time-to-visit-seward.html", "hero": "hero-best_time.html", "data_page": "port", "name": "Best Time To Visit", "trust": True},
    {"slug": "seward-cruise-ship-schedule", "content": "seward-cruise-ship-schedule.html", "hero": "hero-schedule.html", "data_page": "port", "name": "Cruise Schedule", "trust": False},
    {"slug": "seward-cruise-planner", "content": "seward-cruise-planner.html", "hero": "hero-planner.html", "data_page": "port", "name": "Cruise Planner", "trust": False},
    {"slug": "seward-faq", "content": "seward-faq.html", "hero": "hero-faq.html", "data_page": "faq", "name": "FAQ", "trust": True},
    {"slug": "enquire", "content": "enquire.html", "hero": "hero-enquire.html", "data_page": "excursions", "name": "Enquire", "trust": False},
    {"slug": "kenai-fjords-wildlife-cruise", "content": "kenai-fjords-wildlife-cruise.html", "hero": "hero-kenai-fjords-wildlife-cruise.html", "data_page": "excursions", "name": "Kenai Fjords Wildlife Cruise", "trust": True},
    {"slug": "glacier-wildlife-cruise", "content": "glacier-wildlife-cruise.html", "hero": "hero-glacier-wildlife-cruise.html", "data_page": "excursions", "name": "Glacier Wildlife Cruise", "trust": True},
    {"slug": "exit-glacier-tour", "content": "exit-glacier-tour.html", "hero": "hero-exit-glacier-tour.html", "data_page": "excursions", "name": "Exit Glacier Tour", "trust": True},
    {"slug": "seward-scenic-tour", "content": "seward-scenic-tour.html", "hero": "hero-seward-scenic-tour.html", "data_page": "excursions", "name": "Seward Scenic Tour", "trust": True},
    {"slug": "alaska-sealife-center-tour", "content": "alaska-sealife-center-tour.html", "hero": "hero-alaska-sealife-center-tour.html", "data_page": "excursions", "name": "Alaska SeaLife Center Tour", "trust": True},
    {"slug": "dog-sled-experience", "content": "dog-sled-experience.html", "hero": "hero-dog-sled-experience.html", "data_page": "excursions", "name": "Dog Sled Experience", "trust": True},
    {"slug": "fishing-excursions", "content": "fishing-excursions.html", "hero": "hero-fishing-excursions.html", "data_page": "excursions", "name": "Fishing Excursions", "trust": True},
    {"slug": "anchorage-transfer-with-sightseeing", "content": "anchorage-transfer-with-sightseeing.html", "hero": "hero-anchorage-transfer-with-sightseeing.html", "data_page": "excursions", "name": "Anchorage Transfer", "trust": True},
    {"slug": "real-alaska-tour", "content": "real-alaska-tour.html", "hero": "hero-real-alaska-tour.html", "data_page": "excursions", "name": "Real Alaska Tour", "trust": True},
]


def slash(slug: str) -> str:
    return "/" if not slug else f"/{slug}/"


def canon(slug: str) -> str:
    return DOMAIN + ("/" if not slug else f"/{slug}/")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def neutralize_images(html: str) -> str:
    """Strip contaminated image URLs; keep fishing/sealife; remove bad <img> blocks."""
    # Heroes: any url('/images/BAD...') → gradient only
    def hero_repl(m: re.Match[str]) -> str:
        full = m.group(0)
        # Extract path inside url()
        um = re.search(r"url\(['\"]?(/images/[^)'\"]+)['\"]?\)", full)
        if not um:
            return full
        path = um.group(1).split("?", 1)[0]
        name = path.rsplit("/", 1)[-1]
        if name in OK_IMAGES:
            return full
        # Replace entire background-image value with neutral gradient
        return re.sub(
            r"background-image:\s*[^;]+;",
            f"background-image: {NEUTRAL_HERO_BG};",
            full,
            count=1,
        )

    html = re.sub(
        r'style="background-image:[^"]*"',
        hero_repl,
        html,
    )

    # Remove contaminated <img> tags (and optional wrapping media divs that become empty)
    def img_repl(m: re.Match[str]) -> str:
        tag = m.group(0)
        src_m = re.search(r'src=["\'](/images/[^"\']+)["\']', tag)
        if not src_m:
            return tag
        name = src_m.group(1).split("?", 1)[0].rsplit("/", 1)[-1]
        if name in OK_IMAGES:
            return tag
        return ""  # drop contaminated image

    html = re.sub(r"<img\b[^>]*>", img_repl, html, flags=re.I)

    # Clean empty media wrappers left behind
    html = re.sub(
        r'<div class="(?:info-image|card-media)[^"]*"[^>]*>\s*</div>',
        "",
        html,
    )
    return html


def fix_internal_links(html: str) -> str:
    slugs = [p["slug"] for p in PAGES if p["slug"]]

    def repl(m: re.Match[str]) -> str:
        quote = m.group(1)
        path = m.group(2)
        if any(path.startswith(ext) for ext in ("/images/", "/css/", "/js/", "/fonts/")):
            return m.group(0)
        if path in ("/", ""):
            return f"href={quote}/{quote}"
        clean = path
        if clean.endswith(".html"):
            clean = clean[:-5]
        clean = clean.rstrip("/")
        leaf = clean.lstrip("/")
        if leaf in slugs:
            return f"href={quote}/{leaf}/{quote}"
        return m.group(0)

    return re.sub(r'href=(["\'])(/[^"\']*)\1', repl, html)


def extract_head_field(shell: str, name: str) -> str | None:
    m = re.search(
        rf'<meta[^>]+name=["\']{name}["\'][^>]+content=["\']([^"\']*)["\']',
        shell,
        re.I,
    )
    if m:
        return m.group(1)
    m = re.search(
        rf'<meta[^>]+content=["\']([^"\']*)["\'][^>]+name=["\']{name}["\']',
        shell,
        re.I,
    )
    return m.group(1) if m else None


def extract_title(shell: str) -> str:
    m = re.search(r"<title>(.*?)</title>", shell, re.I | re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else SITE


def extract_jsonld(shell: str) -> list[dict]:
    blocks = re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>([\s\S]*?)</script>',
        shell,
        re.I,
    )
    out: list[dict] = []
    for b in blocks:
        try:
            data = json.loads(b)
            if isinstance(data, list):
                out.extend(data)
            else:
                out.append(data)
        except json.JSONDecodeError:
            pass
    return out


def organization_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": SITE,
        "url": f"{DOMAIN}/",
        "email": EMAIL,
        "description": "Independent Seward shore excursion planning guide for cruise passengers — Kenai Fjords, Exit Glacier, wildlife and Anchorage transfers.",
        "areaServed": {"@type": "Place", "name": "Seward, Alaska"},
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "customer enquiry",
            "email": EMAIL,
            "url": f"{DOMAIN}/enquire/",
        },
    }


def website_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE,
        "url": f"{DOMAIN}/",
        "description": "Independent Seward shore excursion and cruise-port planning guide",
    }


def webpage_schema(title: str, description: str, slug: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "description": description,
        "url": canon(slug),
        "isPartOf": {"@type": "WebSite", "name": SITE, "url": f"{DOMAIN}/"},
    }


def breadcrumb_schema(slug: str, name: str) -> dict:
    items = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"}
    ]
    if slug:
        items.append(
            {
                "@type": "ListItem",
                "position": 2,
                "name": name,
                "item": canon(slug),
            }
        )
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }


def set_active_nav(nav: str, data_page: str) -> str:
    def repl(m: re.Match[str]) -> str:
        full = m.group(0)
        nav_key = m.group(1)
        if nav_key == data_page:
            full = re.sub(
                r'class="([^"]*)"',
                r'class="\1 text-ocean-600 font-semibold"',
                full,
                count=1,
            )
            if "aria-current" not in full:
                full = full.replace(">", ' aria-current="page">', 1)
        return full

    return re.sub(r'<a[^>]+data-nav="([^"]+)"[^>]*>', repl, nav)


def clean_enquire_hero(hero: str) -> str:
    return (
        hero.replace("Book and Enquire", "Enquire")
        .replace("Book &amp; Enquire", "Enquire")
        .replace("Book & Enquire", "Enquire")
    )


def resolve_og_image(slug: str, shell: str) -> tuple[str, str]:
    """Return (preload_path, absolute_og). Prefer page-appropriate OK asset."""
    if slug in ("fishing-excursions",):
        path = "/images/fishing.png"
    elif slug in ("alaska-sealife-center-tour", "seward-wildlife-guide"):
        path = "/images/sealife-center.png"
    elif slug == "":
        path = "/images/fishing.png"  # only verified coastal Seward asset for home OG
    else:
        # Neutral pages: use fishing as site default OG (verified Seward) or sealife
        path = "/images/fishing.png"
    return path, DOMAIN + path


def assemble_page(page: dict) -> str:
    slug = page["slug"]
    shell_path = ROOT / ("index.html" if not slug else f"{slug}/index.html")
    shell = read(shell_path)

    title = extract_title(shell)
    description = extract_head_field(shell, "description") or ""
    keywords = extract_head_field(shell, "keywords") or ""
    if slug in CTR:
        title, description = CTR[slug]

    preload, og_image = resolve_og_image(slug, shell)

    nav = fix_internal_links(neutralize_images(read(ROOT / "partials/nav.html")))
    nav = set_active_nav(nav, page["data_page"])
    footer = fix_internal_links(
        neutralize_images(read(ROOT / "partials/footer.html"))
    )

    hero = fix_internal_links(
        neutralize_images(read(ROOT / "partials" / page["hero"]))
    )
    if slug == "enquire":
        hero = clean_enquire_hero(hero)
    # Honest aria for neutralized heroes
    if "url('/images/" not in hero and 'url("/images/' not in hero:
        hero = re.sub(
            r'aria-label="[^"]*"',
            'aria-label="Seward, Alaska shore excursion planning"',
            hero,
            count=1,
        )

    content = fix_internal_links(
        neutralize_images(read(ROOT / "content" / page["content"]))
    )
    trust = ""
    if page.get("trust"):
        trust = fix_internal_links(
            neutralize_images(read(ROOT / "partials/trust-strip.html"))
        )

    schemas = extract_jsonld(shell)
    schemas = [
        s
        for s in schemas
        if s.get("@type") not in ("Product", "Offer")
        and "InStock" not in json.dumps(s)
    ]

    types = {s.get("@type") for s in schemas}
    if "Organization" not in types:
        schemas.insert(0, organization_schema())
    if "WebSite" not in types:
        schemas.insert(0, website_schema())
    else:
        for s in schemas:
            if s.get("@type") == "WebSite":
                s["url"] = f"{DOMAIN}/"
    if "WebPage" not in types:
        schemas.append(webpage_schema(title, description, slug))
    if "BreadcrumbList" not in types:
        schemas.append(breadcrumb_schema(slug, page["name"]))
    for s in schemas:
        if s.get("@type") == "WebPage":
            s["url"] = canon(slug)
            s["name"] = title
            s["description"] = description
        if s.get("@type") == "BreadcrumbList":
            for item in s.get("itemListElement", []):
                if item.get("position") == 1:
                    item["item"] = f"{DOMAIN}/"
                elif item.get("position") == 2 and slug:
                    item["item"] = canon(slug)
                    item["name"] = page["name"]
        if s.get("@type") == "Organization":
            s["email"] = EMAIL
            s["contactPoint"] = {
                "@type": "ContactPoint",
                "contactType": "customer enquiry",
                "email": EMAIL,
                "url": f"{DOMAIN}/enquire/",
            }

    schema_html = "".join(
        f'  <script type="application/ld+json">\n{json.dumps(s, indent=2)}\n  </script>\n'
        for s in schemas
    )

    # Only preload if OK image
    preload_tag = (
        f'  <link rel="preload" as="image" href="{preload}" fetchpriority="high" />\n'
        if preload.rsplit("/", 1)[-1] in OK_IMAGES
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="keywords" content="{keywords}" />
  <link rel="canonical" href="{canon(slug)}" />
{preload_tag}  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canon(slug)}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{og_image}" />
  <meta property="og:site_name" content="{SITE}" />
  <meta name="twitter:card" content="summary_large_image" />
{schema_html}  <script src="https://cdn.tailwindcss.com"></script>
  <script src="/js/tailwind-config.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;600;700&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/css/site.css" />
</head>
<body class="bg-white text-gray-800 antialiased" data-page="{page["data_page"]}">
{nav}
{hero}
{trust}
<main id="page-content">
{content}
</main>
{footer}
</body>
</html>
"""


def write_404() -> None:
    nav = fix_internal_links(read(ROOT / "partials/nav.html"))
    footer = fix_internal_links(read(ROOT / "partials/footer.html"))
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Page not found | {SITE}</title>
  <meta name="robots" content="noindex,follow" />
  <meta name="description" content="This page was not found on Seward Shore Excursions." />
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="/js/tailwind-config.js"></script>
  <link rel="stylesheet" href="/css/site.css" />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;600;700&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
</head>
<body class="bg-white text-gray-800 antialiased">
{nav}
<main class="max-w-3xl mx-auto px-4 py-24 text-center">
  <h1 class="text-4xl font-display font-bold text-gray-900 mb-4">Page not found</h1>
  <p class="text-gray-600 mb-8">This page does not exist on Seward Shore Excursions. Try a Kenai Fjords, Exit Glacier or port-day guide instead.</p>
  <div class="flex flex-wrap justify-center gap-3 text-sm">
    <a href="/" class="btn-ocean text-white font-semibold px-5 py-2.5 rounded-full">Homepage</a>
    <a href="/best-seward-shore-excursions/" class="border border-slate-300 font-semibold px-5 py-2.5 rounded-full">Best Excursions</a>
    <a href="/kenai-fjords-wildlife-cruise/" class="border border-slate-300 font-semibold px-5 py-2.5 rounded-full">Kenai Fjords</a>
    <a href="/exit-glacier-tour/" class="border border-slate-300 font-semibold px-5 py-2.5 rounded-full">Exit Glacier</a>
    <a href="/seward-cruise-ship-schedule/" class="border border-slate-300 font-semibold px-5 py-2.5 rounded-full">Cruise Schedule</a>
    <a href="/enquire/" class="border border-slate-300 font-semibold px-5 py-2.5 rounded-full">Enquire</a>
  </div>
  <p class="mt-10 text-sm text-gray-500">Questions: <a class="text-ocean-600 underline" href="mailto:{EMAIL}">{EMAIL}</a></p>
</main>
{footer}
</body>
</html>
"""
    (OUT / "404.html").write_text(html, encoding="utf-8")


def write_sitemap() -> None:
    urls = []
    for p in PAGES:
        loc = canon(p["slug"])
        priority = "1.0" if not p["slug"] else "0.8"
        if p["slug"] in (
            "best-seward-shore-excursions",
            "seward-cruise-ship-schedule",
            "kenai-fjords-wildlife-cruise",
        ):
            priority = "0.9"
        urls.append(
            f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{priority}</priority>
  </url>"""
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (OUT / "sitemap.xml").write_text(xml, encoding="utf-8")


def write_robots() -> None:
    (OUT / "robots.txt").write_text(
        f"User-Agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n",
        encoding="utf-8",
    )


def copy_assets() -> None:
    css_dst = OUT / "css"
    css_dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "css/site.css", css_dst / "site.css")

    js_dst = OUT / "js"
    js_dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "js/tailwind-config.js", js_dst / "tailwind-config.js")

    img_dst = OUT / "images"
    img_dst.mkdir(parents=True, exist_ok=True)
    for name in OK_IMAGES:
        src = ROOT / "images" / name
        if src.exists():
            shutil.copy2(src, img_dst / name)
    (img_dst / "ATTRIBUTION.md").write_text(
        "# Image attribution\n\n"
        "Only verified unique Seward assets ship in public/ "
        "(fishing.png, sealife-center.png). Cross-port Whittier/PWS/Portage/"
        "dog-sled/cruise-ship twins were removed in World 2.0 Phase 7B; "
        "affected heroes use neutral gradient treatment.\n",
        encoding="utf-8",
    )


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    print("Assembling Seward public/ (build-time HTML inlining)…")
    for page in PAGES:
        html = assemble_page(page)
        if page["slug"]:
            dest = OUT / page["slug"] / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
        else:
            dest = OUT / "index.html"
        dest.write_text(html, encoding="utf-8")
        print(f"  wrote {dest.relative_to(OUT)}")

    write_404()
    write_sitemap()
    write_robots()
    copy_assets()
    print(f"Done. Output: {OUT}")


if __name__ == "__main__":
    main()
