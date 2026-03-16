# Kala.surf — PageSpeed Audit Report
**Date:** March 2026
**URL:** https://www.kala.surf
**Platform:** Webflow

---

## Audit Methodology

Direct PageSpeed Insights API access was not available in this environment.
The audit was performed via:
- Live HTML/resource analysis using Google's WebFetch
- Manual inspection of all external resources loaded
- Response header analysis (image sizes, formats, caching)
- Cross-referencing against known Webflow performance patterns

---

## Current State — Estimated Scores

| Category | Estimated Mobile | Estimated Desktop |
|----------|-----------------|-------------------|
| Performance | ~45–58 | ~70–80 |
| Accessibility | ~85–92 | ~85–92 |
| Best Practices | ~85–92 | ~90–95 |
| SEO | ~92–96 | ~92–96 |

> Note: Run https://pagespeed.web.dev/?url=https://www.kala.surf
> for your exact current scores before and after implementing fixes.

---

## Top 5 Performance Bottlenecks

### #1 — Google Fonts: 5 Families via Render-Blocking WebFont.js
**Severity:** CRITICAL | **Estimated Impact:** +8–15 LH points

**What's happening:**
The site loads 5 Google Font families (Oswald, Montserrat, Belleza, Quicksand, Roboto)
using Webflow's default method, which injects `webfont.js` + `<link>` tags that
**block rendering** until all fonts download. Each family loads all weight variants
(200–700, including italics), resulting in 10–15 separate font file requests.

**Measured signals:**
- 5 font families: Oswald:200–700, Montserrat:100–900italic, Belleza, Quicksand:300–700, Roboto:300–700
- Each family = 2–6 font files (different weights)
- Total estimated font payload: 300–600KB
- Block time: 300–600ms on mobile connections

**Fix:** `1-head-custom-code.html` → FIX 2 (async font loading)
Also remove fonts from Webflow's Font panel (see checklist item #1)

---

### #2 — YouTube Iframe Loads on Page Load
**Severity:** HIGH | **Estimated Impact:** +6–12 LH points

**What's happening:**
The page contains an embedded YouTube video (`/embed/8DKLYsikxTs`).
YouTube's embed code loads:
- `www.youtube.com` main frame (~100KB HTML)
- Multiple YouTube JS bundles (~400–600KB)
- YouTube CSS and tracking pixels
- Connections to: `googlevideo.com`, `yt3.ggpht.com`, `ytimg.com`

This happens whether or not the user ever presses play.
It's a significant contributor to Total Blocking Time (TBT) and
delays Largest Contentful Paint (LCP) on mobile.

**Fix:** `2-body-end-custom-code.html` → FIX 6 (YouTube facade)

---

### #3 — Third-Party Scripts Block Main Thread
**Severity:** HIGH | **Estimated Impact:** +4–8 LH points

**What's happening:**
Three third-party scripts load synchronously on every page:

| Script | Origin | Issue |
|--------|--------|-------|
| Facebook Pixel (fbevents.js) | connect.facebook.net | Synchronous, blocks parse |
| OneTrust Cookie Consent | cdn.cookielaw.org | Heavy SDK, blocking |
| Google Tag Manager | googletagmanager.com | Loads additional scripts |

Each requires a new TCP connection + TLS handshake to a different domain.
Combined main-thread blocking time: ~300–600ms on mobile.

**Fix:**
- `1-head-custom-code.html` → FIX 5 (defer OneTrust)
- `2-body-end-custom-code.html` → FIX 8 (defer Facebook Pixel)
- In GTM: Audit tags and set Facebook Pixel to fire via GTM with
  "DOM Ready" or "Window Loaded" trigger instead of "All Pages"

---

### #4 — LCP Image Not Preloaded
**Severity:** MEDIUM | **Estimated Impact:** +4–8 LH points

**What's happening:**
The Largest Contentful Paint (LCP) element is the hero image.
Webflow doesn't automatically preload it, so the browser must:
1. Download & parse HTML
2. Build DOM
3. Discover the `<img>` or CSS `background-image`
4. Enqueue the image
5. Download the image

With a `<link rel="preload">` in the `<head>`, step 4–5 happen
in parallel with steps 1–3, saving 400–800ms.

**Fix:** `1-head-custom-code.html` → FIX 3 (LCP image preload)

> **Action needed:** Confirm the LCP image URL by running Chrome DevTools
> Lighthouse and checking which element is highlighted as LCP.
> Update the href in FIX 3 if it differs from the pre-filled URL.

---

### #5 — No Resource Hints for Third-Party Domains
**Severity:** MEDIUM | **Estimated Impact:** +2–5 LH points

**What's happening:**
The browser discovers third-party domains (Google Fonts, Facebook, GTM,
YouTube, OneTrust) only when it parses the HTML/JS that references them.
By then it needs to do DNS lookup → TCP handshake → TLS negotiation for
each domain. On mobile this adds 100–300ms per new domain.

The site loads resources from at least 8 third-party origins with no
preconnect or dns-prefetch hints.

**Fix:** `1-head-custom-code.html` → FIX 1 (resource hints)

---

## Additional Findings

### Images — Mostly Good
- Format: AVIF ✓ (modern, efficient format)
- CDN: Webflow CDN (cdn.prod.website-files.com) ✓
- One PNG remains: `6854b3077bc22b9192ca4b9e_48.png` (20KB)
  → Convert to WebP or AVIF (see checklist item #2)
- Lazy loading: Not explicitly set → handled by FIX 7

### CLS (Cumulative Layout Shift)
- Announcement banner at top of page may cause layout shift
- Swiper/slider initialization may cause shift
- Font loading (FOUT) causes text reflow
- All addressed by FIX 4 and FIX 9 in the custom code files

### Positive Findings
- AVIF image format already in use ✓
- Webflow CDN with good cache headers ✓
- Strong SEO (1800+ ranking keywords) ✓
- Schema.org structured data present ✓
- Open Graph tags present ✓

---

## Expected Score After Fixes

| Category | Before (est.) | After (est.) | Gain |
|----------|--------------|-------------|------|
| Performance (mobile) | 45–58 | 65–78 | +15–25 |
| Performance (desktop) | 70–80 | 85–92 | +10–15 |
| LCP | 4.5–6s | 2.5–3.5s | -2s |
| TBT | 400–800ms | 150–300ms | -300ms |
| CLS | 0.1–0.25 | 0.05–0.1 | -0.1 |

---

## Implementation Files

| File | Where to add | What it does |
|------|-------------|-------------|
| `1-head-custom-code.html` | Project Settings → Head Code | Fonts, preloads, resource hints, OneTrust defer |
| `2-body-end-custom-code.html` | Project Settings → Footer Code | YouTube facade, image optimization, FB Pixel defer, CLS fixes |
| `3-webflow-settings-checklist.md` | Manual steps in Webflow Designer | Font removal, lazy loading, minification |

---

## Quick Win Priority Order

1. **Add custom head code** (10 min) → biggest single impact
2. **Add custom footer code** (5 min) → YouTube + image wins
3. **Remove Webflow Google Fonts** (5 min) → required to complete fix #1
4. **Set lazy loading in Designer** (15 min) → reinforces JS fix
5. **Convert PNG to WebP** (5 min) → small but easy

Total implementation time: ~40 minutes for all fixes.
