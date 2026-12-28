#!/usr/bin/env python3
"""Static site generator for Hira Teknik Servis.

Builds:
- dist/index.html
- dist/hizmetler/<slug>/index.html  (12 dedicated SEO service detail pages)
- dist/robots.txt
- dist/sitemap.xml
"""

from __future__ import annotations

import html
import json
import shutil
from datetime import date
from pathlib import Path

from data.brands_data import BRAND_DETAILS
from data.districts_data import DISTRICT_DETAILS
from data.service_content import SERVICE_DETAILS
from data.site_data import (
    DISTRICTS,
    FAQS,
    FEATURED_SERVICES,
    SERVICES,
    SITE,
    TRUST_BADGES,
    VALUES,
)

ROOT = Path(__file__).resolve().parent
ASSETS_DIR = ROOT / "assets"
DIST_DIR = ROOT / "dist"


ICONS: dict[str, str] = {
    "clock": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/></svg>'
    ),
    "phone": (
        '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<path d="M21 16.42v3.536a1 1 0 0 1-.93.998c-.437.03-.794.046-1.07.046-8.837 0-16-7.163-16-16 '
        '0-.276.015-.633.046-1.07A1 1 0 0 1 4.044 3H7.58a.5.5 0 0 1 .498.45c.023.23.044.413.064.552A13.901 '
        '13.901 0 0 0 9.35 8.003c.095.2.033.439-.147.567l-2.158 1.542a13.047 13.047 0 0 0 6.844 6.844l1.54-2.154 '
        'a.462.462 0 0 1 .573-.149 13.9 13.9 0 0 0 4 1.205c.139.02.322.041.55.064a.5.5 0 0 1 .449.498z"/></svg>'
    ),
    "whatsapp": (
        '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38'
        'a9.86 9.86 0 0 0 4.74 1.2h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.816 '
        '9.816 0 0 0 12.04 2Zm5.82 14.12c-.25.7-1.45 1.33-2 1.42-.51.08-1.15.11-1.85-.12-.43-.14'
        '-.98-.32-1.69-.63-2.97-1.28-4.91-4.29-5.06-4.49-.15-.2-1.2-1.6-1.2-3.05 0-1.45.76-2.16 '
        '1.03-2.46.27-.3.59-.37.79-.37.2 0 .4 0 .57.01.18.01.43-.07.67.51.25.6.84 2.06.92 2.21.07'
        '.15.12.33.02.53-.1.2-.15.32-.3.5-.15.17-.31.39-.44.52-.15.15-.3.31-.13.6.17.3.76 1.25 '
        '1.63 2.03 1.12 1 2.06 1.31 2.36 1.46.3.15.47.12.64-.07.17-.2.74-.86.94-1.16.2-.3.4-.25'
        '.67-.15.27.1 1.72.81 2.02.96.3.15.5.22.57.34.07.13.07.72-.18 1.41Z"/></svg>'
    ),
    "arrow_right": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    ),
    "arrow_ne": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M7 17 17 7M9 7h8v8"/></svg>'
    ),
    "chevron_down": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="m6 9 6 6 6-6"/></svg>'
    ),
    "check": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M20 6 9 17l-5-5"/></svg>'
    ),
    "close": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M17 7 7 17M7 7l10 10"/></svg>'
    ),
    "menu": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" aria-hidden="true">'
        '<path d="M4 7h16"/>'
        '<path d="M8 12h12"/>'
        '<path d="M5 17h15"/></svg>'
    ),
    "shield": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'
        '<path d="m9 12 2 2 4-4"/></svg>'
    ),
    "clock_fast": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<circle cx="14" cy="12" r="8"/><path d="M14 8v4l2.5 2"/>'
        '<path d="M2 9h3M1 12h4M2 15h3"/></svg>'
    ),
    "badge": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<circle cx="12" cy="9" r="6"/><path d="m9 9 2 2 4-4"/>'
        '<path d="m15.5 14 1.5 8-5-2.8L7 22l1.5-8"/></svg>'
    ),
    "coins": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<ellipse cx="9" cy="7" rx="5.5" ry="2.2"/>'
        '<path d="M3.5 7v4c0 1.2 2.5 2.2 5.5 2.2s5.5-1 5.5-2.2V7"/>'
        '<path d="M3.5 11v4c0 1.2 2.5 2.2 5.5 2.2s5.5-1 5.5-2.2v-4"/>'
        '<ellipse cx="16" cy="14" rx="4.5" ry="1.8"/>'
        '<path d="M11.5 14v4c0 1 2 1.8 4.5 1.8s4.5-.8 4.5-1.8v-4"/></svg>'
    ),
}


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def brand_mark_svg(grad_id: str = "hiraBg") -> str:
    """Minimal geometric H monogram logo."""
    return (
        '<svg class="brand-mark" viewBox="0 0 44 44" fill="none" aria-hidden="true">'
        f'<rect x="1.5" y="1.5" width="41" height="41" rx="10" fill="url(#{grad_id})" stroke="#F7C216" stroke-width="1.6"/>'
        '<path d="M12.5 11.5h5.2v21h-5.2v-21Z" fill="#FFFFFF"/>'
        '<path d="M26.3 11.5h5.2v21h-5.2v-21Z" fill="#FFFFFF"/>'
        '<path d="M12.5 19.6h19v4.8h-19v-4.8Z" fill="#F7C216"/>'
        "<defs>"
        f'<linearGradient id="{grad_id}" x1="0" y1="0" x2="44" y2="44" gradientUnits="userSpaceOnUse">'
        '<stop stop-color="#0E2E5E"/>'
        '<stop offset="1" stop-color="#041126"/>'
        "</linearGradient>"
        "</defs>"
        "</svg>"
    )


def render_shell(
    *,
    prefix: str,
    title: str,
    description: str,
    canonical: str,
    json_ld: str,
    body_html: str,
    active_nav: str = "home",
    preload_hero: bool = False,
    robots: str = "index, follow",
) -> str:
    dropdown_links = "\n".join(
        f'<a href="{prefix}hizmetler/{esc(s["slug"])}/">{esc(s["title"])}</a>'
        for s in SERVICES
    )

    district_dropdown_links = "\n".join(
        f'<a href="{prefix}izmir/{esc(d["slug"])}/">{esc(d["name"])}</a>'
        for d in DISTRICT_DETAILS
    )

    brand_dropdown_links = "\n".join(
        f'<a href="{prefix}markalar/{esc(b["slug"])}/">{esc(b["name"])}</a>'
        for b in BRAND_DETAILS
    )

    footer_services = "\n".join(
        f'<li><a href="{prefix}hizmetler/{esc(s["slug"])}/">{esc(s["title"])}</a></li>'
        for s in SERVICES[:6]
    )

    footer_districts = "\n".join(
        f'<li><a href="{prefix}izmir/{esc(d["slug"])}/">{esc(d["name"])} Teknik Servis</a></li>'
        for d in DISTRICT_DETAILS[:6]
    )

    home_href = prefix if prefix else "./"
    preload_tag = (
        f'<link rel="preload" as="image" href="{prefix}assets/hero_service.jpg" fetchpriority="high">'
        if preload_hero
        else ""
    )
    year = date.today().year

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="keywords" content="{esc(SITE["keywords"])}">
  <meta name="robots" content="{esc(robots)}">
  <meta name="theme-color" content="#061833">
  <link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg?v=2">
  <link rel="apple-touch-icon" href="{prefix}assets/favicon.svg?v=2">
  <link rel="canonical" href="{esc(canonical)}">

  <meta property="og:type" content="website">
  <meta property="og:locale" content="tr_TR">
  <meta property="og:site_name" content="{esc(SITE["brand"])}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(SITE["domain"])}/assets/hero_service.jpg">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{esc(SITE["domain"])}/assets/hero_service.jpg">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap">

  {preload_tag}
  <link rel="stylesheet" href="{prefix}assets/style.css?v=8">

  <script type="speculationrules">
    {{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}
  </script>
  {json_ld}
</head>
<body>
  <a class="skip-link" href="#icerik">İçeriğe geç</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{home_href}" aria-label="{esc(SITE['brand'])} Ana Sayfa">
        {brand_mark_svg("hiraHdr")}
        <span class="brand-wordmark">
          <span class="brand-line1">{esc(SITE["brand_line1"])}</span>
          <span class="brand-line2">{esc(SITE["brand_line2"])}</span>
        </span>
      </a>

      <nav class="nav-desktop" aria-label="Ana menü">
        <a class="nav-link{' is-active' if active_nav == 'home' else ''}" href="{home_href}">Ana Sayfa</a>
        <div class="nav-drop">
          <button class="nav-drop-btn{' is-active' if active_nav == 'services' else ''}" type="button" aria-haspopup="true">
            <span>Hizmetlerimiz</span>
            {ICONS["chevron_down"]}
          </button>
          <div class="nav-drop-menu">
            {dropdown_links}
          </div>
        </div>
        <div class="nav-drop">
          <button class="nav-drop-btn{' is-active' if active_nav == 'brands' else ''}" type="button" aria-haspopup="true">
            <span>Markalar</span>
            {ICONS["chevron_down"]}
          </button>
          <div class="nav-drop-menu nav-drop-menu-cols">
            {brand_dropdown_links}
          </div>
        </div>
        <div class="nav-drop">
          <button class="nav-drop-btn{' is-active' if active_nav == 'districts' else ''}" type="button" aria-haspopup="true">
            <span>Bölgelerimiz</span>
            {ICONS["chevron_down"]}
          </button>
          <div class="nav-drop-menu nav-drop-menu-cols">
            {district_dropdown_links}
          </div>
        </div>
        <a class="nav-link{' is-active' if active_nav == 'about' else ''}" href="{prefix}hakkimizda/">Hakkımızda</a>
        <a class="nav-link{' is-active' if active_nav == 'contact' else ''}" href="{prefix}iletisim/">İletişim</a>
      </nav>

      <a class="header-phone" href="{esc(SITE['phone_href'])}" aria-label="Hemen Ara {esc(SITE['phone_display'])}">
        {ICONS["phone"]}
        <span class="header-phone-sep" aria-hidden="true"></span>
        <span>{esc(SITE["phone_display"])}</span>
      </a>

      <button class="menu-toggle" type="button" data-menu-toggle aria-label="Menüyü aç" aria-controls="mobile-drawer" aria-expanded="false">
        {ICONS["menu"]}
      </button>
    </div>
  </header>

  <div class="nav-backdrop" data-menu-backdrop hidden></div>
  <aside class="nav-drawer" id="mobile-drawer" data-mobile-nav aria-label="Mobil menü" aria-hidden="true">
    <div class="nav-drawer-head">
      <a class="brand" href="{home_href}">
        {brand_mark_svg("hiraDrw")}
        <span class="brand-wordmark">
          <span class="brand-line1">{esc(SITE["brand_line1"])}</span>
          <span class="brand-line2">{esc(SITE["brand_line2"])}</span>
        </span>
      </a>
      <button class="drawer-close" type="button" data-menu-close aria-label="Menüyü kapat">
        {ICONS["close"]}
      </button>
    </div>
    <nav class="nav-drawer-links">
      <a class="drawer-link" href="{home_href}">Ana Sayfa</a>

      <div class="drawer-group">
        <button class="drawer-acc-btn" type="button" data-drawer-acc aria-expanded="false">
          <span>Hizmetlerimiz</span>
          {ICONS["chevron_down"]}
        </button>
        <div class="drawer-sub">
          {dropdown_links}
        </div>
      </div>

      <div class="drawer-group">
        <button class="drawer-acc-btn" type="button" data-drawer-acc aria-expanded="false">
          <span>Markalar</span>
          {ICONS["chevron_down"]}
        </button>
        <div class="drawer-sub drawer-sub-cols">
          {brand_dropdown_links}
        </div>
      </div>

      <div class="drawer-group">
        <button class="drawer-acc-btn" type="button" data-drawer-acc aria-expanded="false">
          <span>Bölgelerimiz</span>
          {ICONS["chevron_down"]}
        </button>
        <div class="drawer-sub drawer-sub-cols">
          {district_dropdown_links}
        </div>
      </div>

      <a class="drawer-link" href="{prefix}hakkimizda/">Hakkımızda</a>
      <a class="drawer-link" href="{prefix}#sss">Sıkça Sorulan Sorular</a>
      <a class="drawer-link" href="{prefix}iletisim/">İletişim</a>
    </nav>
    <div class="nav-drawer-cta">
      <a class="btn btn-gold" style="width:100%" href="{esc(SITE['phone_href'])}">
        {ICONS["phone"]} {esc(SITE["phone_display"])}
      </a>
      <a class="btn btn-whatsapp" style="width:100%" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
        {ICONS["whatsapp"]} WhatsApp Destek
      </a>
    </div>
  </aside>

  <main id="icerik">
    {body_html}
  </main>

  <footer class="site-footer" id="iletisim">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="brand" href="{home_href}">
            {brand_mark_svg("hiraFtr")}
            <span class="brand-wordmark">
              <span class="brand-line1">{esc(SITE["brand_line1"])}</span>
              <span class="brand-line2">{esc(SITE["brand_line2"])}</span>
            </span>
          </a>
          <p style="margin:14px 0 0;max-width:300px">
            İzmir ve ilçelerinde klima, kombi, iklimlendirme, soğutma ve beyaz eşya özel teknik servisi.
          </p>
          <a class="footer-phone" href="{esc(SITE['phone_href'])}">{esc(SITE["phone_display"])}</a>
          <div>Her Gün &bull; 08:00 – 22:00</div>
        </div>

        <div>
          <h3 class="footer-title">Hizmetlerimiz</h3>
          <ul class="footer-links">
            {footer_services}
          </ul>
        </div>

        <div>
          <h3 class="footer-title">İzmir İlçeleri</h3>
          <ul class="footer-links">
            {footer_districts}
          </ul>
        </div>

        <div>
          <h3 class="footer-title">Hızlı Erişim</h3>
          <ul class="footer-links">
            <li><a href="{home_href}">Ana Sayfa</a></li>
            <li><a href="{prefix}#hizmetler">Hizmetlerimiz</a></li>
            <li><a href="{prefix}#markalar">Markalar</a></li>
            <li><a href="{prefix}hakkimizda/">Hakkımızda</a></li>
            <li><a href="{prefix}#bolgeler">Hizmet Bölgeleri</a></li>
            <li><a href="{prefix}#sss">SSS</a></li>
            <li><a href="{prefix}iletisim/">İletişim</a></li>
            <li><a href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">WhatsApp Destek</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <span>&copy; {year} {esc(SITE["brand"])} — Tüm hakları saklıdır.</span>
        <nav class="footer-legal" aria-label="Yasal sayfalar">
          <a href="{prefix}gizlilik-politikasi/">Gizlilik Politikası</a>
          <a href="{prefix}kvkk/">KVKK</a>
          <a href="{prefix}cerez-politikasi/">Çerez Politikası</a>
          <a href="{prefix}kullanim-kosullari/">Kullanım Koşulları</a>
        </nav>
      </div>
    </div>
  </footer>

  <div class="mobile-cta" role="region" aria-label="Hızlı iletişim">
    <a class="mobile-cta-call" href="{esc(SITE['phone_href'])}">
      {ICONS["phone"]} Hemen Ara
    </a>
    <a class="mobile-cta-wa" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
      {ICONS["whatsapp"]} WhatsApp
    </a>
  </div>

  <script src="{prefix}assets/site.js" defer></script>
</body>
</html>
"""


def build_home_json_ld() -> str:
    local_business = {
        "@context": "https://schema.org",
        "@type": "HVACBusiness",
        "name": SITE["brand"],
        "alternateName": ["Hira Teknik", "Hira İklimlendirme", "Hira Soğutma", "Hira Beyaz Eşya"],
        "url": SITE["domain"] + "/",
        "telephone": SITE["phone_e164"],
        "priceRange": "$$",
        "openingHours": SITE["hours_schema"],
        "image": f"{SITE['domain']}/assets/hero_service.jpg",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "İzmir",
            "addressRegion": "İzmir",
            "addressCountry": "TR",
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": 38.4237,
            "longitude": 27.1428,
        },
        "knowsAbout": [
            "İzmir Kombi Servisi",
            "İzmir Kombi Tamiri",
            "İzmir Klima Servisi",
            "İzmir Klima Tamiri",
            "İzmir Klima Bakımı ve Montajı",
            "İzmir Beyaz Eşya Servisi",
            "İzmir Beyaz Eşya Tamiri",
            "İzmir Petek Temizliği",
            "İzmir Klima Gaz Dolumu",
            *[f"İzmir {b['name']} Servisi" for b in BRAND_DETAILS],
        ],
        "areaServed": [
            {"@type": "City", "name": SITE["city"]},
            *[{"@type": "AdministrativeArea", "name": f"{d}, İzmir"} for d in DISTRICTS],
        ],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Klima, Kombi ve Beyaz Eşya Teknik Servis Hizmetleri",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": s["title"],
                        "description": s["short"],
                        "url": f"{SITE['domain']}/hizmetler/{s['slug']}/",
                    },
                }
                for s in SERVICES
            ],
        },
    }

    faq_page = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["q"],
                "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
            }
            for item in FAQS
        ],
    }

    payload = json.dumps([local_business, faq_page], ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{payload}</script>'


def build_service_json_ld(service: dict, detail: dict) -> str:
    url = f"{SITE['domain']}/hizmetler/{service['slug']}/"
    alt_names = [v.strip() for v in service.get("variants", "").split(",") if v.strip()]
    data = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": f"İzmir {service['title']}",
            "alternateName": [f"İzmir {v}" for v in alt_names],
            "serviceType": service["title"],
            "description": service["intro"],
            "url": url,
            "image": f"{SITE['domain']}/assets/{service['image']}",
            "areaServed": [
                {"@type": "City", "name": SITE["city"]},
                *[{"@type": "AdministrativeArea", "name": f"{d}, İzmir"} for d in DISTRICTS],
            ],
            "provider": {
                "@type": "HVACBusiness",
                "name": SITE["brand"],
                "telephone": SITE["phone_e164"],
                "url": SITE["domain"] + "/",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "Hizmetlerimiz", "item": SITE["domain"] + "/#hizmetler"},
                {"@type": "ListItem", "position": 3, "name": service["title"], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in detail["faqs"]
            ],
        },
    ]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{payload}</script>'


def render_homepage() -> str:
    trust_html = "\n".join(
        f'<div class="trust-item">{ICONS[b["icon"]]}<span class="trust-title">{esc(b["title"])}</span></div>'
        for b in TRUST_BADGES
    )

    featured_html = "\n".join(
        f"""
        <a class="featured-card" href="{esc(card['href'])}">
          <img
            class="featured-card-img"
            src="assets/{esc(card['image'])}"
            alt="{esc(card['alt'])}"
            width="640"
            height="360"
            loading="eager"
            decoding="async"
          >
          <div class="featured-card-content">
            <h3>{esc(card['title_line1'])}<br>{esc(card['title_line2'])}</h3>
            <span class="circle-arrow-gold" aria-hidden="true">{ICONS['arrow_right']}</span>
          </div>
        </a>"""
        for card in FEATURED_SERVICES
    )

    services_html = "\n".join(
        f"""
        <article class="service-card" id="hizmet-{esc(s['slug'])}">
          <a class="service-card-media" href="hizmetler/{esc(s['slug'])}/" tabindex="-1" aria-hidden="true">
            <img
              src="assets/{esc(s['image'])}?v=2"
              alt="İzmir {esc(s['title'])}"
              width="640"
              height="400"
              loading="lazy"
              decoding="async"
            >
          </a>
          <div class="service-card-body">
            <h3 class="service-card-title">
              <a href="hizmetler/{esc(s['slug'])}/">{esc(s['title'])}</a>
            </h3>
            <p class="service-card-desc">{esc(s['short'])}</p>
            <div class="service-card-actions">
              <a class="btn-card-primary" href="{esc(SITE['phone_href'])}">
                {ICONS['phone']}
                <span>Servis Talebi</span>
              </a>
              <a class="btn-card-detail" href="hizmetler/{esc(s['slug'])}/">
                <span>Detay</span>
                {ICONS['arrow_ne']}
              </a>
            </div>
          </div>
        </article>"""
        for s in SERVICES
    )

    values_html = "\n".join(
        f"""
        <div class="value-row">
          <span class="value-num">{esc(v['num'])}</span>
          <div>
            <h3>{esc(v['title'])}</h3>
            <p>{esc(v['desc'])}</p>
          </div>
        </div>"""
        for v in VALUES
    )

    districts_html = "\n".join(
        f'<a class="district-link" href="izmir/{esc(d["slug"])}/" title="{esc(d["name"])} Teknik Servis">'
        f'<span>{esc(d["name"])}</span>{ICONS["arrow_ne"]}</a>'
        for d in DISTRICT_DETAILS
    )

    brands_html = "\n".join(
        f'<a class="brand-tile" href="markalar/{esc(b["slug"])}/" title="İzmir {esc(b["name"])} Servisi">'
        f'<span>{esc(b["name"])}</span>{ICONS["arrow_ne"]}</a>'
        for b in BRAND_DETAILS
    )

    faq_html = "\n".join(
        f"""
        <div class="faq-item{' is-open' if i == 0 else ''}">
          <button class="faq-trigger" type="button" data-faq-trigger aria-expanded="{'true' if i == 0 else 'false'}">
            <span>{esc(item['q'])}</span>
            <span class="faq-plus" aria-hidden="true">+</span>
          </button>
          <div class="faq-panel">
            <p style="margin:0">{esc(item['a'])}</p>
          </div>
        </div>"""
        for i, item in enumerate(FAQS)
    )

    body = f"""
    <section class="hero" id="top">
      <img
        class="hero-bg"
        src="assets/hero_service.jpg"
        alt="Hira Teknik Servis uzmanı klima arıza tespiti ve bakımı yaparken"
        width="1400"
        height="788"
        loading="eager"
        decoding="async"
        fetchpriority="high"
      >
      <div class="hero-scrim" aria-hidden="true"></div>
      <div class="hero-arc" aria-hidden="true"></div>
      <div class="container hero-inner">
        <div class="hero-content">
          <div class="hero-kicker">
            <span class="hero-kicker-line" aria-hidden="true"></span>
            <span>İZMİR &bull; HİRA TEKNİK SERVİS</span>
          </div>
          <h1>
            Klima, Kombi ve
            <span class="accent">Beyaz Eşya Servisi</span>
          </h1>
          <p class="hero-subtitle">
            İzmir genelinde her marka cihaz için bakım, onarım ve montaj.
          </p>
          <div class="hero-actions">
            <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
              <span>Servis Talebi Oluştur</span>
              {ICONS["arrow_ne"]}
            </a>
            <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
              {ICONS["whatsapp"]}
              <span>WhatsApp</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="trust-strip" aria-label="Hizmet avantajlarımız">
      <div class="container trust-grid">
        {trust_html}
      </div>
    </section>

    <section class="section" id="hizmetler">
      <div class="container">
        <div class="section-head-left">
          <span class="section-kicker">Hizmetlerimiz</span>
          <h2>Her Marka Tamiri ve Bakımı Yapılır</h2>
          <p>İzmir genelinde klima, kombi, iklimlendirme, soğutma ve beyaz eşya için kapsamlı özel teknik servis.</p>
        </div>
        <div class="services-cards-grid">
          {services_html}
        </div>
      </div>
    </section>

    <section class="intro-dark-band" id="bizi-taniyalim">
      <div class="container intro-dark-grid">
        <div class="intro-dark-copy">
          <span class="section-kicker">Bizi Tanıyalım</span>
          <h2>İzmir'de İşini Temiz ve <span>Sözünde Yapan</span> Teknik Servis</h2>
          <p>
            Hira Teknik Servis olarak amacımız arızayı geçici çözümlerle ertelemek değil, ilk
            seferde doğru teşhisle kalıcı olarak gidermektir. Klima, kombi, soğutma ve beyaz eşya
            alanında deneyimli saha ekibimizle İzmir'in dört bir yanına ulaşıyoruz.
          </p>
          <p>
            İşleme başlamadan önce arızayı ve maliyeti açıkça paylaşır, onayınız olmadan hiçbir
            ek işlem yapmayız. Yaptığımız her onarımın arkasında duruyoruz.
          </p>
          <div class="intro-dark-actions">
            <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
              {ICONS["phone"]}
              <span>{esc(SITE["phone_display"])}</span>
            </a>
            <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
              {ICONS["whatsapp"]}
              <span>WhatsApp</span>
            </a>
          </div>
        </div>

        <div class="intro-stats-grid">
          <div class="intro-stat">
            <div class="intro-stat-val">18+ İlçe</div>
            <div class="intro-stat-lbl">İzmir merkez ve çevre ilçelerde yaygın servis ağı</div>
          </div>
          <div class="intro-stat">
            <div class="intro-stat-val">Aynı Gün</div>
            <div class="intro-stat-lbl">Hızlı planlama ile gün içinde yerinde arıza tespiti</div>
          </div>
          <div class="intro-stat">
            <div class="intro-stat-val">7 Gün</div>
            <div class="intro-stat-lbl">Her gün 08:00 – 22:00 kesintisiz teknik destek</div>
          </div>
          <div class="intro-stat">
            <div class="intro-stat-val">Garantili</div>
            <div class="intro-stat-lbl">Tüm işçilik ve parça değişimlerinde servis güvencesi</div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-border" id="hakkimizda">
      <div class="container about-grid">
        <div class="about-copy">
          <span class="section-kicker">Hakkımızda</span>
          <h2>İzmir'de Güvenilir ve Hızlı Teknik Servis</h2>
          <p>
            İzmir genelinde <strong>Hira İklimlendirme</strong>, <strong>Hira Soğutma</strong> ve
            <strong>Hira Beyaz Eşya</strong> çözümlerini tek çatı altında sunan
            <strong>Hira Teknik Servis</strong>; klima bakım &amp; montaj, kombi bakım &amp; onarım,
            buzdolabı, çamaşır, kurutma, bulaşık makinesi, fırın, ocak, davlumbaz tamiri, klima
            gaz dolumu ve petek temizliği hizmetlerinde yanınızdadır.
          </p>
          <p>
            Amacımız arızayı geçici değil kalıcı olarak çözmek; cihazlarınızın ömrünü uzatan
            periyodik bakımlarla şeffaf, garantili ve zamanında servis sağlamaktır.
          </p>
          <div class="about-cta">
            <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
              {ICONS["whatsapp"]}
              <span>WhatsApp Servis Kaydı</span>
            </a>
            <a class="about-phone" href="{esc(SITE['phone_href'])}">{esc(SITE["phone_display"])}</a>
          </div>
        </div>
        <div class="values-list">
          {values_html}
        </div>
      </div>
    </section>

    <section class="districts-band" id="bolgeler">
      <div class="container districts-layout">
        <div>
          <span class="section-kicker">Hizmet Bölgeleri</span>
          <h2>İzmir ve Tüm İlçelerinde Yerinde Servis</h2>
          <p>
            Merkez ilçelerden çevre bölgelere kadar geniş servis ağımızla aynı gün arıza tespiti
            ve garantili onarım desteği sağlıyoruz.
          </p>
          <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
            {ICONS["phone"]}
            <span>{esc(SITE["phone_display"])}</span>
          </a>
        </div>
        <div class="district-links">
          {districts_html}
        </div>
      </div>
    </section>

    <section class="section" id="markalar">
      <div class="container">
        <div class="section-head-left">
          <span class="section-kicker">Markalar</span>
          <h2>Hizmet Verdiğimiz Başlıca Markalar</h2>
          <p>
            İzmir genelinde aşağıdaki tüm markaların klima, kombi ve beyaz eşya cihazları için
            bağımsız özel teknik servis olarak bakım ve onarım hizmeti sunuyoruz.
          </p>
        </div>
        <div class="brands-grid">
          {brands_html}
        </div>
      </div>
    </section>

    <section class="section section-border" id="sss">
      <div class="container faq-wrap">
        <div class="section-head-left">
          <span class="section-kicker">Sıkça Sorulan Sorular</span>
          <h2>Merak Edilenler</h2>
        </div>
        <div class="faq-list">
          {faq_html}
        </div>
      </div>
    </section>
    """

    return render_shell(
        prefix="",
        title=SITE["title"],
        description=SITE["description"],
        canonical=SITE["domain"] + "/",
        json_ld=build_home_json_ld(),
        body_html=body,
        active_nav="home",
        preload_hero=True,
    )


def render_service_page(service: dict) -> str:
    prefix = "../../"
    detail = SERVICE_DETAILS[service["slug"]]

    paragraphs_html = "\n".join(f"<p>{esc(p)}</p>" for p in detail["paragraphs"])

    issues_html = "\n".join(
        f"""
        <div class="detail-issue">
          <h4>{esc(title)}</h4>
          <p>{esc(desc)}</p>
        </div>"""
        for title, desc in detail["detailed_issues"]
    )

    tips_html = "\n".join(
        f'<li>{ICONS["check"]}<span>{esc(tip)}</span></li>'
        for tip in detail["tips"]
    )

    faq_html = "\n".join(
        f"""
        <div class="faq-item{' is-open' if i == 0 else ''}">
          <button class="faq-trigger" type="button" data-faq-trigger aria-expanded="{'true' if i == 0 else 'false'}">
            <span>{esc(q)}</span>
            <span class="faq-plus" aria-hidden="true">+</span>
          </button>
          <div class="faq-panel">
            <p style="margin:0">{esc(a)}</p>
          </div>
        </div>"""
        for i, (q, a) in enumerate(detail["faqs"])
    )

    districts_chips = "\n".join(
        f'<a class="detail-district" href="{prefix}izmir/{esc(d["slug"])}/">{esc(d["name"])} {esc(service["title"])}</a>'
        for d in DISTRICT_DETAILS
    )

    matching_brands = [b for b in BRAND_DETAILS if service["slug"] in b["service_slugs"]]
    brand_chips = "\n".join(
        f'<a class="detail-district" href="{prefix}markalar/{esc(b["slug"])}/">{esc(b["name"])} {esc(service["title"])}</a>'
        for b in matching_brands
    )
    brand_section_html = (
        f"""
          <section class="detail-block" id="hizmet-markalar">
            <h2>Hizmet Verdiğimiz {esc(service['title'])} Markaları</h2>
            <p>
              İzmir genelinde aşağıdaki tüm markalar için bağımsız özel teknik servis olarak
              {esc(service.get('variants', service['title'].lower()))} hizmeti sunuyoruz:
            </p>
            <div class="detail-districts">
              {brand_chips}
            </div>
          </section>"""
        if matching_brands
        else ""
    )

    related_cards = "\n".join(
        f"""
        <article class="service-card">
          <a class="service-card-media" href="{prefix}hizmetler/{esc(other['slug'])}/" tabindex="-1" aria-hidden="true">
            <img
              src="{prefix}assets/{esc(other['image'])}?v=2"
              alt="İzmir {esc(other['title'])}"
              width="640"
              height="400"
              loading="lazy"
              decoding="async"
            >
          </a>
          <div class="service-card-body">
            <h3 class="service-card-title">
              <a href="{prefix}hizmetler/{esc(other['slug'])}/">{esc(other['title'])}</a>
            </h3>
            <p class="service-card-desc">{esc(other['short'])}</p>
            <div class="service-card-actions">
              <a class="btn-card-primary" href="{esc(SITE['phone_href'])}">
                {ICONS['phone']}
                <span>Servis Talebi</span>
              </a>
              <a class="btn-card-detail" href="{prefix}hizmetler/{esc(other['slug'])}/">
                <span>Detay</span>
                {ICONS['arrow_ne']}
              </a>
            </div>
          </div>
        </article>"""
        for other in [s for s in SERVICES if s["slug"] != service["slug"]][:3]
    )

    body = f"""
    <section class="page-hero page-hero-service">
      <img
        class="page-hero-bg page-hero-bg-service"
        src="{prefix}assets/{esc(service['image'])}?v=2"
        alt="İzmir {esc(service['title'])} – Hira Teknik Servis"
        width="760"
        height="475"
        loading="eager"
        decoding="async"
        fetchpriority="high"
      >
      <div class="page-hero-scrim page-hero-scrim-service" aria-hidden="true"></div>
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{prefix}">Ana Sayfa</a>
          <span aria-hidden="true">/</span>
          <a href="{prefix}#hizmetler">Hizmetler</a>
          <span aria-hidden="true">/</span>
          <span>{esc(service['title'])}</span>
        </nav>
        <h1>İzmir <span>{esc(service['title'])}</span></h1>
        <p class="page-hero-lead">{esc(service['short'])}</p>
        <div class="hero-actions" style="margin-top:24px">
          <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
            {ICONS["phone"]}
            <span>Hemen Ara: {esc(SITE['phone_display'])}</span>
          </a>
          <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
            {ICONS["whatsapp"]}
            <span>WhatsApp</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container detail-grid">
        <article class="detail-main">
          <section id="genel-bakis">
            <h2>İzmir {esc(service['title'])} — Uzman Tamir, Bakım ve Onarım</h2>
            {paragraphs_html}
            <p>
              İzmir'de <strong>{esc(service.get('variants', service['title'].lower()))}</strong>
              ihtiyaçlarınız için haftanın 7 günü (08:00 – 22:00) aynı gün yerinde teknik destek sağlıyoruz.
            </p>
          </section>

          <section class="detail-block" id="arizalar">
            <h2>En Sık Çözüm Sağladığımız Arızalar ve İşlemler</h2>
            <div class="detail-issues-grid">
              {issues_html}
            </div>
          </section>

          <section class="detail-block" id="surec">
            <h2>Servis Sürecimiz Nasıl İşler?</h2>
            <div class="detail-steps">
              <div class="detail-step">
                <span>01</span>
                <div>
                  <h4>Hızlı Servis Kaydı</h4>
                  <p>{esc(SITE['phone_display'])} numaramızdan veya WhatsApp üzerinden cihaz markasını ve arızayı iletin.</p>
                </div>
              </div>
              <div class="detail-step">
                <span>02</span>
                <div>
                  <h4>Yerinde Arıza Tespiti &amp; Net Fiyat</h4>
                  <p>Teknisyenimiz adresinize gelerek teknik ölçüm yapar, işlem ve maliyeti onayınıza sunar.</p>
                </div>
              </div>
              <div class="detail-step">
                <span>03</span>
                <div>
                  <h4>Garantili Onarım &amp; Bakım</h4>
                  <p>Onayınız sonrası kaliteli yedek parça ve temiz işçilikle onarım gerçekleştirilir.</p>
                </div>
              </div>
              <div class="detail-step">
                <span>04</span>
                <div>
                  <h4>Performans Testi &amp; Teslim</h4>
                  <p>Cihazınız tüm fonksiyonlarıyla test edilerek servis garantisiyle teslim edilir.</p>
                </div>
              </div>
            </div>
          </section>

          <section class="detail-block" id="ipuclari">
            <h2>Uzman Bakım ve Kullanım Önerileri</h2>
            <ul class="detail-list">
              {tips_html}
            </ul>
          </section>

          {brand_section_html}

          <section class="detail-block" id="bolgeler">
            <h2>İzmir {esc(service['title'])} Hizmet Bölgelerimiz</h2>
            <p>
              Hira Teknik Servis olarak İzmir'in merkez ve çevre ilçelerinin tamamında haftanın
              7 günü (08:00 – 22:00) aynı gün {esc(service['title'].lower())} desteği sunuyoruz:
            </p>
            <div class="detail-districts">
              {districts_chips}
            </div>
          </section>

          <section class="detail-block" id="hizmet-sss">
            <h2>{esc(service['title'])} Hakkında Sıkça Sorulan Sorular</h2>
            <div class="faq-list">
              {faq_html}
            </div>
          </section>
        </article>

        <aside class="detail-sidebar">
          <div class="detail-sticky">
            <div class="detail-box">
              <h3>Hızlı Servis Kaydı</h3>
              <p>İzmir genelinde aynı gün {esc(service['title'].lower())} için hemen ulaşın.</p>
              <a class="btn btn-gold" style="width:100%;margin-bottom:10px" href="{esc(SITE['phone_href'])}">
                {ICONS["phone"]} {esc(SITE['phone_display'])}
              </a>
              <a class="btn btn-whatsapp" style="width:100%" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
                {ICONS["whatsapp"]} WhatsApp'tan Yaz
              </a>
              <div class="detail-hours">Her Gün &bull; 08:00 – 22:00</div>
              <ul class="detail-box-perks">
                <li>{ICONS["check"]}<span>Aynı gün yerinde arıza tespiti</span></li>
                <li>{ICONS["check"]}<span>Onaylı ve şeffaf fiyatlandırma</span></li>
                <li>{ICONS["check"]}<span>İşçilik ve parça servis garantisi</span></li>
                <li>{ICONS["check"]}<span>Her marka için özel teknik servis</span></li>
              </ul>
            </div>

            <nav class="detail-toc" aria-label="Sayfa içi bağlantılar">
              <h4>Bu Sayfada</h4>
              <a href="#genel-bakis">Hizmet Özeti</a>
              <a href="#arizalar">Sık Görülen Arızalar</a>
              <a href="#surec">Servis Sürecimiz</a>
              <a href="#ipuclari">Bakım Önerileri</a>
              <a href="#bolgeler">İzmir Hizmet Bölgeleri</a>
              <a href="#hizmet-sss">Sıkça Sorulan Sorular</a>
            </nav>
          </div>
        </aside>
      </div>
    </section>

    <section class="section section-border">
      <div class="container">
        <div class="section-bar" style="margin-bottom:24px">
          <h2>Diğer Hizmetlerimiz</h2>
          <a class="section-more" href="{prefix}#hizmetler">
            <span>Tüm Hizmetler</span>
            {ICONS["arrow_ne"]}
          </a>
        </div>
        <div class="services-cards-grid">
          {related_cards}
        </div>
      </div>
    </section>
    """

    return render_shell(
        prefix=prefix,
        title=service["seo_title"],
        description=detail["paragraphs"][0][:158].rsplit(" ", 1)[0] + ".",
        canonical=f"{SITE['domain']}/hizmetler/{service['slug']}/",
        json_ld=build_service_json_ld(service, detail),
        body_html=body,
        active_nav="services",
        preload_hero=False,
    )


def build_district_json_ld(district: dict, faqs: list[tuple[str, str]]) -> str:
    url = f"{SITE['domain']}/izmir/{district['slug']}/"
    data = [
        {
            "@context": "https://schema.org",
            "@type": "HVACBusiness",
            "name": f"{SITE['brand']} — {district['name']}",
            "url": url,
            "telephone": SITE["phone_e164"],
            "priceRange": "$$",
            "openingHours": SITE["hours_schema"],
            "image": f"{SITE['domain']}/assets/hero_service.jpg",
            "areaServed": [
                {"@type": "AdministrativeArea", "name": f"{district['name']}, İzmir"},
                *[{"@type": "Place", "name": f"{n}, {district['name']}, İzmir"} for n in district["neighborhoods"]],
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "İzmir Hizmet Bölgeleri", "item": SITE["domain"] + "/#bolgeler"},
                {"@type": "ListItem", "position": 3, "name": f"{district['name']} Teknik Servis", "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in faqs
            ],
        },
    ]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{payload}</script>'


def render_district_page(district: dict) -> str:
    prefix = "../../"
    name = district["name"]
    neigh_text = ", ".join(district["neighborhoods"])

    faqs = [
        (
            f"{name} bölgesine aynı gün teknik servis geliyor mu?",
            f"Evet. {name} merkez ve {district['neighborhoods'][0]}, {district['neighborhoods'][1]}, "
            f"{district['neighborhoods'][2]} başta olmak üzere tüm mahallelere gün içinde hızlı servis yönlendiriyoruz.",
        ),
        (
            f"{name} ilçesinde hangi cihazlara bakım ve tamir yapıyorsunuz?",
            f"{name} genelinde her marka klima, kombi, petek temizliği, klima gaz dolumu, buzdolabı, "
            "çamaşır makinesi, bulaşık makinesi, kurutma makinesi, fırın, ocak ve davlumbaz için özel teknik servis veriyoruz.",
        ),
        (
            f"{name} servis işlemlerinde garanti ve fiyatlandırma nasıl işliyor?",
            "Yerinde arıza tespiti sonrası net fiyat bilgisi paylaşılır; onayınız olmadan işlem yapılmaz. "
            "Yapılan tüm işçilik ve parça değişimleri Hira Teknik Servis garantisi altındadır.",
        ),
    ]

    neighborhood_chips = "\n".join(
        f'<span class="detail-district">{esc(n)}</span>'
        for n in district["neighborhoods"]
    )

    service_links_html = "\n".join(
        f"""
        <div class="detail-issue">
          <h4><a href="{prefix}hizmetler/{esc(s['slug'])}/">{esc(name)} {esc(s['title'])} &amp; Tamiri</a></h4>
          <p>{esc(s['short'])}</p>
        </div>"""
        for s in SERVICES
    )

    district_brands_html = "\n".join(
        f'<a class="detail-district" href="{prefix}markalar/{esc(b["slug"])}/">{esc(name)} {esc(b["name"])} Servisi</a>'
        for b in BRAND_DETAILS
    )

    faq_html = "\n".join(
        f"""
        <div class="faq-item{' is-open' if i == 0 else ''}">
          <button class="faq-trigger" type="button" data-faq-trigger aria-expanded="{'true' if i == 0 else 'false'}">
            <span>{esc(q)}</span>
            <span class="faq-plus" aria-hidden="true">+</span>
          </button>
          <div class="faq-panel">
            <p style="margin:0">{esc(a)}</p>
          </div>
        </div>"""
        for i, (q, a) in enumerate(faqs)
    )

    other_districts = "\n".join(
        f'<a class="detail-district" href="{prefix}izmir/{esc(d["slug"])}/">{esc(d["name"])} Teknik Servis</a>'
        for d in DISTRICT_DETAILS
        if d["slug"] != district["slug"]
    )

    title = f"{name} Teknik Servis | Klima, Kombi & Beyaz Eşya – Hira Teknik"
    desc = (
        f"İzmir {name} klima servisi, kombi bakımı, petek temizliği ve beyaz eşya tamiri. "
        f"{district['neighborhoods'][0]}, {district['neighborhoods'][1]} ve tüm mahallelerde aynı gün servis: 0549 212 19 14."
    )

    body = f"""
    <section class="page-hero">
      <img class="page-hero-bg" src="{prefix}assets/page_hero.jpg" alt="İzmir {esc(name)} Teknik Servis – klima, kombi ve beyaz eşya" width="1400" height="788" loading="eager" decoding="async">
      <div class="page-hero-scrim" aria-hidden="true"></div>
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{prefix}">Ana Sayfa</a>
          <span aria-hidden="true">/</span>
          <a href="{prefix}#bolgeler">İzmir Bölgeleri</a>
          <span aria-hidden="true">/</span>
          <span>{esc(name)} Teknik Servis</span>
        </nav>
        <h1>İzmir <span>{esc(name)} Teknik Servis</span></h1>
        <p class="page-hero-lead">
          {esc(name)} ve tüm mahallelerinde her marka klima, kombi, iklimlendirme, soğutma ve beyaz eşya için aynı gün yerinde servis.
        </p>
        <div class="hero-actions" style="margin-top:24px">
          <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
            {ICONS["phone"]}
            <span>Hemen Ara: {esc(SITE['phone_display'])}</span>
          </a>
          <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
            {ICONS["whatsapp"]}
            <span>WhatsApp</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container detail-grid">
        <article class="detail-main">
          <section id="bolge-ozet">
            <h2>{esc(name)} Klima, Kombi ve Beyaz Eşya Servisi</h2>
            <p>{esc(district['local_note'])}</p>
            <p>
              <strong>Bölgede öne çıkan hizmetlerimiz:</strong> {esc(district['focus'])}
              Hira Teknik Servis olarak {esc(name)} genelinde haftanın 7 günü (08:00 – 22:00)
              hızlı servis kaydı alıyor, onaylı fiyatlandırma ve garantili işçilikle cihazlarınızı
              ilk günkü verimine kavuşturuyoruz.
            </p>
          </section>

          <section class="detail-block" id="mahalleler">
            <h2>{esc(name)} Hizmet Verdiğimiz Mahalleler</h2>
            <p>
              Başta <strong>{esc(neigh_text)}</strong> olmak üzere {esc(name)} ilçesinin tüm
              mahalle ve sitelerine donanımlı teknik servis araçlarımızla ulaşıyoruz:
            </p>
            <div class="detail-districts">
              {neighborhood_chips}
            </div>
          </section>

          <section class="detail-block" id="bolge-hizmetler">
            <h2>{esc(name)} İlçesinde Sunduğumuz Tüm Hizmetler</h2>
            <p>
              {esc(name)} klima tamiri, {esc(name)} kombi tamiri ve bakımı, {esc(name)} beyaz eşya
              tamircisi ve petek temizliği hizmetlerimiz:
            </p>
            <div class="detail-issues-grid">
              {service_links_html}
            </div>
          </section>

          <section class="detail-block" id="bolge-markalar">
            <h2>{esc(name)} Hizmet Verdiğimiz Markalar</h2>
            <p>
              {esc(name)} genelinde aşağıdaki tüm markaların klima, kombi ve beyaz eşya cihazlarına
              bağımsız özel teknik servis desteği veriyoruz:
            </p>
            <div class="detail-districts">
              {district_brands_html}
            </div>
          </section>

          <section class="detail-block" id="bolge-sss">
            <h2>{esc(name)} Teknik Servis Sıkça Sorulan Sorular</h2>
            <div class="faq-list">
              {faq_html}
            </div>
          </section>

          <section class="detail-block" id="diger-bolgeler">
            <h2>Diğer İzmir Hizmet Bölgelerimiz</h2>
            <div class="detail-districts">
              {other_districts}
            </div>
          </section>
        </article>

        <aside class="detail-sidebar">
          <div class="detail-sticky">
            <div class="detail-box">
              <h3>{esc(name)} Hızlı Servis</h3>
              <p>{esc(name)} içinde aynı gün arıza tespiti ve bakım randevusu için hemen ulaşın.</p>
              <a class="btn btn-gold" style="width:100%;margin-bottom:10px" href="{esc(SITE['phone_href'])}">
                {ICONS["phone"]} {esc(SITE['phone_display'])}
              </a>
              <a class="btn btn-whatsapp" style="width:100%" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
                {ICONS["whatsapp"]} WhatsApp'tan Yaz
              </a>
              <div class="detail-hours">Her Gün &bull; 08:00 – 22:00</div>
              <ul class="detail-box-perks">
                <li>{ICONS["check"]}<span>{esc(name)} tüm mahallelerine ulaşım</span></li>
                <li>{ICONS["check"]}<span>Onaylı ve şeffaf fiyatlandırma</span></li>
                <li>{ICONS["check"]}<span>İşçilik ve parça servis garantisi</span></li>
                <li>{ICONS["check"]}<span>Her marka klima, kombi ve beyaz eşya</span></li>
              </ul>
            </div>

            <nav class="detail-toc" aria-label="Sayfa içi bağlantılar">
              <h4>Bu Sayfada</h4>
              <a href="#bolge-ozet">{esc(name)} Servis Özeti</a>
              <a href="#mahalleler">Hizmet Verilen Mahalleler</a>
              <a href="#bolge-hizmetler">Tüm Hizmetler (12)</a>
              <a href="#bolge-sss">Sıkça Sorulan Sorular</a>
              <a href="#diger-bolgeler">Diğer İzmir İlçeleri</a>
            </nav>
          </div>
        </aside>
      </div>
    </section>
    """

    return render_shell(
        prefix=prefix,
        title=title,
        description=desc,
        canonical=f"{SITE['domain']}/izmir/{district['slug']}/",
        json_ld=build_district_json_ld(district, faqs),
        body_html=body,
        active_nav="districts",
        preload_hero=False,
    )


def build_brand_json_ld(brand: dict, matched_services: list[dict], faqs: list[tuple[str, str]]) -> str:
    url = f"{SITE['domain']}/markalar/{brand['slug']}/"
    name = brand["name"]
    data = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": f"İzmir {name} Servis Hizmeti",
            "alternateName": [
                f"{name} Servisi İzmir",
                f"İzmir {name} Tamiri",
                *[f"İzmir {name} {s['title']}" for s in matched_services[:6]],
            ],
            "serviceType": f"{name} {brand['group']} Servisi ve Tamiri",
            "description": brand["intro"],
            "url": url,
            "areaServed": {"@type": "City", "name": SITE["city"]},
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": f"İzmir {name} Servis ve Tamir Hizmetleri",
                "itemListElement": [
                    {
                        "@type": "Offer",
                        "itemOffered": {
                            "@type": "Service",
                            "name": f"İzmir {name} {s['title']}",
                            "url": f"{SITE['domain']}/hizmetler/{s['slug']}/",
                        },
                    }
                    for s in matched_services
                ],
            },
            "provider": {
                "@type": "HVACBusiness",
                "name": SITE["brand"],
                "telephone": SITE["phone_e164"],
                "url": SITE["domain"] + "/",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "Markalar", "item": SITE["domain"] + "/#markalar"},
                {"@type": "ListItem", "position": 3, "name": f"{brand['name']} Servisi", "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in faqs
            ],
        },
    ]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{payload}</script>'


def render_brand_page(brand: dict) -> str:
    prefix = "../../"
    name = brand["name"]
    services_by_slug = {s["slug"]: s for s in SERVICES}
    matched_services = [services_by_slug[slug] for slug in brand["service_slugs"] if slug in services_by_slug]

    faqs = [
        (
            f"İzmir'de {name} cihazlar için aynı gün servis geliyor mu?",
            f"Evet. {name} marka {brand['group'].lower()} arızalarında 0549 212 19 14 numaramızdan "
            "veya WhatsApp hattımızdan kayıt açtığınızda İzmir genelinde aynı gün yerinde arıza tespiti sağlıyoruz.",
        ),
        (
            f"{name} cihazlarda arıza tespiti ve fiyatlandırma nasıl yapılır?",
            f"Teknisyenimiz adresinize gelerek {name} cihazınızda teknik ölçümle arızayı netleştirir. "
            "İşlem ve parça maliyeti önceden paylaşılır, onayınız olmadan hiçbir ek işlem yapılmaz.",
        ),
        (
            f"{name} onarımlarında işçilik ve parça garantisi var mı?",
            "Evet. Onayınız alınarak yapılan tüm onarım işlemleri ve değişimi gerçekleştirilen parçalar "
            "Hira Teknik Servis garantisi altındadır.",
        ),
    ]

    issues_html = "\n".join(
        f"""
        <div class="detail-issue">
          <h4>{esc(title)}</h4>
          <p>{esc(desc)}</p>
        </div>"""
        for title, desc in brand["issues"]
    )

    service_links_html = "\n".join(
        f"""
        <div class="detail-issue">
          <h4><a href="{prefix}hizmetler/{esc(s['slug'])}/">İzmir {esc(name)} {esc(s['title'])} &amp; Tamiri</a></h4>
          <p>{esc(s['short'])}</p>
        </div>"""
        for s in matched_services
    )

    districts_chips = "\n".join(
        f'<a class="detail-district" href="{prefix}izmir/{esc(d["slug"])}/">{esc(d["name"])} {esc(name)} Servisi</a>'
        for d in DISTRICT_DETAILS
    )

    faq_html = "\n".join(
        f"""
        <div class="faq-item{' is-open' if i == 0 else ''}">
          <button class="faq-trigger" type="button" data-faq-trigger aria-expanded="{'true' if i == 0 else 'false'}">
            <span>{esc(q)}</span>
            <span class="faq-plus" aria-hidden="true">+</span>
          </button>
          <div class="faq-panel">
            <p style="margin:0">{esc(a)}</p>
          </div>
        </div>"""
        for i, (q, a) in enumerate(faqs)
    )

    other_brands = "\n".join(
        f'<a class="detail-district" href="{prefix}markalar/{esc(b["slug"])}/">{esc(b["name"])} Servisi</a>'
        for b in BRAND_DETAILS
        if b["slug"] != brand["slug"]
    )

    title = f"İzmir {name} Servisi | Servis Hizmeti – Hira Teknik"
    desc = (
        f"İzmir {name} servis hizmeti: {brand['group'].lower()} bakım ve onarımında "
        f"aynı gün hızlı müdahale ve garantili işçilik için arayın: 0549 212 19 14."
    )

    body = f"""
    <section class="page-hero">
      <img class="page-hero-bg" src="{prefix}assets/page_hero.jpg" alt="İzmir {esc(name)} Servisi – klima, kombi ve beyaz eşya" width="1400" height="788" loading="eager" decoding="async">
      <div class="page-hero-scrim" aria-hidden="true"></div>
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{prefix}">Ana Sayfa</a>
          <span aria-hidden="true">/</span>
          <a href="{prefix}#markalar">Markalar</a>
          <span aria-hidden="true">/</span>
          <span>{esc(name)} Servisi</span>
        </nav>
        <h1>İzmir <span>{esc(name)} Servisi</span></h1>
        <p class="page-hero-lead">
          {esc(name)} {esc(brand['group'].lower())} cihazlarınız için İzmir genelinde servis hizmeti, bakım ve garantili onarım.
        </p>
        <div class="hero-actions" style="margin-top:24px">
          <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
            {ICONS["phone"]}
            <span>Hemen Ara: {esc(SITE['phone_display'])}</span>
          </a>
          <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
            {ICONS["whatsapp"]}
            <span>WhatsApp</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container detail-grid">
        <article class="detail-main">
          <section id="marka-ozet">
            <h2>İzmir {esc(name)} Servis Hizmeti</h2>
            <p>{esc(brand['intro'])}</p>
            <p>
              Hira Teknik Servis olarak {esc(name)} marka cihazlarınızda arıza tespitini yerinde teknik
              ölçümlerle yapıyor, onayınız olmadan hiçbir ek işlem uygulamıyoruz. Haftanın 7 günü
              (08:00 – 22:00) İzmir'in tüm ilçelerine aynı gün servis desteği sağlıyoruz.
            </p>
          </section>

          <section class="detail-block" id="marka-arizalar">
            <h2>{esc(name)} Cihazlarda Sık Çözüm Sağladığımız İşlemler</h2>
            <div class="detail-issues-grid">
              {issues_html}
            </div>
          </section>

          <section class="detail-block" id="marka-hizmetler">
            <h2>{esc(name)} İçin Sunduğumuz Hizmetler</h2>
            <div class="detail-issues-grid">
              {service_links_html}
            </div>
          </section>

          <section class="detail-block" id="marka-bolgeler">
            <h2>İzmir {esc(name)} Servisi Hizmet Bölgelerimiz</h2>
            <p>
              İzmir merkez ve çevre ilçelerinin tamamında {esc(name)} servis hizmeti veriyoruz:
            </p>
            <div class="detail-districts">
              {districts_chips}
            </div>
          </section>

          <section class="detail-block" id="marka-sss">
            <h2>{esc(name)} Servisi Sıkça Sorulan Sorular</h2>
            <div class="faq-list">
              {faq_html}
            </div>
          </section>

          <section class="detail-block" id="diger-markalar">
            <h2>Diğer Hizmet Verdiğimiz Markalar</h2>
            <div class="detail-districts">
              {other_brands}
            </div>
          </section>
        </article>

        <aside class="detail-sidebar">
          <div class="detail-sticky">
            <div class="detail-box">
              <h3>{esc(name)} Hızlı Servis</h3>
              <p>İzmir genelinde {esc(name)} cihazınız için aynı gün teknik servis kaydı oluşturun.</p>
              <a class="btn btn-gold" style="width:100%;margin-bottom:10px" href="{esc(SITE['phone_href'])}">
                {ICONS["phone"]} {esc(SITE['phone_display'])}
              </a>
              <a class="btn btn-whatsapp" style="width:100%" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
                {ICONS["whatsapp"]} WhatsApp'tan Yaz
              </a>
              <div class="detail-hours">Her Gün &bull; 08:00 – 22:00</div>
              <ul class="detail-box-perks">
                <li>{ICONS["check"]}<span>Aynı gün yerinde arıza tespiti</span></li>
                <li>{ICONS["check"]}<span>Onaylı ve şeffaf fiyatlandırma</span></li>
                <li>{ICONS["check"]}<span>İşçilik ve parça servis garantisi</span></li>
                <li>{ICONS["check"]}<span>İzmir 18 ilçede hızlı servis ağı</span></li>
              </ul>
            </div>

            <nav class="detail-toc" aria-label="Sayfa içi bağlantılar">
              <h4>Bu Sayfada</h4>
              <a href="#marka-ozet">{esc(name)} Servis Özeti</a>
              <a href="#marka-arizalar">Sık Görülen Arızalar</a>
              <a href="#marka-hizmetler">İlgili Hizmetler</a>
              <a href="#marka-bolgeler">İzmir Hizmet Bölgeleri</a>
              <a href="#marka-sss">Sıkça Sorulan Sorular</a>
            </nav>
          </div>
        </aside>
      </div>
    </section>
    """

    return render_shell(
        prefix=prefix,
        title=title,
        description=desc,
        canonical=f"{SITE['domain']}/markalar/{brand['slug']}/",
        json_ld=build_brand_json_ld(brand, matched_services, faqs),
        body_html=body,
        active_nav="brands",
        preload_hero=False,
    )


def build_contact_json_ld() -> str:
    url = f"{SITE['domain']}/iletisim/"
    data = [
        {
            "@context": "https://schema.org",
            "@type": "ContactPage",
            "name": f"İletişim – {SITE['brand']}",
            "url": url,
            "mainEntity": {
                "@type": "HVACBusiness",
                "name": SITE["brand"],
                "telephone": SITE["phone_e164"],
                "openingHours": SITE["hours_schema"],
                "areaServed": {"@type": "City", "name": SITE["city"]},
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "İletişim", "item": url},
            ],
        },
    ]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{payload}</script>'


def render_contact_page() -> str:
    prefix = "../"
    district_options = "\n".join(
        f'<option value="{esc(d["name"])}">{esc(d["name"])}</option>'
        for d in DISTRICT_DETAILS
    )
    service_options = "\n".join(
        f'<option value="{esc(s["title"])}">{esc(s["title"])}</option>'
        for s in SERVICES
    )

    body = f"""
    <section class="page-hero">
      <img class="page-hero-bg" src="{prefix}assets/page_hero.jpg" alt="Hira Teknik Servis iletişim – İzmir klima, kombi ve beyaz eşya" width="1400" height="788" loading="eager" decoding="async">
      <div class="page-hero-scrim" aria-hidden="true"></div>
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{prefix}">Ana Sayfa</a>
          <span aria-hidden="true">/</span>
          <span>İletişim</span>
        </nav>
        <h1>İletişim &amp; <span>Servis Kaydı</span></h1>
        <p class="page-hero-lead">
          İzmir ve tüm ilçelerinde klima, kombi ve beyaz eşya servisi için bizi doğrudan arayabilir
          veya aşağıdaki formdan anında WhatsApp servis kaydı oluşturabilirsiniz.
        </p>
      </div>
    </section>

    <section class="section">
      <div class="container contact-grid">
        <div class="contact-form-card">
          <h2>Hızlı Servis Talebi Oluştur</h2>
          <p class="contact-sub">
            Bilgilerinizi doldurun, tek dokunuşla WhatsApp servis hattımıza hazır mesaj olarak iletin.
          </p>
          <form class="contact-form" data-wa-form>
            <div class="form-row">
              <div class="form-field">
                <label for="f-name">Ad Soyad</label>
                <input id="f-name" name="name" type="text" placeholder="Örn. Ahmet Yılmaz" required>
              </div>
              <div class="form-field">
                <label for="f-phone">Telefon Numaranız</label>
                <input id="f-phone" name="phone" type="tel" placeholder="05XX XXX XX XX" required>
              </div>
            </div>

            <div class="form-row">
              <div class="form-field">
                <label for="f-district">İzmir İlçesi</label>
                <select id="f-district" name="district" required>
                  <option value="">İlçe seçiniz</option>
                  {district_options}
                </select>
              </div>
              <div class="form-field">
                <label for="f-service">Hizmet / Cihaz</label>
                <select id="f-service" name="service" required>
                  <option value="">Hizmet seçiniz</option>
                  {service_options}
                </select>
              </div>
            </div>

            <div class="form-field">
              <label for="f-note">Cihaz Markası &amp; Kısa Arıza Notu</label>
              <textarea id="f-note" name="note" rows="4" placeholder="Örn. Bosch çamaşır makinesi su boşaltmıyor..."></textarea>
            </div>

            <button class="btn btn-whatsapp" type="submit" style="width:100%">
              {ICONS["whatsapp"]}
              <span>WhatsApp ile Servis Talebi Gönder</span>
            </button>
          </form>
        </div>

        <aside class="contact-info-col">
          <div class="contact-card contact-card-dark">
            <span class="section-kicker" style="color:var(--gold-bright)">Doğrudan Ulaşın</span>
            <h3>Servis Hattımız</h3>
            <a class="contact-big-phone" href="{esc(SITE['phone_href'])}">{esc(SITE["phone_display"])}</a>
            <p>Haftanın 7 günü, 08:00 – 22:00 saatleri arasında telefon ve WhatsApp üzerinden ulaşabilirsiniz.</p>
            <div class="contact-card-btns">
              <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
                {ICONS["phone"]} Hemen Ara
              </a>
              <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
                {ICONS["whatsapp"]} WhatsApp
              </a>
            </div>
          </div>

          <div class="contact-card">
            <h3>Çalışma Saatleri</h3>
            <p><strong>Her Gün:</strong> 08:00 – 22:00</p>
            <p style="margin-top:6px">Cumartesi ve Pazar günleri de dahil olmak üzere aynı gün planlı servis desteği veriyoruz.</p>
          </div>

          <div class="contact-card">
            <h3>Hizmet Bölgesi</h3>
            <p><strong>İzmir ve Tüm İlçeleri</strong></p>
            <p style="margin-top:6px">
              Bornova, Karşıyaka, Buca, Konak, Bayraklı, Karabağlar, Çiğli, Gaziemir, Balçova,
              Narlıdere, Güzelbahçe, Menemen, Torbalı, Kemalpaşa, Urla, Menderes, Seferihisar ve Aliağa.
            </p>
          </div>
        </aside>
      </div>
    </section>
    """

    return render_shell(
        prefix=prefix,
        title=f"İletişim | İzmir Klima, Kombi & Beyaz Eşya – {SITE['brand']}",
        description=(
            "Hira Teknik Servis iletişim bilgileri ve hızlı servis kaydı. İzmir genelinde "
            "klima, kombi ve beyaz eşya teknik servisi için arayın: 0549 212 19 14."
        ),
        canonical=f"{SITE['domain']}/iletisim/",
        json_ld=build_contact_json_ld(),
        body_html=body,
        active_nav="contact",
        preload_hero=False,
    )


def build_simple_breadcrumb_ld(name: str, url: str, page_type: str = "WebPage") -> str:
    data = [
        {
            "@context": "https://schema.org",
            "@type": page_type,
            "name": name,
            "url": url,
            "publisher": {"@type": "HVACBusiness", "name": SITE["brand"], "url": SITE["domain"] + "/"},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": url},
            ],
        },
    ]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{payload}</script>'


def render_about_page() -> str:
    prefix = "../"
    url = f"{SITE['domain']}/hakkimizda/"
    values_html = "\n".join(
        f"""
        <div class="value-row">
          <span class="value-num">{esc(v['num'])}</span>
          <div>
            <h3>{esc(v['title'])}</h3>
            <p>{esc(v['desc'])}</p>
          </div>
        </div>"""
        for v in VALUES
    )
    body = f"""
    <section class="page-hero">
      <img class="page-hero-bg" src="{prefix}assets/page_hero.jpg" alt="Hira Teknik Servis hakkında – İzmir klima, kombi ve beyaz eşya" width="1400" height="788" loading="eager" decoding="async">
      <div class="page-hero-scrim" aria-hidden="true"></div>
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{prefix}">Ana Sayfa</a>
          <span aria-hidden="true">/</span>
          <span>Hakkımızda</span>
        </nav>
        <h1>Hira Teknik Servis <span>Hakkında</span></h1>
        <p class="page-hero-lead">
          İzmir genelinde klima, kombi, iklimlendirme, soğutma ve beyaz eşya alanında dürüst,
          hızlı ve garantili özel teknik servis anlayışıyla çalışıyoruz.
        </p>
      </div>
    </section>

    <section class="section">
      <div class="container about-grid">
        <div class="about-copy">
          <span class="section-kicker">Biz Kimiz?</span>
          <h2>İzmir'de Kalıcı Çözüm Odaklı Teknik Servis</h2>
          <p>
            Hira Teknik Servis olarak İzmir'in merkez ve çevre ilçelerinde her marka klima, kombi,
            buzdolabı, çamaşır makinesi, bulaşık makinesi, kurutma makinesi, fırın, ocak, davlumbaz,
            klima gaz dolumu ve makineli petek temizliği hizmetleri sunuyoruz.
          </p>
          <p>
            Temel ilkemiz, arızayı yerinde teknik ölçümlerle doğru teşhis etmek, işleme başlamadan
            önce şeffaf fiyat bilgisi paylaşmak ve onayınızla birlikte garantili onarım yapmaktır.
          </p>
          <div class="about-cta">
            <a class="btn btn-gold" href="{esc(SITE['phone_href'])}">
              {ICONS["phone"]} {esc(SITE["phone_display"])}
            </a>
            <a class="btn btn-whatsapp" href="{esc(SITE['whatsapp_href'])}" target="_blank" rel="noopener noreferrer">
              {ICONS["whatsapp"]} WhatsApp
            </a>
          </div>
        </div>
        <div class="values-list">
          {values_html}
        </div>
      </div>
    </section>
    """
    return render_shell(
        prefix=prefix,
        title=f"Hakkımızda | İzmir Özel Teknik Servis – {SITE['brand']}",
        description=(
            "Hira Teknik Servis hakkında: İzmir ve ilçelerinde klima, kombi ve beyaz eşya için "
            "güvenilir, hızlı ve garantili bağımsız özel teknik servis."
        ),
        canonical=url,
        json_ld=build_simple_breadcrumb_ld("Hakkımızda", url, "AboutPage"),
        body_html=body,
        active_nav="about",
    )


def render_legal_page(slug: str, heading: str, lead: str, sections: list[tuple[str, str]]) -> str:
    prefix = "../"
    url = f"{SITE['domain']}/{slug}/"
    sec_html = "\n".join(
        f'<div class="legal-sec"><h2>{esc(h)}</h2><p>{esc(p)}</p></div>'
        for h, p in sections
    )
    body = f"""
    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{prefix}">Ana Sayfa</a>
          <span aria-hidden="true">/</span>
          <span>{esc(heading)}</span>
        </nav>
        <h1>{esc(heading)}</h1>
        <p class="page-hero-lead">{esc(lead)}</p>
      </div>
    </section>

    <section class="section">
      <div class="container legal-wrap">
        {sec_html}
        <p class="legal-updated">Son güncelleme: {date.today().strftime('%d.%m.%Y')} &bull; İletişim: <a href="{esc(SITE['phone_href'])}">{esc(SITE['phone_display'])}</a></p>
      </div>
    </section>
    """
    return render_shell(
        prefix=prefix,
        title=f"{heading} – {SITE['brand']}",
        description=lead,
        canonical=url,
        json_ld=build_simple_breadcrumb_ld(heading, url),
        body_html=body,
        active_nav="home",
    )


def render_404_page() -> str:
    body = f"""
    <section class="section" style="padding:96px 0;text-align:center">
      <div class="container" style="max-width:620px">
        <span class="section-kicker">Hata 404</span>
        <h1 style="margin:8px 0 14px;font-size:clamp(32px,5vw,48px);color:var(--navy)">Aradığınız Sayfa Bulunamadı</h1>
        <p style="margin:0 0 28px;color:var(--muted);font-size:16.5px">
          Ulaşmaya çalıştığınız sayfa taşınmış veya kaldırılmış olabilir. Ana sayfaya dönebilir ya da
          servis hattımızdan bize doğrudan ulaşabilirsiniz.
        </p>
        <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:12px">
          <a class="btn btn-gold" href="/">Ana Sayfaya Dön</a>
          <a class="btn btn-whatsapp" href="{esc(SITE['phone_href'])}">
            {ICONS["phone"]} {esc(SITE["phone_display"])}
          </a>
        </div>
      </div>
    </section>
    """
    return render_shell(
        prefix="/",
        title=f"Sayfa Bulunamadı (404) – {SITE['brand']}",
        description="Aradığınız sayfa bulunamadı.",
        canonical=f"{SITE['domain']}/404.html",
        json_ld="",
        body_html=body,
        active_nav="home",
        robots="noindex, nofollow",
    )


def build() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    (DIST_DIR / "assets").mkdir(parents=True, exist_ok=True)

    for item in ASSETS_DIR.iterdir():
        if item.is_file():
            shutil.copy2(item, DIST_DIR / "assets" / item.name)

    # Homepage
    index_html = render_homepage()
    (DIST_DIR / "index.html").write_text(index_html, encoding="utf-8")

    # 12 Service detail pages
    urls = [(f"{SITE['domain']}/", "weekly", "1.0")]
    for s in SERVICES:
        out_dir = DIST_DIR / "hizmetler" / s["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_service_page(s), encoding="utf-8")
        urls.append((f"{SITE['domain']}/hizmetler/{s['slug']}/", "monthly", "0.9"))

    # 18 Izmir district SEO pages
    for d in DISTRICT_DETAILS:
        out_dir = DIST_DIR / "izmir" / d["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_district_page(d), encoding="utf-8")
        urls.append((f"{SITE['domain']}/izmir/{d['slug']}/", "monthly", "0.85"))

    # 15 Brand SEO pages
    for b in BRAND_DETAILS:
        out_dir = DIST_DIR / "markalar" / b["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_brand_page(b), encoding="utf-8")
        urls.append((f"{SITE['domain']}/markalar/{b['slug']}/", "monthly", "0.85"))

    # Contact page
    contact_dir = DIST_DIR / "iletisim"
    contact_dir.mkdir(parents=True, exist_ok=True)
    (contact_dir / "index.html").write_text(render_contact_page(), encoding="utf-8")
    urls.append((f"{SITE['domain']}/iletisim/", "monthly", "0.9"))

    # About page
    about_dir = DIST_DIR / "hakkimizda"
    about_dir.mkdir(parents=True, exist_ok=True)
    (about_dir / "index.html").write_text(render_about_page(), encoding="utf-8")
    urls.append((f"{SITE['domain']}/hakkimizda/", "monthly", "0.8"))

    # Legal & compliance pages
    legal_pages = [
        (
            "gizlilik-politikasi",
            "Gizlilik Politikası",
            "Hira Teknik Servis web sitesini kullanırken paylaşılan kişisel bilgilerin korunmasına ilişkin ilkeler.",
            [
                ("1. Toplanan Bilgiler", "İletişim formu, telefon araması veya WhatsApp hattı üzerinden yalnızca servis kaydı oluşturabilmemiz için gerekli ad-soyad, telefon numarası, ilçe ve cihaz/arıza bilgisi alınır."),
                ("2. Kullanım Amacı", "Paylaştığınız bilgiler yalnızca teknik servis randevusu planlamak, arıza hakkında geri dönüş yapmak ve servis sonrası garanti desteği sunmak amacıyla kullanılır."),
                ("3. Üçüncü Taraflarla Paylaşım", "Kişisel bilgileriniz hiçbir şekilde reklam, pazarlama veya ticari amaçla üçüncü kişilere satılmaz veya devredilmez; yalnızca yasal zorunluluk hallerinde yetkili mercilerle paylaşılabilir."),
                ("4. İletişim", "Gizlilik politikamızla ilgili sorularınız için 0549 212 19 14 numaramızdan bize ulaşabilirsiniz."),
            ],
        ),
        (
            "kvkk",
            "KVKK Aydınlatma Metni",
            "6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında Hira Teknik Servis veri işleme ve haklar bilgilendirmesi.",
            [
                ("1. Veri Sorumlusu", "6698 sayılı KVKK uyarınca kişisel verileriniz, İzmir genelinde teknik servis hizmeti sunan Hira Teknik Servis tarafından aşağıda açıklanan kapsamda işlenmektedir."),
                ("2. İşlenen Veriler ve Amaç", "Ad-soyad, iletişim telefonu, servis adresi/ilçesi ve cihaz arıza bilgisi; servis talebinin alınması, yerinde teknik müdahalenin gerçekleştirilmesi ve garanti takibinin yapılması amacıyla işlenir."),
                ("3. Hukuki Sebep", "Kişisel verileriniz, KVKK'nın 5. maddesinde belirtilen bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması ve veri sorumlusunun meşru menfaati hukuki sebeplerine dayanılarak işlenir."),
                ("4. İlgili Kişinin Hakları", "KVKK'nın 11. maddesi uyarınca verilerinizin işlenip işlenmediğini öğrenme, düzeltilmesini veya silinmesini talep etme haklarına sahipsiniz. Taleplerinizi 0549 212 19 14 üzerinden iletebilirsiniz."),
            ],
        ),
        (
            "cerez-politikasi",
            "Çerez Politikası",
            "Hira Teknik Servis web sitesinde kullanılan çerezlerin (cookies) amaçları, gizlilik ilkeleri ve tarayıcı ayarları hakkında bilgilendirme.",
            [
                ("1. Çerez Nedir?", "Çerezler, ziyaret ettiğiniz web siteleri tarafından tarayıcınıza kaydedilen küçük metin dosyalarıdır."),
                ("2. Sitemizde Çerez Kullanımı", "Hira Teknik Servis web sitesi, yüksek hız ve gizlilik odaklı statik yapıda çalışır. Zorunlu teknik işlevler dışında, ileride ziyaretçi istatistiklerini ölçmek amacıyla anonim analiz çerezleri kullanılabilir."),
                ("3. Çerezleri Yönetme", "Tarayıcınızın ayarlar menüsünden çerezleri dilediğiniz zaman engelleyebilir veya mevcut çerezleri silebilirsiniz."),
            ],
        ),
        (
            "kullanim-kosullari",
            "Kullanım Koşulları",
            "Hira Teknik Servis web sitesi kullanım şartları, garanti esasları ve bağımsız özel teknik servis statüsüne ilişkin açık bilgilendirme.",
            [
                ("1. Bağımsız Özel Teknik Servis Statüsü", "Hira Teknik Servis, web sitesinde adı geçen hiçbir markanın yetkili servisi değildir. Garanti süresi sona ermiş veya özel bakım-onarım gerektiren klima, kombi ve beyaz eşya cihazlarına bağımsız özel teknik servis olarak hizmet sunar."),
                ("2. Marka İsimleri ve Logolar", "Sitede yer alan tüm marka adları ilgili hak sahiplerine aittir; yalnızca tüketicinin hangi marka cihazlara teknik servis desteği verildiğini doğru şekilde anlaması amacıyla bilgilendirme niteliğinde kullanılmaktadır."),
                ("3. Fiyatlandırma ve Garanti", "Yerinde yapılan arıza tespiti sonrasında işlem bedeli müşterinin onayına sunulur. Onay alınmadan onarım yapılmaz; tamamlanan işlemler servis garantisi kapsamındadır."),
            ],
        ),
    ]

    for slug, heading, lead, sections in legal_pages:
        out_dir = DIST_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_legal_page(slug, heading, lead, sections), encoding="utf-8")
        urls.append((f"{SITE['domain']}/{slug}/", "yearly", "0.4"))

    # 404 page (not added to sitemap)
    (DIST_DIR / "404.html").write_text(render_404_page(), encoding="utf-8")

    # robots.txt
    robots_txt = (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {SITE['domain']}/sitemap.xml\n"
    )
    (DIST_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")

    # sitemap.xml
    today = date.today().isoformat()
    url_entries = "\n".join(
        "  <url>\n"
        f"    <loc>{u}</loc>\n"
        f"    <lastmod>{today}</lastmod>\n"
        f"    <changefreq>{freq}</changefreq>\n"
        f"    <priority>{prio}</priority>\n"
        "  </url>"
        for u, freq, prio in urls
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{url_entries}\n"
        "</urlset>\n"
    )
    (DIST_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    print(
        f"Built homepage + {len(SERVICES)} service pages + {len(DISTRICT_DETAILS)} district pages + "
        f"{len(BRAND_DETAILS)} brand pages ({len(urls)} URLs in sitemap.xml)"
    )


if __name__ == "__main__":
    build()
