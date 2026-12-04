# Project Ukraine

Landing page for retatrutide ahead of state registration in Ukraine. One static
page, English and Ukrainian, no build step and no dependencies.

```bash
npx serve .        # or open index.html directly
```

## What is placeholder

- **Pen and carton** are an original SVG illustration (`.plate` in `index.html`).
  Replace the `<svg>` with product photography once the final pack is approved.
- **Trade name** is not used anywhere; the INN "retatrutide" stands in.
- **Clinical figures** come from published phase 2 trials (Jastreboff 2023, NEJM;
  Rosenstock 2023, Lancet). They must be checked by the medical/regulatory team
  and aligned with the approved Ukrainian SmPC before going public.
- **Contact form** is not connected; it shows a preview message on submit.

## Languages

English copy lives in the HTML. Ukrainian copy is the `UK` object in the script
at the bottom of `index.html`, keyed by each element's `data-t`. The visitor's
choice is remembered in `localStorage`; first visit follows the browser language.

## Hosting

`vercel.json` serves the folder as static files with `noindex` headers, so the
preview stays out of search engines. Import the repository in Vercel as its own
project, then add a subdomain under Settings → Domains.

## Before this goes public

Advertising prescription medicines to the general public is restricted in
Ukraine. Keep the page addressed to healthcare professionals, and have the copy
reviewed by regulatory before launch.
