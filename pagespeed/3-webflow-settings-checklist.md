# Kala.surf — Webflow Settings Performance Checklist

Changes you make directly inside Webflow (no custom code needed).

---

## 1. Remove Google Fonts from Webflow's Font Panel

**Where:** Designer → Project Settings → Fonts

**Why:** Webflow adds Google Fonts as render-blocking `<link>` tags in the `<head>`.
Our custom code in `1-head-custom-code.html` replaces these with async loading.
If you leave them in Webflow's panel AND add the custom code, fonts load twice.

**Steps:**
1. Open Project Settings → Fonts
2. For each Google Font (Oswald, Montserrat, Belleza, Quicksand, Roboto):
   - Click the font → Remove
3. Verify your pages still look correct after publishing
   (they will — our custom code loads the same fonts)

---

## 2. Enable Webflow Image Compression

**Where:** Designer → Assets panel → each image

**Why:** Webflow offers automatic image optimization. Confirm it's enabled.

**Steps:**
1. In the Designer, open the Assets panel
2. Check that images show `.avif` or `.webp` in their URLs
   (kala.surf already uses `.avif` ✓ — this is already done well)
3. For the one PNG remaining (`6854b3077bc22b9192ca4b9e_48.png`):
   - Re-export it as WebP or AVIF and re-upload
   - Or convert via squoosh.app and replace in Assets

---

## 3. Minify CSS & JS

**Where:** Designer → Project Settings → General → Hosting

**Why:** Reduces file transfer size.

**Steps:**
1. Project Settings → General
2. Scroll to "Hosting" section
3. Enable: "Minify HTML" ✓
4. Enable: "Minify CSS" ✓
5. Enable: "Minify JS" ✓

---

## 4. Set Lazy Loading on Below-Fold Images

**Where:** Designer → select each image element → Settings panel

**Why:** Images below the fold don't need to load immediately.
Our JS fix applies this automatically, but setting it natively in
Webflow is more reliable.

**Steps:**
1. Select an image in the Designer
2. In the Settings panel (right sidebar), find "Loading"
3. Set to "Lazy" for all images except:
   - The hero/banner image (set to "Eager")
   - Any image visible in the first screenful without scrolling

---

## 5. Remove Unused Webflow Interactions

**Where:** Designer → Interactions panel

**Why:** Webflow's IX2 (Interactions 2.0) loads its full runtime
even if you only use basic animations. Audit and remove any
interactions that aren't being used.

**Steps:**
1. Open Interactions panel
2. Review all interactions — delete any not actively used
3. If no interactions are used at all, consider disabling IX2 globally
   (consult Webflow support for this option)

---

## 6. YouTube Embed: Use Webflow's Native Embed, Not the Rich Text Paste

**Why:** When you paste a YouTube link into a Rich Text block, Webflow
loads the full YouTube iframe automatically. Our facade script in
`2-body-end-custom-code.html` intercepts this, but it's cleaner to:

**Steps:**
1. Use a plain HTML Embed element instead of a Video element or RT paste
2. In the Embed, paste the `<iframe>` tag directly
3. Our facade JS will automatically replace it with the lightweight version

---

## 7. Enable Webflow's Automatic Image Sizing

**Where:** Designer → each image element → Settings

**Why:** Images should have explicit `width` and `height` set to prevent CLS.

**Steps:**
1. For every image element, open Settings panel
2. Ensure "Width" and "Height" are set (not "auto" for both)
3. Use CSS aspect-ratio if you need responsive images:
   - Set width: 100%, height: auto in Style panel
   - Webflow will preserve the intrinsic dimensions

---

## Priority Order

| # | Action | Effort | Impact |
|---|--------|--------|--------|
| 1 | Remove Google Fonts from Webflow panel | 5 min | High |
| 2 | Add custom code from files 1 & 2 | 10 min | High |
| 3 | Set lazy loading on images in Designer | 15 min | Medium |
| 4 | Convert remaining PNG to WebP | 5 min | Low |
| 5 | Enable minification in Project Settings | 2 min | Low |
| 6 | Audit & remove unused Interactions | 20 min | Medium |
