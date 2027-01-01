# Project Ukraine

Site for Yezret (retatrutide) ahead of state registration in Ukraine: a product page,
a public pack verification page and a staff portal for batch data. English and
Ukrainian, static files, no build step; the batch database is Supabase.

```
index.html        product page
verify.html       public pack check: type the carton code, scan its QR, or upload a photo
lab.html          staff portal (/lab): batches, QC results, certificates, serial codes, release, recall
assets/config.js  Supabase URL and publishable key (public by design)
assets/site.css   shared tokens, navigation, footer
assets/common.js  language switch (EN in the HTML, UA passed in by each page)
supabase/         database schema as migrations
```

```bash
npx serve .        # or any static server
```

## Pack verification

Every carton carries a unique 12-character serial code and a QR that opens
`https://<domain>/verify?code=<CODE>`. The page calls one database function,
`verify_pack`, which is the only thing anonymous visitors can reach. It returns:

| Result | When |
|---|---|
| Genuine pack | code exists, batch released and in date |
| Genuine code, checked before | the code was already checked 2+ times (possible copy) |
| Batch expired | past the last day of the expiry month |
| Batch recalled | a QP recalled the batch; the reason is shown in EN/UA |
| Batch not released | the batch is still draft or in QP review |
| Barcode not in use | the label is printed but not assigned to a batch: possibly lost or stolen |
| Code not found | unknown or voided code |

A reload within 5 minutes counts as the same check. Expiry follows Kyiv time. Each check stores only the code, the outcome and the time (no IP, no personal data).
For released batches the result shows the QC table and a link to the certificate PDF.

The four codes under "Demonstration codes" belong to demo batches (`is_demo`); their
check counters never change, so the preview always shows the same four outcomes.

## Staff portal (`/lab`)

Sign in with e-mail and password. Roles:

- **Laboratory** – creates batches, enters QC results (form or CSV), uploads the
  certificate of analysis, generates or imports serial codes, downloads the CSV for
  the carton printer, prints QR label sheets, sends the batch to QP review.
- **Qualified person** – everything above, plus release, recall and voiding single codes.
- **Administrator** – everything above, plus staff accounts (create, reset password,
  change role, deactivate). New accounts must choose their own password at first sign-in.

Rules are enforced in the database, not only in the page:

- row-level security on every table; nothing is readable without a staff role;
- a batch can be released only by a QP and only when every QC test has a result and passed;
- a released batch and its QC results can no longer be edited, only recalled;
- every change is written to `audit_log` (who, when, what), shown as History per batch;
- certificates are in the public storage bucket `coa` (PDF, max 10 MB), written only by staff.

**Printer CSV** columns: `no, code, code_printed, batch, expiry, qr_url`. Codes come
from an unambiguous alphabet (no 0/O, 1/I), 32^12 combinations, so they cannot be guessed.
If the packaging line has its own serialisation system, import its codes instead.

## Barcodes: print first, assign after QC

1. **Barcodes → New roll** makes up to 20,000 unique codes that belong to no batch. Print them
   (50 × 22 mm labels: QR for phones, Code 128 for scanners, blank LOT/EXP) or download the CSV.
2. Enter the batch and its QC results. When every test has a result and passed, the batch page
   lets the laboratory **assign** a range, by numbers or by scanning the first and last label.
   The database refuses it otherwise, and refuses labels already used by another batch.
3. The QP releases the batch. Only then do its labels show as genuine.

Damaged labels are voided by range. A QP can take labels off a batch until release. Checks of
unassigned labels appear under Alerts. Files with real codes belong in `private/`
(ignored by git): **never commit them**; anyone who has a code can print a "genuine" label.

Code 128 is fixed to set B: automatic mode mis-encodes codes that start with `99`.

## Database

Supabase project `yezret-verify` (EU, Frankfurt). The schema is in
`supabase/migrations/`; apply them in order to a new project, then put its URL and
publishable key in `assets/config.js`.

Recommended settings in the Supabase dashboard:

- Authentication → Sign In / Providers: turn off "Allow new users to sign up"
  (accounts are created by an administrator in the portal).
- Authentication → URL configuration: set the Site URL to the live domain.

## Packaging files (`brand/`)

Drawn from the manufacturer's pen drawing (Maggic-series 3 mL auto pen, 2026-01-05). The look of the pen
(light blue cap, body and ribbed knob, grey button and ring, white dose scale, pointer groove) follows
photos of the real pen (2026-12-30).

`tools/pen3d/` holds a to-scale 3D model of the pen (Blender's `bpy` module, `pip install bpy`). `shots.py` renders
the studio pictures and the frames of the scroll animation, `export.py` turns them into `assets/img/` and `brand/`.
If the pen or its label changes, change it there and render again (see `tools/pen3d/README.md`).

| File | What |
|---|---|
| `pen-drawing.svg/.png` | the pen redrawn 1:1 with all dimensions and the label zone |
| `pen-label-en/uk.svg/.png` | pen label, 44 × 52 mm (44 along the pen, 52 around Ø18.5), PNG at 600 dpi |
| `carton-dieline-en.svg/.png` | carton artwork for 1 pen, panels 48.5 / 26 / 48.5 / 26, height 171 |
| `carton-construction.svg/.png` | dieline structure, insert, section and key dimensions for the carton printer |
| `pen-assembly.mp4` | video of the pen coming apart (2206 × 416, no sound), made of the same frames as the scroll animation in `assets/img/pen-anim/` |
| `print/carton-en/uk-artwork.pdf` | for the carton printer: CMYK, 100 % K text, 3 mm bleed, die and creases as spot colours `Dieline` and `Crease` (overprint) |
| `print/carton-en/uk-proof.pdf` | the same with the seal, glue and Braille areas marked, for approval |
| `print/ean-label-SAMPLE.pdf`, `print/verify-label-SAMPLE.pdf` | the two labels for the codes panel (38 × 22 and 50 × 22 mm) with sample codes |
| `print/braille-en-spec.pdf` | 1:1 sheet for the maker of the Braille embossing tool |
| `print/pen-label-en/uk.pdf`, `print/tamper-seal.pdf` | for the label printer: CMYK, 2 mm bleed, spot die line |
| `pen-render-capped/uncapped.png` | side renders of the 3D pen (16 px/mm, transparent); references for the site photos, also on the verify page |

Pen: 161.95 ± 1.00 long with cap, Ø18.86 ± 0.60 max. The label sits 64–108 mm from
the cap tip, clear of the cap joint and the dose window. The carton holds one pen in the middle of a
folded board insert and the instruction booklet (≤ 160 × 44 × 4 mm)
flat behind it; inner cavity 48 × 25.5 × 170 mm. The printer makes the final die from
these sizes and the board caliper; approve a white sample with a real pen first.
The carton is printed without codes: the codes panel has two dashed frames, 1 mm inside the
label edges, which show where the verify label and the EAN label go and disappear under them.

**Print master: the English carton and pen label** (decided 2026-12-28). The Ukrainian versions are kept as an alternative.

Still missing before the carton can go to press: marketing authorisation holder, manufacturer,
registration number, full excipient list, in-use storage time. The EAN label needs a GTIN from GS1:
`mkprint.py ean <13 digits>` then makes `print/ean-label.pdf`.

Text size follows the EU readability guideline (7 points or an x-height of 1.4 mm, lines 3 mm apart):
carton back 7.1 pt with 3.0 mm lines, English pen label 7.5 pt. The Ukrainian pen label is still at 5.6 pt.

Braille on the English carton reads `yezret 30 mg/3 ml` (uncontracted English, Marburg Medium), as
spot colour `Braille` on the left side panel. The text lives in `tools/print/braille.py`. Ukraine
asks for Ukrainian Braille on the outer pack, so a pack sold there needs that line added.

Rebuild with `python3 tools/print/mkprint.py carton en artwork` (or `proof`, `label uk`,
`seal`, `braille`, `ean [gtin]`, `verify-sample`, `serials <roll.csv> <out.pdf>`). Needs reportlab, pypdf, fonttools, qrcode,
python-barcode, Pillow and Ghostscript's ICC profiles.

## Languages

English copy lives in the HTML. Ukrainian copy is the `UK` object in each page's
script, keyed by each element's `data-t`; the portal keeps both languages in one
dictionary. The visitor's choice is remembered in `localStorage`.

## Pre-launch password

Until launch, `middleware.js` (Vercel Routing Middleware) asks every visitor for a
username and password, on every page including `/verify` and `/lab`. Only a SHA-256
hash is stored in the file. To open the site to everyone, delete `middleware.js` and push.
To change the password, replace `HASH` with the SHA-256 of `user:newpassword`.
A private link `https://yezret.eu/?key=<key>` opens the site without the password for 30 days on that device;
only the SHA-256 of the key is stored (`LINK_HASH`). Replace it to cancel the link.

## Hosting

Vercel, linked to this repository: every push to `main` deploys. `vercel.json`
serves the folder with `noindex` headers and clean URLs (`/verify`, `/lab`).

Domains: **yezret.eu** is the main address. `www.yezret.eu`, `yezret.ae` and
`www.yezret.ae` redirect to it. The QR on every carton encodes
`https://yezret.eu/verify?code=<CODE>` (set in `assets/config.js` as `site`), so the
domain must not change once cartons are printed. Keep yezret.eu renewed for as long
as any pack is on the market.

## Before this goes public

Advertising prescription medicines to the general public is restricted in
Ukraine. Keep the page addressed to healthcare professionals, and have the copy,
the clinical figures and the QC specifications reviewed by regulatory before launch.
