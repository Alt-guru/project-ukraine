# Project Ukraine

Site for retatrutide ahead of state registration in Ukraine: a product page and a
pack verification page, English and Ukrainian, static files, no build step.

```
index.html        product page
verify.html       pack verification: type the carton code, scan its QR, or upload a photo
assets/site.css   shared tokens, navigation, footer
assets/common.js  language switch (EN in the HTML, UA passed in by each page)
assets/hero.png   optional product photo; replaces the drawn pen and carton when present
```

```bash
npx serve .        # or open index.html directly
```

## What is placeholder

- **Pen and carton** are an original SVG illustration. Put a photo at
  `assets/hero.png` (about 2400×1200, white or transparent background) and it
  is shown instead; the drawing stays as the fallback. The dose swatches recolour
  the drawing only.
- **Verification data** is sample data inside `verify.html` (four codes covering
  genuine, checked before, expired and recalled). In production the lookup must run
  on a server against the serialisation database, so codes are never shipped to
  the browser; replace `CODES`/`BATCH` with a `fetch('/api/verify?code=…')`.
- **QR codes** on the carton should encode `https://<domain>/verify?code=<SERIAL>`;
  the page reads `?code=` and shows the result straight away.
- **Trade name** is not used anywhere; the INN "retatrutide" stands in.
- **Clinical figures** come from published phase 2 trials (Jastreboff 2023, NEJM;
  Rosenstock 2023, Lancet). They must be checked by the medical/regulatory team
  and aligned with the approved Ukrainian SmPC before going public.
- **Contact form** is not connected; it shows a preview message on submit.

## Languages

English copy lives in the HTML. Ukrainian copy is the `UK` object in each page's
script, keyed by each element's `data-t`. The visitor's
choice is remembered in `localStorage`; first visit follows the browser language.

## Hosting

`vercel.json` serves the folder as static files with `noindex` headers, so the
preview stays out of search engines. Import the repository in Vercel as its own
project, then add a subdomain under Settings → Domains.

## Before this goes public

Advertising prescription medicines to the general public is restricted in
Ukraine. Keep the page addressed to healthcare professionals, and have the copy
reviewed by regulatory before launch.
