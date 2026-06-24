#!/usr/bin/env python3
"""Generate Seward Shore Excursions static site with clean URLs."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://sewardshoreexcursion.com"
SITE = "Seward Shore Excursions"
DATE = "2026-06-24"
FONTS = (
    "https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;600;700"
    "&family=DM+Sans:wght@400;500;600;700&display=swap"
)
HERO_GRADIENT = (
    "linear-gradient(135deg, rgba(12, 74, 110, 0.78) 0%, "
    "rgba(8, 145, 178, 0.62) 52%, rgba(15, 118, 110, 0.58) 100%)"
)
ACCENT = "text-teal-400"

IMG = {
    "home": ("images/hero-seward.png", "Kenai Fjords wildlife cruise departing Resurrection Bay from Seward Alaska"),
    "best": ("images/best-seward-excursions.png", "Best Seward shore excursions for Alaska cruise passengers"),
    "port": ("images/seward-cruise-port.png", "Cruise ship at Seward Alaska cruise port on Resurrection Bay"),
    "wildlife": ("images/seward-wildlife.png", "Whale watching and marine wildlife in Resurrection Bay near Seward Alaska"),
    "kenai": ("images/kenai-fjords.png", "Kenai Fjords National Park cruise with glaciers and wildlife near Seward"),
    "glacier_cruise": ("images/glacier-wildlife-cruise.png", "Tidewater glacier and wildlife on a Kenai Fjords cruise from Seward"),
    "exit_glacier": ("images/exit-glacier.png", "Exit Glacier in Kenai Fjords National Park near Seward Alaska"),
    "scenic": ("images/seward-scenic.png", "Scenic Resurrection Bay and Kenai Mountains viewed from Seward Alaska"),
    "sealife": ("images/sealife-center.png", "Sea otter and marine life at Alaska SeaLife Center Seward"),
    "dog_sled": ("images/dog-sled.png", "Alaska sled dog experience near Seward on the Kenai Peninsula"),
    "fishing": ("images/fishing.png", "Deep-sea fishing excursion from Seward Alaska harbor"),
    "transfer": ("images/anchorage-transfer.png", "Scenic transfer from Seward cruise port toward Anchorage Alaska"),
    "whittier": ("images/whittier-comparison.png", "Seward versus Whittier Alaska cruise port comparison"),
    "real_alaska": ("images/real-alaska.png", "The Real Alaska tour combining glaciers sled dogs and Kenai Peninsula scenery"),
    "intro": ("images/intro.png", "Kenai Fjords cruise with mountains and glacier-fed waters near Seward"),
    "faq": ("images/faq.png", "Cruise passengers planning Seward shore excursions"),
    "planner": ("images/planner.png", "Seward Alaska cruise day planner for shore excursions"),
    "enquire": ("images/enquire.png", "Enquire about Seward shore excursions for cruise passengers"),
    "schedule": ("images/schedule.png", "Seward Alaska cruise ship schedule and port calls"),
    "best_time": ("images/best-time.png", "Best time to visit Seward Alaska for Kenai Fjords and wildlife"),
    "things": ("images/things.png", "Things to do in Seward from a cruise ship"),
}


def u(slug: str = "") -> str:
    return "/" if not slug else f"/{slug}"


def write(path: str, content: str) -> None:
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print(f"  wrote {path}")


def write_page(slug: str, html: str) -> None:
    path = "index.html" if not slug else f"{slug}/index.html"
    write(path, html)


def breadcrumb_schema(slug: str, name: str) -> dict:
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"}]
    if slug:
        items.append({"@type": "ListItem", "position": 2, "name": name, "item": f"{DOMAIN}/{slug}"})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def faq_schema(qa: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in qa
        ],
    }


def inject_schemas(html: str, schemas: list[dict]) -> str:
    block = "".join(
        f'  <script type="application/ld+json">\n{json.dumps(s, indent=2)}\n  </script>\n'
        for s in schemas
    )
    return html.replace("  <meta name=\"twitter:card\"", block + "  <meta name=\"twitter:card\"", 1)


def page_shell(
    *,
    title: str,
    description: str,
    keywords: str,
    slug: str,
    data_page: str,
    hero: str,
    content: str,
    preload: str,
    trust: bool = True,
) -> str:
    canon = f"{DOMAIN}/" if not slug else f"{DOMAIN}/{slug}"
    trust_attr = '\n  data-trust-strip="/partials/trust-strip.html"' if trust else ""
    content_file = content if content.startswith("/content/") else f"/content/{content}"
    hero_path = hero if hero.startswith("/") else f"/{hero}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="keywords" content="{keywords}" />
  <link rel="canonical" href="{canon}" />
  <link rel="preload" as="image" href="/{preload}" fetchpriority="high" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{DOMAIN}/{preload}" />
  <meta property="og:site_name" content="{SITE}" />
  <meta name="twitter:card" content="summary_large_image" />
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="/js/tailwind-config.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="{FONTS}" rel="stylesheet" />
  <link rel="stylesheet" href="/css/site.css" />
</head>
<body class="bg-white text-gray-800 antialiased" data-page="{data_page}" data-hero="{hero_path}" data-content="{content_file}"{trust_attr}>
  <div id="site-nav"></div>
  <div id="page-hero"></div>
  <div id="page-trust-strip"></div>
  <main id="page-content"></main>
  <div id="site-footer"></div>
  <script src="/js/site.js"></script>
</body>
</html>
"""


def _wave() -> str:
    return '<div class="absolute bottom-0 left-0 right-0"><svg viewBox="0 0 1440 48" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" class="site-hero__wave" aria-hidden="true"><path d="M0 24 C360 48 1080 0 1440 24 L1440 48 L0 48 Z" fill="white"/></svg></div>'


def hero(
    eyebrow: str,
    title: str,
    lead: str,
    image_key: str,
    breadcrumb: str = "",
    cta: tuple[str, str] | None = None,
    tags: list[str] | None = None,
) -> str:
    image, aria = IMG[image_key]
    bc = ""
    if breadcrumb:
        bc = f"""<nav class="site-hero__breadcrumb flex items-center gap-2 mb-4 text-xs text-white/65" aria-label="Breadcrumb">
        <a href="/" class="hover:text-white transition-colors">Home</a>
        <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        <span class="text-white/85">{breadcrumb}</span>
      </nav>"""
    cta_html = (
        f'<a href="{u(cta[0])}" class="btn-ocean inline-flex items-center justify-center gap-2 text-white '
        f'font-semibold px-7 py-3 rounded-full text-sm shadow-xl">{cta[1]}</a>'
        if cta
        else ""
    )
    tags_html = ""
    if tags:
        tags_html = '<div class="site-hero__tags flex flex-wrap gap-2 mt-5 pt-4 border-t border-white/20">' + "".join(
            f'<span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full '
            f'px-3.5 py-1.5 text-xs font-semibold text-white">{t}</span>'
            for t in tags
        ) + "</div>"
    return f"""<section class="site-hero">
  <div class="absolute inset-0 hero-bg-custom" style="background-image: {HERO_GRADIENT}, url('/{image}');" role="img" aria-label="{aria}"></div>
  <div class="site-hero__inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl">{bc}
      <div class="site-hero__eyebrow inline-flex items-center gap-2 bg-white/15 backdrop-blur-sm border border-white/30 rounded-full px-4 py-1.5 mb-3">
        <span class="w-2 h-2 rounded-full bg-teal-400 animate-pulse"></span>
        <span class="text-white/90 text-xs font-semibold tracking-widest uppercase">{eyebrow}</span>
      </div>
      <h1 class="site-hero__title text-4xl sm:text-5xl lg:text-[3.25rem] font-display font-bold text-white leading-tight mb-3">{title}</h1>
      <p class="site-hero__lead text-base sm:text-lg text-white/85 font-light leading-relaxed mb-5 max-w-2xl">{lead}</p>
      <div class="site-hero__actions flex flex-col sm:flex-row gap-3">{cta_html}</div>
      {tags_html}
    </div>
  </div>
  {_wave()}
</section>"""


def internal_links() -> str:
    links = [
        ("best-seward-shore-excursions", "Best Excursions"),
        ("seward-cruise-port-guide", "Port Guide"),
        ("kenai-fjords-cruise-guide", "Kenai Fjords Guide"),
        ("seward-wildlife-guide", "Wildlife Guide"),
        ("things-to-do-in-seward-from-a-cruise-ship", "Things To Do"),
        ("seward-faq", "FAQ"),
        ("enquire", "Enquire"),
    ]
    parts = []
    for i, (slug, label) in enumerate(links):
        if i:
            parts.append('<span class="text-gray-300">·</span>')
        parts.append(f'<a href="{u(slug)}" class="text-ocean-600 hover:text-ocean-800 font-medium">{label}</a>')
    return f"""<nav class="mt-10 pt-8 border-t border-gray-100" aria-label="Related Seward guides">
  <p class="text-sm font-semibold text-gray-900 mb-3">Plan your Seward port day</p>
  <div class="flex flex-wrap gap-3 text-sm">{"".join(parts)}</div>
</nav>"""


def help_cta() -> str:
    return f"""<div class="text-center mt-8 p-6 bg-alpine-50 rounded-2xl border border-alpine-100">
  <p class="text-gray-700 font-medium mb-3">Need help choosing the right Seward excursion?</p>
  <a href="{u('enquire')}" class="btn-ocean inline-flex items-center justify-center text-white text-sm font-semibold px-6 py-3 rounded-full">Get personalised advice →</a>
</div>"""


def commercial_strip(best_for: str, wildlife: str, return_ship: str, pre_post: str) -> str:
    return f"""<aside class="commercial-strip" aria-label="Cruise passenger highlights">
  <h3>Why cruise passengers choose this</h3>
  <ul>
    <li><strong>Best for cruise passengers:</strong> {best_for}</li>
    <li><strong>Wildlife/glacier opportunities:</strong> {wildlife}</li>
    <li><strong>Return-to-ship timing:</strong> {return_ship}</li>
    <li><strong>Pre/post-cruise suitability:</strong> {pre_post}</li>
  </ul>
  {help_cta()}
</aside>"""


def cruise_snapshot(**kw: str) -> str:
    defaults = dict(
        time_in_port="8-12 hours for most Seward calls, with longer embark/disembark days",
        best_for="Kenai Fjords cruises, Exit Glacier access, marine wildlife, scenic transfers",
        activity_level="Easy boat tours to moderate glacier walks, depending on itinerary",
        family="Very family-friendly with age-appropriate choices",
        return_ship="Most operators plan 60-90 minute buffer before all-aboard",
        popular="Kenai Fjords cruise, glacier wildlife cruise, Exit Glacier, SeaLife Center",
        pre_post="Excellent pre/post-cruise base for Anchorage and Kenai Peninsula travel",
    )
    defaults.update(kw)
    rows = "".join(
        f'<div class="cruise-snapshot__item"><dt>{k}</dt><dd>{v}</dd></div>'
        for k, v in [
            ("Typical Time In Port", defaults["time_in_port"]),
            ("Best For", defaults["best_for"]),
            ("Activity Level", defaults["activity_level"]),
            ("Family Friendly", defaults["family"]),
            ("Return To Ship Friendly", defaults["return_ship"]),
            ("Popular Excursion Types", defaults["popular"]),
            ("Pre/Post-Cruise", defaults["pre_post"]),
        ]
    )
    return f"""<aside class="cruise-snapshot mb-10 px-4 sm:px-0" aria-label="Cruise passenger snapshot">
  <h3 class="font-display font-bold text-lg text-gray-900 mb-4">Cruise Passenger Snapshot</h3>
  <dl class="cruise-snapshot__grid">{rows}</dl>
</aside>"""


def excursion_meta(
    duration: str,
    fitness: str,
    wildlife: str,
    glacier_scenic: str,
    best_for: str,
    return_ship: str,
    pre_post: str,
) -> str:
    cards = [
        ("Duration", duration),
        ("Fitness Level", fitness),
        ("Wildlife Opportunities", wildlife),
        ("Glacier/Scenic Highlights", glacier_scenic),
        ("Best For", best_for),
        ("Return-To-Ship Confidence", return_ship),
        ("Pre/Post-Cruise Suitability", pre_post),
    ]
    body = "".join(
        f'<div class="excursion-meta__card"><h4>{h}</h4><p>{p}</p></div>' for h, p in cards
    )
    return f'<div class="excursion-meta max-w-5xl mx-auto px-4">{body}</div>'


def faq_block(items: list[tuple[str, str]]) -> str:
    body = "".join(
        f'<details class="faq-item rounded-2xl border border-alpine-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">{q}</summary><p class="mt-4 text-sm text-gray-500">{a}</p></details>'
        for q, a in items
    )
    return f'<section class="py-8"><div class="max-w-3xl mx-auto px-4 space-y-4"><h2 class="text-2xl font-display font-bold text-gray-900 mb-6">Frequently Asked Questions</h2>{body}</div></section>'


def card_grid(cards: list[tuple[str, str, str, str, str]]) -> str:
    items = []
    for img_key, title, desc, slug, label in cards:
        img, alt = IMG[img_key]
        items.append(f"""<div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-alpine-50 flex flex-col">
      <div class="card-media h-44 relative overflow-hidden"><img src="/{img}" alt="{alt}" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1">
        <h3 class="text-lg font-display font-semibold text-gray-900 mb-2">{title}</h3>
        <p class="text-sm text-gray-500 leading-relaxed flex-1">{desc}</p>
        <a href="{u(slug)}" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">{label}</a>
      </div>
    </div>""")
    return '<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">' + "".join(items) + "</div>"


def comparison_table() -> str:
    rows = [
        ("Kenai Fjords Wildlife Cruise", "6 hrs", "Whales, puffins and glaciers", "Easy", "kenai-fjords-wildlife-cruise"),
        ("Glacier Wildlife Cruise", "4.5-5 hrs", "Tidewater glaciers and marine life", "Easy", "glacier-wildlife-cruise"),
        ("Exit Glacier Tour", "3.5-4 hrs", "Glacier views and light walking", "Easy to moderate", "exit-glacier-tour"),
        ("Seward Scenic Tour", "2.5-3.5 hrs", "Town highlights and viewpoints", "Easy", "seward-scenic-tour"),
        ("Alaska SeaLife Center Tour", "2-3 hrs", "Marine education and family fun", "Easy", "alaska-sealife-center-tour"),
        ("Dog Sled Experience", "2.5-3.5 hrs", "Sled dog kennel and demonstrations", "Easy", "dog-sled-experience"),
        ("Fishing Excursions", "4-8 hrs", "Halibut and salmon fishing", "Moderate", "fishing-excursions"),
        ("Anchorage Transfer with Sightseeing", "4-6 hrs", "One-way transfer plus stops", "Easy", "anchorage-transfer-with-sightseeing"),
        ("Real Alaska Tour", "6-8 hrs", "Multi-activity Kenai Peninsula day", "Moderate", "real-alaska-tour"),
    ]
    body = "".join(
        f"""<tr class="border-b border-alpine-50 hover:bg-sand-50/80">
      <td class="py-4 pr-4 font-semibold text-gray-900"><a href="{u(link)}" class="text-ocean-600 hover:text-ocean-800">{name}</a></td>
      <td class="py-4 px-3 text-gray-600">{dur}</td>
      <td class="py-4 px-3 text-gray-600">{best}</td>
      <td class="py-4 px-3 text-gray-600">{act}</td>
      <td class="py-4 pl-3"><a href="{u(link)}" class="text-teal-600 font-medium text-xs whitespace-nowrap">Guide →</a></td>
    </tr>"""
        for name, dur, best, act, link in rows
    )
    return f"""<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 text-center mb-4">Which Seward Excursion Is Right for Me?</h2>
  <p class="text-center text-gray-600 text-sm max-w-2xl mx-auto mb-10">Compare durations, fitness, wildlife potential and return-to-ship confidence across Seward's most-booked cruise-day experiences.</p>
  <div class="overflow-x-auto rounded-3xl border border-alpine-100 shadow-sm">
    <table class="w-full text-sm text-left min-w-[720px]">
      <thead class="bg-ocean-800 text-white"><tr>
        <th class="py-4 px-4 font-semibold rounded-tl-3xl">Excursion</th>
        <th class="py-4 px-3 font-semibold">Duration</th>
        <th class="py-4 px-3 font-semibold">Best For</th>
        <th class="py-4 px-3 font-semibold">Fitness Level</th>
        <th class="py-4 px-4 font-semibold rounded-tr-3xl">Details</th>
      </tr></thead>
      <tbody class="bg-white">{body}</tbody>
    </table>
  </div>
</div></section>"""


def excursion_page(ex: dict) -> str:
    img, alt = IMG[ex["image"]]
    bullets = "".join(
        f'<li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span>{b}</li>'
        for b in ex["bullets"]
    )
    snap = cruise_snapshot(**ex.get("cruise_snapshot", {}))
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div><p class="text-gray-600 leading-relaxed mb-6">{ex["intro"]}</p><ul class="space-y-3 mb-6">{bullets}</ul></div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg"><img src="/{img}" alt="{alt}" width="600" height="450" loading="lazy" decoding="async" /></div>
</div></div></section>
<section class="pb-4 bg-white">{excursion_meta(ex["duration"], ex["fitness"], ex["wildlife"], ex["glacier_scenic"], ex["best_for"], ex["return_ship"], ex["pre_post"])}</section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">{commercial_strip(ex["best_for"], ex["wildlife"], ex["return_ship"], ex["pre_post"])}</div></section>
{faq_block(ex["faq"])}
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <a href="{u('enquire')}" class="btn-ocean inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full shadow-lg">{ex["cta"]}</a>
  {internal_links()}
</div></section>"""


def content_home() -> str:
    cards = card_grid([
        ("kenai", "Kenai Fjords Wildlife Cruise", "Flagship Seward cruise for whales, seabirds and glacier scenery.", "kenai-fjords-wildlife-cruise", "View Guide"),
        ("exit_glacier", "Exit Glacier Tour", "Easy glacier access from town with scenic national park context.", "exit-glacier-tour", "View Guide"),
        ("transfer", "Anchorage Transfer + Sightseeing", "One-way transfer that still lets you see Alaska highlights.", "anchorage-transfer-with-sightseeing", "View Guide"),
        ("real_alaska", "Real Alaska Tour", "Multi-stop, high-value day for guests extending before or after cruise.", "real-alaska-tour", "View Guide"),
    ])
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <div class="inline-flex items-center gap-2 text-ocean-600 text-xs font-semibold tracking-widest uppercase mb-3"><div class="w-8 h-px bg-ocean-400"></div>Seward · Kenai Peninsula</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-5">Cruise-day adventure.<br/><span class="text-ocean-600">Real Alaska access.</span></h2>
    <p class="text-gray-600 leading-relaxed mb-5">Seward combines Kenai Fjords marine life, Exit Glacier access, scenic transfers and land experiences in one compact port. This guide helps cruise guests choose options that fit ship timing and comfort level.</p>
    <a href="{u('best-seward-shore-excursions')}" class="btn-ocean inline-flex items-center gap-2 text-white font-semibold px-7 py-3.5 rounded-full text-sm shadow-lg">Browse All Excursions</a>
  </div>
  <div class="info-image rounded-3xl aspect-[4/3] shadow-2xl overflow-hidden"><img src="/{IMG['intro'][0]}" alt="{IMG['intro'][1]}" width="800" height="600" loading="lazy" decoding="async" /></div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{cruise_snapshot()}</div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-12"><h2 class="text-3xl font-display font-bold text-gray-900">Top Seward Experiences</h2></div>
  {cards}
</div></section>
{comparison_table()}
<section class="py-16 cta-gradient"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-white mb-4">Plan Your Seward Port Day</h2>
  <div class="flex flex-col sm:flex-row gap-4 justify-center">
    <a href="{u('seward-cruise-port-guide')}" class="btn-primary inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Port Guide</a>
    <a href="{u('seward-cruise-planner')}" class="btn-outline inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Cruise Planner</a>
  </div>
</div></section>"""


def content_best() -> str:
    cards = card_grid([
        ("kenai", "Kenai Fjords Wildlife Cruise", "Longer cruise with major wildlife and glacier payoff.", "kenai-fjords-wildlife-cruise", "Guide"),
        ("glacier_cruise", "Glacier Wildlife Cruise", "Glacier-focused option with strong marine wildlife sightings.", "glacier-wildlife-cruise", "Guide"),
        ("exit_glacier", "Exit Glacier Tour", "Top short-duration land option from Seward.", "exit-glacier-tour", "Guide"),
        ("transfer", "Anchorage Transfer + Sightseeing", "Best for guests ending cruise in Seward.", "anchorage-transfer-with-sightseeing", "Guide"),
    ])
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Best Seward Shore Excursions</h2>
  <p class="text-gray-600 leading-relaxed text-sm">Independent comparison for cruise passengers choosing between marine cruises, glacier tours and pre/post-cruise transfers.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">{commercial_strip('Cruise guests balancing wildlife, scenery and schedule', 'Whales, sea otters, puffins, glaciers and mountain viewpoints', 'Most operators build in buffer before all-aboard', 'Many tours work pre/post-cruise with baggage planning')}</div></section>
{comparison_table()}
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Most Booked Guides</h2>
  {cards}
  <div class="mt-12 max-w-3xl mx-auto">{internal_links()}</div>
</div></section>"""


def content_port() -> str:
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <p class="text-gray-600 leading-relaxed text-sm">Seward is a rail-and-road connected deepwater port on Resurrection Bay. On cruise call days, tour pickups are straightforward and major excursion staging areas are close to the harbor.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{cruise_snapshot(popular='Kenai Fjords cruises, Exit Glacier, scenic tours, transfers')}</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-7xl mx-auto px-4">
  <div class="info-image rounded-3xl aspect-[21/9] shadow-xl overflow-hidden mb-8 max-w-5xl mx-auto"><img src="/{IMG['port'][0]}" alt="{IMG['port'][1]}" width="1200" height="514" loading="lazy" decoding="async" /></div>
  <div class="grid lg:grid-cols-2 gap-6 text-sm">
    <div class="bg-white rounded-3xl p-6 border border-alpine-100"><h3 class="font-display font-bold text-lg mb-2">Where Ships Dock</h3><p class="text-gray-600">Most ship operations use Seward's cruise and marine terminal area, with organized transfer logistics and clear pickup zones.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-alpine-100"><h3 class="font-display font-bold text-lg mb-2">Tour Logistics</h3><p class="text-gray-600">Cruise operators and local vendors coordinate boarding windows carefully. Confirm meeting point and bring weather layers for dockside wind.</p></div>
  </div>
</div></section>
<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4">
  <div class="grid sm:grid-cols-3 gap-6 text-sm">
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Currency</strong><p class="mt-2 text-gray-600">US dollars. Cards are widely accepted, but keep some cash for smaller vendors.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Weather</strong><p class="mt-2 text-gray-600">Conditions can shift quickly. Waterproof layers and closed shoes are strongly recommended.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Wildlife Season</strong><p class="mt-2 text-gray-600">Marine life is active throughout season, with strong whale and seabird viewing windows in summer.</p></div>
  </div>
  <p class="text-center mt-8"><a href="{u('things-to-do-in-seward-from-a-cruise-ship')}" class="text-ocean-600 font-semibold text-sm">Things to do from your ship →</a></p>
  <div class="mt-10 max-w-3xl mx-auto">{internal_links()}</div>
</div></section>"""


def content_things() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 text-sm text-center mb-8">Sample timeline for a Seward cruise day. Adjust start and return times for your specific ship schedule.</p>
  <ol class="space-y-4 text-sm">
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-alpine-100"><span class="font-bold text-ocean-600 shrink-0">07:30</span><div><strong>Disembark and meet guide</strong><p class="text-gray-600 mt-1">Confirm pickup and prepare layers for variable weather.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-alpine-100"><span class="font-bold text-ocean-600 shrink-0">08:00</span><div><strong>Kenai Fjords or glacier cruise</strong><p class="text-gray-600 mt-1">Prime slot for marine wildlife and glacier scenery.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-alpine-100"><span class="font-bold text-ocean-600 shrink-0">13:30</span><div><strong>SeaLife Center or scenic tour</strong><p class="text-gray-600 mt-1">Choose a lighter second activity if your timing allows.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-alpine-100"><span class="font-bold text-ocean-600 shrink-0">15:30</span><div><strong>Downtown walk and early return</strong><p class="text-gray-600 mt-1">Leave buffer before all-aboard and traffic bottlenecks.</p></div></li>
  </ol>
  <div class="mt-10">{commercial_strip('Guests building a full-day Seward plan', 'Best odds on marine life come from morning water time', 'Early return strategy protects against delays', 'Great as pre/post-cruise template with extra flexibility')}</div>
  <div class="mt-8">{internal_links()}</div>
</div></section>"""


def content_wildlife() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <p class="text-gray-600 leading-relaxed mb-6">Seward is one of Alaska's best marine wildlife ports. Kenai Fjords waters regularly deliver whales, sea otters, puffins, seals and dramatic bird colonies in one excursion window.</p>
    <ul class="space-y-3 mb-6 text-sm text-gray-600">
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Whales:</strong> humpback, orca and gray whale sightings vary by month and route.</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Sea otters and seals:</strong> common in protected coves and glacier waters.</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Seabirds:</strong> puffins, kittiwakes and murres are frequent on fjord cruises.</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Land wildlife:</strong> moose and mountain species appear on some scenic drives.</li>
    </ul>
    <a href="{u('kenai-fjords-cruise-guide')}" class="text-ocean-600 font-semibold text-sm">Kenai Fjords guide →</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg"><img src="/{IMG['wildlife'][0]}" alt="{IMG['wildlife'][1]}" width="600" height="450" loading="lazy" decoding="async" /></div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">{commercial_strip('Wildlife-first itineraries from Seward port', 'Marine mammals, seabirds and glacier scenery in one route', 'Cruise-timed operators plan conservative return windows', 'Strong extension option before or after cruise')}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links()}</div></section>"""


def content_kenai_guide() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed mb-6"><strong>Kenai Fjords National Park</strong> is Seward's signature excursion draw. Cruise routes combine tidewater glaciers, marine wildlife and dramatic cliffs, making this one of the most complete Alaska day tours from a cruise port.</p>
  <p class="text-gray-600 text-sm mb-8">For cruise guests, choose operators with explicit return-to-ship timing and weather contingency policies. Morning departures typically offer the smoothest planning window.</p>
  <a href="{u('kenai-fjords-wildlife-cruise')}" class="btn-ocean inline-flex items-center justify-center text-white text-sm font-semibold px-6 py-3 rounded-full">Kenai Fjords Wildlife Cruise guide →</a>
  <div class="mt-10">{internal_links()}</div>
</div></section>"""


def content_exit_glacier_guide() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed mb-6"><strong>Exit Glacier</strong> is one of the most accessible glacier experiences from Seward. It works especially well for cruise passengers who want iconic glacier scenery without committing to a full-day boat itinerary.</p>
  <p class="text-gray-600 text-sm mb-8">Most tours include transport, interpretation and photo stops. Footing can be uneven near trail viewpoints, so waterproof shoes and light mobility planning help.</p>
  <a href="{u('exit-glacier-tour')}" class="btn-ocean inline-flex items-center justify-center text-white text-sm font-semibold px-6 py-3 rounded-full">Exit Glacier Tour guide →</a>
  <div class="mt-10">{internal_links()}</div>
</div></section>"""


def content_transfer_guide() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed mb-6">Seward-to-Anchorage transfers are a practical and scenic choice for guests ending or starting cruise travel in Seward. The best transfer products include meaningful sightseeing rather than simple point-to-point transport.</p>
  <p class="text-gray-600 text-sm mb-8">Look for providers with luggage handling guidance, cruise-aware pickup windows and optional stops that fit your flight or hotel check-in times.</p>
  <a href="{u('anchorage-transfer-with-sightseeing')}" class="btn-ocean inline-flex items-center justify-center text-white text-sm font-semibold px-6 py-3 rounded-full">Transfer with sightseeing guide →</a>
  <div class="mt-10">{internal_links()}</div>
</div></section>"""


def content_vs_whittier() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed mb-8">Seward and Whittier both connect cruise travelers to Southcentral Alaska, but Seward generally provides broader excursion choice and easier independent planning. This comparison helps you choose the right base for your goals.</p>
  <div class="info-image rounded-3xl aspect-[21/9] shadow-xl overflow-hidden mb-10"><img src="/{IMG['whittier'][0]}" alt="{IMG['whittier'][1]}" width="1200" height="514" loading="lazy" decoding="async" /></div>
  <div class="overflow-x-auto rounded-3xl border border-alpine-100 shadow-sm mb-10">
    <table class="w-full text-sm text-left min-w-[640px]">
      <thead class="bg-ocean-800 text-white"><tr>
        <th class="py-4 px-4 font-semibold">Factor</th>
        <th class="py-4 px-4 font-semibold">Seward</th>
        <th class="py-4 px-4 font-semibold">Whittier</th>
      </tr></thead>
      <tbody class="bg-white">
        <tr class="border-b border-alpine-50"><td class="py-4 px-4 font-semibold">Excursion variety</td><td class="py-4 px-4 text-gray-600">Broader marine and land tour mix</td><td class="py-4 px-4 text-gray-600">Smaller set of cruise-day options</td></tr>
        <tr class="border-b border-alpine-50"><td class="py-4 px-4 font-semibold">National park access</td><td class="py-4 px-4 text-gray-600">Strong Kenai Fjords access</td><td class="py-4 px-4 text-gray-600">Prince William Sound focused</td></tr>
        <tr class="border-b border-alpine-50"><td class="py-4 px-4 font-semibold">Pre/post-cruise base</td><td class="py-4 px-4 text-gray-600">Excellent with varied transfers</td><td class="py-4 px-4 text-gray-600">More limited overnight ecosystem</td></tr>
        <tr><td class="py-4 px-4 font-semibold">Best for</td><td class="py-4 px-4 text-gray-600">Choice and flexibility</td><td class="py-4 px-4 text-gray-600">Direct route simplicity</td></tr>
      </tbody>
    </table>
  </div>
  {commercial_strip('Travelers deciding between Southcentral embarkation ports', 'Both ports offer marine wildlife opportunities', 'Both can be managed safely with cruise-aware logistics', 'Seward usually offers stronger pre/post extension choices')}
  <div class="mt-8">{internal_links()}</div>
</div></section>"""


def content_best_time() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed mb-8">Seward cruise and excursion season generally peaks from late spring through early fall. Month choice changes your mix of wildlife activity, weather tolerance and crowd levels.</p>
  <div class="space-y-4 text-sm mb-8">
    <div class="bg-sand-50 rounded-2xl p-5 border border-alpine-100"><strong class="text-gray-900">May-June</strong><p class="mt-2 text-gray-600">Longer daylight and cooler conditions, often with fewer crowds than midsummer.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-5 border border-alpine-100"><strong class="text-gray-900">July-August</strong><p class="mt-2 text-gray-600">Peak cruise demand, strong wildlife activity and busiest booking window.</p></div>
    <div class="bg-sand-50 rounded-2xl p-5 border border-alpine-100"><strong class="text-gray-900">September</strong><p class="mt-2 text-gray-600">Shoulder-season feel with changing light and often good value for extensions.</p></div>
  </div>
  <p class="text-sm text-gray-600 mb-8">Use the <a href="{u('seward-cruise-ship-schedule')}" class="text-ocean-600 font-semibold">Seward cruise ship schedule</a> page to cross-check your exact date.</p>
  {internal_links()}
</div></section>"""


def content_schedule() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed mb-6">Seward receives regular Alaska cruise traffic plus embarkation and disembarkation activity. Exact timing varies by line and itinerary, so always verify your date and all-aboard time directly with your cruise documents.</p>
  <p class="text-gray-600 text-sm mb-6"><strong>Typical pattern:</strong> excursions cluster around morning and midday windows, with return-to-ship buffers built around operational variability.</p>
  <ul class="space-y-3 text-sm text-gray-600 mb-8">
    <li class="flex gap-2"><span class="text-ocean-500">✓</span>Book high-demand wildlife and glacier cruises early.</li>
    <li class="flex gap-2"><span class="text-ocean-500">✓</span>Allow additional margin on transfer days with airport or rail connections.</li>
    <li class="flex gap-2"><span class="text-ocean-500">✓</span>Reconfirm meeting point and final return policy 24 hours before tour date.</li>
  </ul>
  <a href="{u('seward-cruise-planner')}" class="text-ocean-600 font-semibold text-sm">Use the Seward cruise planner →</a>
  <div class="mt-10">{internal_links()}</div>
</div></section>"""


def content_planner() -> str:
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 text-sm text-center mb-8">Checklist your priorities, then match the right tours on our <a href="{u('best-seward-shore-excursions')}" class="text-ocean-600 font-semibold">best excursions page</a>.</p>
  <div class="planner-checklist space-y-3 mb-10">
    <label><input type="checkbox" /> I want maximum wildlife sightings</label>
    <label><input type="checkbox" /> Glacier scenery is my top priority</label>
    <label><input type="checkbox" /> I prefer an easy, low-walking option</label>
    <label><input type="checkbox" /> I need family-friendly activities</label>
    <label><input type="checkbox" /> I need transfer support to Anchorage</label>
    <label><input type="checkbox" /> I want a pre/post-cruise full-day tour</label>
    <label><input type="checkbox" /> I care most about conservative return timing</label>
  </div>
  {help_cta()}
  <div class="mt-10">{internal_links()}</div>
</div></section>"""


def content_enquire() -> str:
    return f"""<section class="pt-8 pb-16 bg-white"><div class="max-w-xl mx-auto px-4">
  <p class="text-gray-600 text-sm text-center mb-8">Tell us your ship, date and priorities and we will suggest the best Seward excursion options for your timing and comfort level.</p>
  <form class="enquire-form" action="mailto:enquiries@sewardshoreexcursion.com" method="post" enctype="text/plain">
    <label for="name">Your name</label>
    <input id="name" name="name" type="text" required />
    <label for="email">Email</label>
    <input id="email" name="email" type="email" required />
    <label for="ship">Cruise ship and date</label>
    <input id="ship" name="ship" type="text" placeholder="e.g. Ship name, 15 July 2026" required />
    <label for="interest">Interested in</label>
    <select id="interest" name="interest">
      <option>Kenai Fjords Wildlife Cruise</option>
      <option>Glacier Wildlife Cruise</option>
      <option>Exit Glacier Tour</option>
      <option>Seward Scenic Tour</option>
      <option>Alaska SeaLife Center Tour</option>
      <option>Dog Sled Experience</option>
      <option>Fishing Excursions</option>
      <option>Anchorage Transfer with Sightseeing</option>
      <option>Real Alaska Tour</option>
      <option>Not sure, help me choose</option>
    </select>
    <label for="message">Message</label>
    <textarea id="message" name="message" rows="4" placeholder="Group size, mobility needs, timing concerns..."></textarea>
    <button type="submit" class="btn-ocean w-full text-white font-semibold py-3 rounded-full">Send enquiry</button>
  </form>
  <p class="text-xs text-gray-400 text-center mt-6">We respond within 1-2 business days. Not affiliated with any cruise line.</p>
</div></section>"""


FAQ_QA = [
    ("How long do cruise ships stay in Seward?", "Most excursion windows are planned around roughly 8-12 hour operating ranges, but always confirm your exact schedule."),
    ("Is Seward good for wildlife excursions?", "Yes. Kenai Fjords routes are known for whales, sea otters, seabirds and glacier scenery."),
    ("Can I do Exit Glacier on a cruise day?", "Yes, Exit Glacier tours are one of the most practical half-day land options from Seward."),
    ("Should I book independent tours in Seward?", "Many guests do. Choose operators that publish clear return-to-ship timing and contingency policies."),
    ("Is Seward or Whittier better for excursion variety?", "Seward generally offers a wider mix of marine and land products, including transfer-plus-sightseeing options."),
    ("Can I transfer to Anchorage after my excursion?", "Yes, transfer-with-sightseeing options are designed for that and can include luggage-aware planning."),
]


def content_faq() -> str:
    return f"""<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{cruise_snapshot(best_for='Quick planning answers for Seward')}</div></section>
{faq_block(FAQ_QA)}
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links()}</div></section>"""


EXCURSIONS = [
    {
        "slug": "kenai-fjords-wildlife-cruise",
        "label": "Kenai Fjords Wildlife Cruise",
        "hero_title": f"Kenai Fjords<br/><span class=\"{ACCENT}\">Wildlife Cruise</span>",
        "hero_lead": "Classic Seward marine cruise for whales, seabirds, sea otters and glacier-carved fjords.",
        "image": "kenai",
        "intro": "This is the signature Seward boat day: deep fjords, dramatic cliffs and high wildlife potential with narration focused on marine ecology and glacial landscapes.",
        "bullets": [
            "High-probability sightings for whales, sea otters and seabirds",
            "Excellent first-choice excursion for first-time Seward visitors",
            "Longer route depth than shorter sightseeing cruises",
            "Cruise-timed operators usually include conservative return margin",
        ],
        "duration": "6 hours",
        "fitness": "Easy - mostly seated marine touring",
        "wildlife": "Whales, sea otters, seals, puffins and seabird colonies",
        "glacier_scenic": "Major fjord walls, tidewater glacier views on suitable routes",
        "best_for": "Guests wanting Seward's most complete marine experience",
        "return_ship": "High confidence on cruise-day departures with published return windows",
        "pre_post": "Excellent pre/post extension option when you have a full day",
        "faq": [
            ("How rough is the water?", "Conditions vary daily; operators adjust routes and provide guidance for motion-sensitive guests."),
            ("Will I definitely see whales?", "Wildlife is never guaranteed, but this route offers among the strongest odds from Seward."),
            ("Is food included?", "Many operators provide onboard snacks or meal options depending on package."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"best_for": "Maximum wildlife and glacier value in one day", "popular": "Top-booked full marine cruise from Seward"},
    },
    {
        "slug": "glacier-wildlife-cruise",
        "label": "Glacier Wildlife Cruise",
        "hero_title": f"Glacier<br/><span class=\"{ACCENT}\">Wildlife Cruise</span>",
        "hero_lead": "Balanced duration cruise focused on tidewater glacier scenery and marine wildlife.",
        "image": "glacier_cruise",
        "intro": "A strong medium-duration alternative to longer fjord cruises, ideal for guests who want glacier viewing and wildlife without committing most of the day.",
        "bullets": [
            "Great balance of glacier payoff and schedule flexibility",
            "Often easier fit for tighter ship windows",
            "Comfortable for families and mixed ages",
            "Strong photo opportunities at glacier viewing points",
        ],
        "duration": "4.5-5 hours",
        "fitness": "Easy",
        "wildlife": "Seals, sea otters, seabirds and possible whale sightings",
        "glacier_scenic": "Tidewater glacier focus with close scenic passes where conditions allow",
        "best_for": "Guests prioritising glacier views with moderate trip length",
        "return_ship": "Very good confidence when paired to your ship's schedule",
        "pre_post": "Works for both cruise day and pre/post cruise sightseeing",
        "faq": [
            ("How is this different from Kenai Fjords full cruise?", "This option is shorter and usually more glacier-concentrated."),
            ("Can children join?", "Yes, it is commonly selected by families with younger travelers."),
            ("Do routes change?", "Yes, captains adapt for weather, sea state and wildlife activity."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"best_for": "Glacier-first sightseeing with flexible timing"},
    },
    {
        "slug": "exit-glacier-tour",
        "label": "Exit Glacier Tour",
        "hero_title": f"Exit Glacier<br/><span class=\"{ACCENT}\">Tour</span>",
        "hero_lead": "Accessible land-based glacier experience close to Seward.",
        "image": "exit_glacier",
        "intro": "Exit Glacier tours deliver high-impact glacier scenery in a shorter format, making them ideal for guests who prefer land travel or already planned a separate boat excursion.",
        "bullets": [
            "One of the easiest glacier-access choices from Seward",
            "Strong option for mixed-mobility groups with planning",
            "Can pair with SeaLife Center or scenic touring",
            "Good weather backup when marine conditions are uncertain",
        ],
        "duration": "3.5-4 hours",
        "fitness": "Easy to moderate depending on stop and walk length",
        "wildlife": "Occasional land wildlife sightings on transit routes",
        "glacier_scenic": "Primary focus on Exit Glacier valley and viewpoints",
        "best_for": "Guests wanting glacier scenery without full-day boat time",
        "return_ship": "Very high confidence for standard cruise-day scheduling",
        "pre_post": "Excellent shoulder-day activity before or after cruise",
        "faq": [
            ("Do I need hiking boots?", "Sturdy closed shoes are usually enough for common viewpoints."),
            ("Is this a hard hike?", "Most tours are light walking; always check your exact itinerary."),
            ("Can I combine this with another tour?", "Yes, many guests pair this with a short in-town activity."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"activity_level": "Mostly easy with optional moderate walking"},
    },
    {
        "slug": "seward-scenic-tour",
        "label": "Seward Scenic Tour",
        "hero_title": f"Seward Scenic<br/><span class=\"{ACCENT}\">Tour</span>",
        "hero_lead": "Relaxed overview tour of Seward highlights, viewpoints and local context.",
        "image": "scenic",
        "intro": "A low-effort way to understand Seward's geography and history while enjoying major mountain and bay viewpoints, ideal for guests who prefer gentle pacing.",
        "bullets": [
            "Minimal walking and easy logistics",
            "Good first orientation stop on arrival day",
            "Often available in short windows",
            "Pairs well with SeaLife Center visit",
        ],
        "duration": "2.5-3.5 hours",
        "fitness": "Easy",
        "wildlife": "Occasional sightings; wildlife is secondary to scenery",
        "glacier_scenic": "Strong mountain and bay panoramas, limited glacier proximity",
        "best_for": "Guests preferring low-activity touring and town context",
        "return_ship": "Very high confidence due to short duration and local routing",
        "pre_post": "Useful add-on before check-in, rail departures or evening flights",
        "faq": [
            ("Is this mostly driving?", "Yes, with short viewpoint and photo stops."),
            ("Can this replace a Kenai cruise?", "It is a different experience focused on land perspective."),
            ("Is this suitable for seniors?", "Yes, this is one of Seward's easiest excursion types."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"best_for": "Low-effort sightseeing and orientation"},
    },
    {
        "slug": "alaska-sealife-center-tour",
        "label": "Alaska SeaLife Center Tour",
        "hero_title": f"Alaska SeaLife<br/><span class=\"{ACCENT}\">Center Tour</span>",
        "hero_lead": "Family-friendly marine life and conservation experience in Seward.",
        "image": "sealife",
        "intro": "The Alaska SeaLife Center offers an educational and weather-resilient excursion with excellent access to Alaska marine species and rehabilitation stories.",
        "bullets": [
            "Strong all-weather option",
            "Easy pacing for families and multigenerational groups",
            "Combines well with scenic town touring",
            "Interactive interpretation from Alaska marine experts",
        ],
        "duration": "2-3 hours",
        "fitness": "Easy",
        "wildlife": "Marine exhibits and rehabilitation-focused species encounters",
        "glacier_scenic": "Not glacier-focused; indoor and town-coast context",
        "best_for": "Families, educational travelers and weather backup planning",
        "return_ship": "Very high confidence with downtown proximity",
        "pre_post": "Great short-format pre/post add-on",
        "faq": [
            ("Is this suitable for kids?", "Yes, it is one of Seward's best family-friendly options."),
            ("How long should we allow?", "Most guests are comfortable with a 2-3 hour visit."),
            ("Can this fit after a cruise?", "Yes, many itineraries use it as a second activity."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"popular": "Top indoor and family-friendly Seward activity"},
    },
    {
        "slug": "dog-sled-experience",
        "label": "Dog Sled Experience",
        "hero_title": f"Dog Sled<br/><span class=\"{ACCENT}\">Experience</span>",
        "hero_lead": "Meet Alaska sled dogs, handlers and mushing culture near Seward.",
        "image": "dog_sled",
        "intro": "Dog sled experiences offer cultural depth and hands-on engagement with Alaska's mushing heritage, often including kennel tours and demonstrations.",
        "bullets": [
            "Unique Alaska identity experience beyond standard sightseeing",
            "Great for families and first-time visitors",
            "Usually easy physical demand",
            "Reliable pre/post cruise activity option",
        ],
        "duration": "2.5-3.5 hours",
        "fitness": "Easy",
        "wildlife": "Domestic sled dogs and kennel environment",
        "glacier_scenic": "Secondary scenic value, primary focus is mushing culture",
        "best_for": "Guests wanting iconic Alaska dog-mushing storytelling",
        "return_ship": "High confidence with short transfer distances",
        "pre_post": "Excellent pre/post option with flexible timing",
        "faq": [
            ("Will we ride on snow?", "Formats vary by season and operator; confirm exact experience type."),
            ("Is this good for children?", "Yes, this is commonly selected by families."),
            ("Can we take photos with dogs?", "Most operators allow supervised photo moments."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"best_for": "Families and culture-focused guests"},
    },
    {
        "slug": "fishing-excursions",
        "label": "Fishing Excursions",
        "hero_title": f"Seward<br/><span class=\"{ACCENT}\">Fishing Excursions</span>",
        "hero_lead": "Saltwater fishing adventures for halibut and salmon from Seward harbor.",
        "image": "fishing",
        "intro": "Seward fishing charters are ideal for anglers who want a hands-on marine day, with options ranging from half-day outings to longer serious trips.",
        "bullets": [
            "Experienced captains with local conditions knowledge",
            "Suitable for beginners through advanced anglers",
            "Gear and guidance often included",
            "Requires more schedule planning than shorter scenic tours",
        ],
        "duration": "4-8 hours",
        "fitness": "Moderate - active participation and boat movement",
        "wildlife": "Marine sightings possible while transiting to fishing grounds",
        "glacier_scenic": "Variable scenic value depending on route and sea conditions",
        "best_for": "Anglers prioritising active, skill-based excursion time",
        "return_ship": "Good confidence only when matched carefully to ship timing",
        "pre_post": "Outstanding pre/post option with full-day flexibility",
        "faq": [
            ("Can beginners join?", "Yes, many charters welcome first-time anglers."),
            ("Is all equipment included?", "Usually yes, but confirm package details in advance."),
            ("Can I do this on a short port call?", "Only if duration and return buffers are clearly compatible."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"activity_level": "Most active excursion category from Seward"},
    },
    {
        "slug": "anchorage-transfer-with-sightseeing",
        "label": "Anchorage Transfer with Sightseeing",
        "hero_title": f"Anchorage Transfer<br/><span class=\"{ACCENT}\">with Sightseeing</span>",
        "hero_lead": "Smart one-way transfer that still gives you Alaska views and context.",
        "image": "transfer",
        "intro": "This is one of Seward's highest-utility products for cruise travelers: move between Seward and Anchorage while still seeing key landscapes and stops on route.",
        "bullets": [
            "Best fit for disembarkation or embarkation logistics",
            "Luggage-aware planning with scenic stop structure",
            "Avoids losing a day to pure transport",
            "Can align with flight times when booked early",
        ],
        "duration": "4-6 hours",
        "fitness": "Easy",
        "wildlife": "Occasional roadside sightings depending on route and season",
        "glacier_scenic": "Strong mountain and coastal corridor scenery",
        "best_for": "Guests transferring between Seward and Anchorage efficiently",
        "return_ship": "Not typically a same-ship return product; transfer-focused timing",
        "pre_post": "Primary use case is pre/post cruise movement",
        "faq": [
            ("Can I bring luggage?", "Yes, transfer products are built for luggage handling."),
            ("Is hotel drop-off available?", "Many operators offer this, confirm your endpoint details."),
            ("Can this work after a morning tour?", "Sometimes, but it depends on exact timing and transfer length."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"pre_post": "Top pre/post cruise logistics product from Seward"},
    },
    {
        "slug": "real-alaska-tour",
        "label": "Real Alaska Tour",
        "hero_title": f"Real Alaska<br/><span class=\"{ACCENT}\">Tour</span>",
        "hero_lead": "Multi-stop, high-variety day showcasing classic Alaska experiences from Seward.",
        "image": "real_alaska",
        "intro": "The Real Alaska Tour is designed for travelers who want one deep day instead of multiple short activities, combining scenic highlights, culture and regional context.",
        "bullets": [
            "Broadest all-in-one itinerary style from Seward",
            "High value for pre/post cruise extensions",
            "Great for guests who do not want to choose only one theme",
            "Best with comfortable pacing and full-day availability",
        ],
        "duration": "6-8 hours",
        "fitness": "Moderate",
        "wildlife": "Variable by route, typically mixed with scenic and cultural stops",
        "glacier_scenic": "Strong scenic variety, may include glacier viewpoints",
        "best_for": "Guests seeking maximum variety in one guided day",
        "return_ship": "Good when booked on cruise-compatible departure times",
        "pre_post": "Excellent all-day option outside strict cruise-call windows",
        "faq": [
            ("Is this too long for a cruise day?", "It can fit some schedules, but verify timing carefully."),
            ("What does it include?", "Inclusions vary by operator; expect multi-stop scenic and cultural format."),
            ("Who should book this?", "Travelers wanting depth and variety over a single-theme excursion."),
        ],
        "cta": "Enquire about this tour →",
        "cruise_snapshot": {"best_for": "Maximum variety in one full-day itinerary"},
    },
]


EXC_NAV = {ex["slug"]: ex["label"] for ex in EXCURSIONS}


def content_map() -> dict[str, str]:
    return {
        "home.html": content_home(),
        "best-seward-shore-excursions.html": content_best(),
        "seward-cruise-port-guide.html": content_port(),
        "things-to-do-in-seward-from-a-cruise-ship.html": content_things(),
        "seward-wildlife-guide.html": content_wildlife(),
        "kenai-fjords-cruise-guide.html": content_kenai_guide(),
        "exit-glacier-guide.html": content_exit_glacier_guide(),
        "seward-to-anchorage-transfer-guide.html": content_transfer_guide(),
        "seward-vs-whittier-cruise-port.html": content_vs_whittier(),
        "best-time-to-visit-seward.html": content_best_time(),
        "seward-cruise-ship-schedule.html": content_schedule(),
        "seward-cruise-planner.html": content_planner(),
        "seward-faq.html": content_faq(),
        "enquire.html": content_enquire(),
    }


def heroes() -> dict[str, str]:
    return {
        "home": hero("Resurrection Bay · Alaska", f"Seward Shore<br/><span class=\"{ACCENT}\">Excursions</span><br/>for Cruise Travelers", "Compare wildlife cruises, glacier access and transfer-ready tours built around your ship schedule.", "home", cta=("best-seward-shore-excursions", "Compare Excursions"), tags=["Kenai Fjords", "Exit Glacier", "Marine Wildlife", "Return-To-Ship Confidence"]),
        "best": hero("Independent Guide", f"Best Seward<br/><span class=\"{ACCENT}\">Shore Excursions</span>", "Compare 9 Seward tours by duration, fitness, wildlife payoff and pre/post-cruise suitability.", "best", breadcrumb="Best Excursions", cta=("enquire", "Need help choosing? →")),
        "port": hero("Cruise Passenger Guide", f"Seward<br/><span class=\"{ACCENT}\">Cruise Port Guide</span>", "Dock logistics, pickup timing and practical planning for your Seward port window.", "port", breadcrumb="Port Guide"),
        "things": hero("Port Day Timeline", f"Things To Do in<br/><span class=\"{ACCENT}\">Seward</span> from a Cruise Ship", "A practical sequence to combine top-value excursions while protecting return time.", "things", breadcrumb="Things To Do"),
        "wildlife": hero("Marine Wildlife Planning", f"Seward<br/><span class=\"{ACCENT}\">Wildlife Guide</span>", "What you can see by season and which excursions maximize marine wildlife opportunities.", "wildlife", breadcrumb="Wildlife Guide"),
        "kenai_guide": hero("National Park Focus", f"Kenai Fjords<br/><span class=\"{ACCENT}\">Cruise Guide</span>", "Route strategy, wildlife expectations and booking tips for Seward's flagship marine excursion.", "kenai", breadcrumb="Kenai Fjords Guide"),
        "exit_guide": hero("Glacier Access", f"Exit Glacier<br/><span class=\"{ACCENT}\">Guide</span>", "How to plan a land-based glacier day from Seward with realistic timing and effort.", "exit_glacier", breadcrumb="Exit Glacier Guide"),
        "transfer_guide": hero("Logistics + Sightseeing", f"Seward to Anchorage<br/><span class=\"{ACCENT}\">Transfer Guide</span>", "Choose transfer products that protect logistics while still delivering scenic value.", "transfer", breadcrumb="Transfer Guide"),
        "vs_whittier": hero("Port Comparison", f"Seward vs Whittier<br/><span class=\"{ACCENT}\">Cruise Port</span>", "Which Southcentral Alaska port setup fits your itinerary priorities.", "whittier", breadcrumb="Seward vs Whittier"),
        "best_time": hero("Seasonal Planning", f"Best Time To Visit<br/><span class=\"{ACCENT}\">Seward</span>", "Month-by-month tradeoffs for wildlife, weather and cruise-day crowd levels.", "best_time", breadcrumb="Best Time To Visit"),
        "schedule": hero("Port Calls", f"Seward Cruise<br/><span class=\"{ACCENT}\">Ship Schedule</span>", "How to align excursion choices to your date, return windows and transfer needs.", "schedule", breadcrumb="Cruise Schedule"),
        "planner": hero("Plan Your Day", f"Seward<br/><span class=\"{ACCENT}\">Cruise Planner</span>", "Checklist your priorities and build the right Seward day plan in minutes.", "planner", breadcrumb="Cruise Planner"),
        "faq": hero("Planning Answers", f"Seward<br/><span class=\"{ACCENT}\">FAQ</span>", "Quick answers to timing, wildlife, transfer and booking questions.", "faq", breadcrumb="FAQ"),
        "enquire": hero("Book and Enquire", f"Enquire About<br/><span class=\"{ACCENT}\">Seward Tours</span>", "Tell us your cruise timing and we'll recommend best-fit Seward options.", "enquire", breadcrumb="Enquire"),
    }


def pages_meta() -> list[dict]:
    return [
        dict(slug="", file_content="home.html", title=f"{SITE} | Kenai Fjords, Exit Glacier and Wildlife Tours", description="Plan Seward shore excursions for cruise passengers with independent comparisons across Kenai Fjords cruises, Exit Glacier, transfers and wildlife-focused experiences.", keywords="Seward shore excursions, Seward Alaska cruise excursions, Kenai Fjords cruise Seward", data_page="home", hero="partials/hero-home.html", preload=IMG["home"][0], extra_schema=[{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": f"{DOMAIN}/"}]),
        dict(slug="best-seward-shore-excursions", file_content="best-seward-shore-excursions.html", title="Best Seward Shore Excursions | Compare 9 Cruise-Day Options", description="Compare the best Seward shore excursions by timing, activity level, wildlife focus and pre/post-cruise suitability.", keywords="best Seward shore excursions, Seward cruise port tours, Seward excursion comparison", data_page="excursions", hero="partials/hero-best.html", preload=IMG["best"][0]),
        dict(slug="seward-cruise-port-guide", file_content="seward-cruise-port-guide.html", title="Seward Cruise Port Guide | Cruise Passenger Planning", description="Seward cruise port guide with practical pickup logistics, weather planning and excursion fit for cruise passengers.", keywords="Seward cruise port guide, Seward Alaska cruise port, Seward port day", data_page="port", hero="partials/hero-port.html", preload=IMG["port"][0]),
        dict(slug="things-to-do-in-seward-from-a-cruise-ship", file_content="things-to-do-in-seward-from-a-cruise-ship.html", title="Things to Do in Seward from a Cruise Ship", description="Sample Seward cruise-day timeline with practical sequencing for wildlife cruises, glacier touring and return margin.", keywords="things to do Seward cruise ship, Seward port day itinerary", data_page="port", hero="partials/hero-things.html", preload=IMG["things"][0]),
        dict(slug="seward-wildlife-guide", file_content="seward-wildlife-guide.html", title="Seward Wildlife Guide | Marine Life and Best Excursions", description="Seward wildlife guide for cruise passengers with marine mammal, seabird and season-aware planning tips.", keywords="Seward wildlife guide, Seward whale watching cruise passengers, Kenai Fjords wildlife", data_page="wildlife", hero="partials/hero-wildlife.html", preload=IMG["wildlife"][0]),
        dict(slug="kenai-fjords-cruise-guide", file_content="kenai-fjords-cruise-guide.html", title="Kenai Fjords Cruise Guide | Seward Planning Tips", description="Cruise-passenger guide to choosing and planning a Kenai Fjords wildlife cruise from Seward.", keywords="Kenai Fjords cruise guide, Seward Kenai Fjords tips", data_page="wildlife", hero="partials/hero-kenai_guide.html", preload=IMG["kenai"][0]),
        dict(slug="exit-glacier-guide", file_content="exit-glacier-guide.html", title="Exit Glacier Guide | Seward Cruise Passenger Tips", description="How to plan an Exit Glacier tour from Seward with realistic timing and activity expectations.", keywords="Exit Glacier guide Seward, Exit Glacier cruise excursion", data_page="wildlife", hero="partials/hero-exit_guide.html", preload=IMG["exit_glacier"][0]),
        dict(slug="seward-to-anchorage-transfer-guide", file_content="seward-to-anchorage-transfer-guide.html", title="Seward to Anchorage Transfer Guide | Sightseeing Options", description="Compare transfer-plus-sightseeing options between Seward and Anchorage for pre/post-cruise travel.", keywords="Seward to Anchorage transfer, Seward transfer sightseeing", data_page="port", hero="partials/hero-transfer_guide.html", preload=IMG["transfer"][0]),
        dict(slug="seward-vs-whittier-cruise-port", file_content="seward-vs-whittier-cruise-port.html", title="Seward vs Whittier Cruise Port | Which is Better?", description="Seward vs Whittier comparison for excursion variety, logistics and pre/post-cruise flexibility.", keywords="Seward vs Whittier cruise port, Alaska cruise port comparison", data_page="port", hero="partials/hero-vs_whittier.html", preload=IMG["whittier"][0]),
        dict(slug="best-time-to-visit-seward", file_content="best-time-to-visit-seward.html", title="Best Time to Visit Seward | Seasonal Cruise Planning", description="Best time to visit Seward by season, including wildlife, weather and crowd tradeoffs for cruise travelers.", keywords="best time to visit Seward, Seward cruise season", data_page="port", hero="partials/hero-best_time.html", preload=IMG["best_time"][0]),
        dict(slug="seward-cruise-ship-schedule", file_content="seward-cruise-ship-schedule.html", title="Seward Cruise Ship Schedule | Excursion Timing Guide", description="How to use Seward cruise schedule timing to choose tours with safer return buffers.", keywords="Seward cruise ship schedule, Seward port calls", data_page="port", hero="partials/hero-schedule.html", preload=IMG["schedule"][0]),
        dict(slug="seward-cruise-planner", file_content="seward-cruise-planner.html", title="Seward Cruise Planner | Build Your Port Day", description="Interactive Seward cruise planner checklist to match excursions with your travel priorities.", keywords="Seward cruise planner, plan Seward port day", data_page="port", hero="partials/hero-planner.html", preload=IMG["planner"][0], trust=False),
        dict(slug="seward-faq", file_content="seward-faq.html", title="Seward Shore Excursions FAQ | Cruise Planning Answers", description="Seward shore excursion FAQ with practical answers about timing, wildlife, transfers and booking.", keywords="Seward shore excursions FAQ, Seward cruise questions", data_page="faq", hero="partials/hero-faq.html", preload=IMG["faq"][0], extra_schema=[faq_schema(FAQ_QA)]),
        dict(slug="enquire", file_content="enquire.html", title="Enquire | Seward Shore Excursions", description="Enquire about Seward shore excursions and get recommendations matched to your ship and timing.", keywords="enquire Seward shore excursions, Seward tour advice", data_page="excursions", hero="partials/hero-enquire.html", preload=IMG["enquire"][0], trust=False),
    ]


def main() -> None:
    print(f"Building {SITE} site...")

    write("partials/nav.html", f"""<nav class="fixed top-0 left-0 right-0 z-50 bg-white/90 border-b border-alpine-100 shadow-sm">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-12">
      <a href="/" class="flex items-center gap-2">
        <div class="w-7 h-7 rounded-full btn-ocean flex items-center justify-center">
          <svg class="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C8 2 4 5 4 9c0 5 4 9 8 13 4-4 8-8 8-13 0-4-4-7-8-7z"/></svg>
        </div>
        <span class="font-display font-semibold text-ocean-800 text-base leading-tight">Seward<br/><span class="text-[10px] font-body font-normal text-teal-600 tracking-widest uppercase">Shore Excursions</span></span>
      </a>
      <div class="hidden lg:flex items-center gap-4 text-sm font-medium">
        <a href="/" data-nav="home" class="text-gray-600 hover:text-ocean-600 transition-colors">Home</a>
        <a href="{u('best-seward-shore-excursions')}" data-nav="excursions" class="text-gray-600 hover:text-ocean-600 transition-colors">Excursions</a>
        <a href="{u('kenai-fjords-cruise-guide')}" data-nav="kenai" class="text-gray-600 hover:text-ocean-600 transition-colors">Kenai Fjords</a>
        <a href="{u('seward-wildlife-guide')}" data-nav="wildlife" class="text-gray-600 hover:text-ocean-600 transition-colors">Wildlife</a>
        <a href="{u('seward-cruise-port-guide')}" data-nav="port" class="text-gray-600 hover:text-ocean-600 transition-colors">Port Guide</a>
        <a href="{u('seward-faq')}" data-nav="faq" class="text-gray-600 hover:text-ocean-600 transition-colors">FAQ</a>
      </div>
      <a href="{u('enquire')}" class="hidden md:inline-flex items-center gap-2 btn-ocean text-white text-sm font-semibold px-4 py-2 rounded-full shadow-md">Enquire</a>
      <button type="button" class="lg:hidden p-2 rounded-lg text-gray-600 hover:bg-sand-50" aria-label="Open menu">
        <svg class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
  </div>
</nav>""")

    exc_links = "".join(
        f'<li><a href="{u(s)}" class="hover:text-white transition-colors">{lbl}</a></li>'
        for s, lbl in EXC_NAV.items()
    )
    write("partials/footer.html", f"""<footer class="bg-gray-900 text-gray-400 py-14">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
      <div class="sm:col-span-2 lg:col-span-1">
        <a href="/" class="font-display font-semibold text-white text-lg">{SITE}</a>
        <p class="mt-3 text-sm leading-relaxed">Independent planning guide for cruise visitors to Seward, Alaska. Focused on practical excursion selection and schedule-safe return strategy.</p>
      </div>
      <div>
        <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Excursions</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="{u('best-seward-shore-excursions')}" class="hover:text-white transition-colors">All Excursions</a></li>
          {exc_links}
        </ul>
      </div>
      <div>
        <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Resources</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="{u('seward-cruise-port-guide')}" class="hover:text-white transition-colors">Port Guide</a></li>
          <li><a href="{u('things-to-do-in-seward-from-a-cruise-ship')}" class="hover:text-white transition-colors">Things To Do</a></li>
          <li><a href="{u('kenai-fjords-cruise-guide')}" class="hover:text-white transition-colors">Kenai Fjords Guide</a></li>
          <li><a href="{u('exit-glacier-guide')}" class="hover:text-white transition-colors">Exit Glacier Guide</a></li>
          <li><a href="{u('seward-to-anchorage-transfer-guide')}" class="hover:text-white transition-colors">Transfer Guide</a></li>
          <li><a href="{u('seward-vs-whittier-cruise-port')}" class="hover:text-white transition-colors">Seward vs Whittier</a></li>
          <li><a href="{u('seward-wildlife-guide')}" class="hover:text-white transition-colors">Wildlife Guide</a></li>
          <li><a href="{u('best-time-to-visit-seward')}" class="hover:text-white transition-colors">Best Time To Visit</a></li>
          <li><a href="{u('seward-cruise-ship-schedule')}" class="hover:text-white transition-colors">Cruise Schedule</a></li>
          <li><a href="{u('seward-cruise-planner')}" class="hover:text-white transition-colors">Cruise Planner</a></li>
          <li><a href="{u('seward-faq')}" class="hover:text-white transition-colors">FAQ</a></li>
          <li><a href="{u('enquire')}" class="hover:text-white transition-colors">Enquire</a></li>
        </ul>
      </div>
    </div>
    <div class="border-t border-gray-800 pt-8 text-xs text-center sm:text-left">
      <p>&copy; 2026 {SITE}. Verify timings and prices directly before booking.</p>
    </div>
  </div>
</footer>""")

    write("partials/trust-strip.html", """<section class="trust-strip" aria-label="Seward shore excursion highlights">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <ul class="trust-strip__list">
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Kenai Fjords</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Exit Glacier</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Marine Wildlife</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Return-To-Ship Confidence</li>
    </ul>
  </div>
</section>""")

    for key, html in heroes().items():
        write(f"partials/hero-{key}.html", html)

    for ex in EXCURSIONS:
        write(
            f"partials/hero-{ex['slug']}.html",
            hero(
                "Seward Shore Excursion",
                ex["hero_title"],
                ex["hero_lead"],
                ex["image"],
                breadcrumb=ex["label"],
                cta=("enquire", "Enquire about this tour →"),
            ),
        )
        write(f"content/{ex['slug']}.html", excursion_page(ex))

    for name, html in content_map().items():
        write(f"content/{name}", html)

    pages = pages_meta()
    for ex in EXCURSIONS:
        pages.append(
            dict(
                slug=ex["slug"],
                file_content=f"{ex['slug']}.html",
                title=f"{ex['label']} | Seward Shore Excursion Guide",
                description=ex["intro"].split(". ")[0].rstrip(".") + ".",
                keywords=f"Seward {ex['slug'].replace('-', ' ')}, Seward cruise excursion, Alaska shore tour",
                data_page="excursions",
                hero=f"partials/hero-{ex['slug']}.html",
                preload=IMG[ex["image"]][0],
                extra_schema=[faq_schema(ex["faq"])],
            )
        )

    for p in pages:
        slug = p["slug"]
        name = p["title"].split("|")[0].strip()
        schemas = [breadcrumb_schema(slug, name)] + p.get("extra_schema", [])
        html = page_shell(
            title=p["title"],
            description=p["description"],
            keywords=p["keywords"],
            slug=slug,
            data_page=p["data_page"],
            hero=p["hero"],
            content=p["file_content"],
            preload=p["preload"],
            trust=p.get("trust", True),
        )
        write_page(slug, inject_schemas(html, schemas))

    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    priorities = {
        "": "1.0",
        "best-seward-shore-excursions": "0.9",
        "seward-cruise-port-guide": "0.8",
    }
    for slug in [p["slug"] for p in pages]:
        loc = f"{DOMAIN}/" if not slug else f"{DOMAIN}/{slug}"
        lines += [
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{DATE}</lastmod>",
            "    <changefreq>monthly</changefreq>",
            f"    <priority>{priorities.get(slug, '0.7')}</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    write("sitemap.xml", "\n".join(lines) + "\n")

    write("package.json", '{\n  "name": "seward-shore-excursions",\n  "private": true,\n  "scripts": {\n    "build": "python3 scripts/build-seward-site.py",\n    "deploy": "wrangler deploy",\n    "preview": "python3 -m http.server 8903"\n  },\n  "devDependencies": {\n    "wrangler": "^4.94.0"\n  }\n}\n')
    write("wrangler.jsonc", '{\n  "$schema": "node_modules/wrangler/config-schema.json",\n  "name": "seward-shore-excursions",\n  "compatibility_date": "2026-06-24",\n  "observability": { "enabled": true },\n  "assets": {\n    "directory": ".",\n    "html_handling": "auto-trailing-slash"\n  },\n  "routes": [\n    {\n      "pattern": "sewardshoreexcursion.com",\n      "custom_domain": true\n    }\n  ]\n}\n')
    write("deploy.sh", f"#!/bin/bash\nset -euo pipefail\ncd \"$(dirname \"$0\")\"\nif [[ ! -f node_modules/.bin/wrangler ]]; then npm install; fi\necho \"Deploying {SITE} to Cloudflare...\"\nnpx wrangler deploy\necho \"Done. Check {DOMAIN}/ shortly.\"\n")
    (ROOT / "deploy.sh").chmod(0o755)
    write("images/ATTRIBUTION.md", "# Image attribution\n\nLocal Alaska photography assets for Seward Shore Excursions.\n")
    print("Done.")


if __name__ == "__main__":
    main()
