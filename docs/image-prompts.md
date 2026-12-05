# Paveikslėlių promptai (Grok Imagine), v3: tikrasis pieštukas

Pagrindas: gamintojo pieštuko nuotrauka ir specifikacija. Tai **vienkartinis daugkartinės dozės
automatinis pieštukas**:
- 3 ml užtaisas;
- dozė nustatoma ratuku nuo 0 iki 0,80 ml (80 IU, 80 klikų);
- adatos 31G/32G;
- pieštuko spalva **mėlyna**.

**Pakuotė:** pagal Mounjaro daugkartinės dozės pakuotės **logiką**:
- baltas kartonas;
- didelis baltas etiketės laukas ant spalvoto skydelio;
- ryški juosta su dozių informacija;
- Rx, LOT/EXP/SN ir 2D kodas ant šono.

Lilly spalvų (levandų / purpurinės), jų logotipo ir išdėstymo „vienas prie vieno“ **nekopijuojame**.
Pas mus spalvos kitos: mėlyna (pieštukas ir skydelis) ir raudona juosta (#E0103A).

---

## Kaip generuoti

**Geriausias būdas: su pavyzdžiu.** Jei Grok leidžia įkelti paveikslėlį (redagavimas arba
„image to image“), įkelk gamintojo pieštuko nuotrauką ir naudok **A variantą** (žr. 1 punktą).
Tada forma bus tiksliai jūsų.

**Be pavyzdžio:** naudok **B variantą**. Prompto pradžioje įklijuok PIEŠTUKO aprašymą,
pabaigoje STILIAUS BLOKĄ.

## Taisyklės

- **Jokio teksto ant pieštuko ir pakuotės.** AI raides sugadina, todėl pavadinimą, dozę,
  LOT/EXP ir QR uždėsiu pats ant tuščių laukų.
- **Jokių „prieš / po“ ir lieknėjimo kūnų.** Ukrainoje receptinių vaistų reklama ribojama.
- **Žmonės neturi būti panašūs į realius asmenis.** Veidai iš šono arba nefokuse.
- **Produkto nuotraukoms grynai baltas fonas.** Generuok didžiausia raiška ir rinkis iš 4–8 variantų.
- **Spalva:** jei mėlyna išeis per ryški ar per tamsi, pakeisk HEX kodą
  (pvz. `#2F6FD0` ryškesnė, `#3A5FA8` tamsesnė, `#6FA3E8` šviesesnė).

---

## PIEŠTUKO aprašymas

```
A disposable multi-dose injection pen for a 3 mL glass cartridge, about 16 cm long and 1.8 cm in
diameter, perfectly cylindrical and minimal. From the back end to the tip:
(1) a wide cylindrical dose-selector knob in light grey with deep, fine vertical knurling around its
circumference and a flat end face;
(2) a long smooth main body in satin matte medical blue (#2F6FD0), with a small raised rounded-rectangle
window frame near the knob end and, right beside it, a small square dose window showing the number drum;
(3) a thin light-grey collar with a tiny arrow-shaped alignment tab;
(4) a light-grey cartridge holder, slightly narrower than the body, with a long rounded-rectangle viewing
window through which the clear glass cartridge, a pale clear liquid and the grey rubber plunger are visible;
(5) a short threaded needle hub at the tip, no needle attached.
Precise injection-moulded seams, clean modern medical-device design.
```

## PAKUOTĖS aprašymas

```
A long rectangular pharmaceutical tuck-end carton sized for one pen, about 19 × 4.5 × 4.5 cm, made of
bright white smooth board with crisp folded edges. Front panel: a soft pale-blue background panel
(#E8EFFB) holding a large white rounded-rectangle label area left blank for the product name and
strength; below it a solid crimson red (#E0103A) rounded band left blank for dose information; a few
thin grey printed hairlines. Side panel: a blank white rectangle for lot, expiry and serial number and
a small blank square for a 2D code. Clean, clinical, premium print finish.
```

## STILIAUS BLOKAS

```
Premium pharmaceutical product photography in the style of a flagship consumer-tech launch.
Clean, calm, precise. Soft diffused key light from the upper left, gentle cool fill, soft contact
shadows, high dynamic range, crisp focus, photorealistic, medium-format camera look.
Colour palette: pure white, light grey, medical blue (#2F6FD0) and one crimson red accent (#E0103A).
No text, no letters, no numbers, no logos, no brand names, no watermarks.
```

---

## 1. Hero: pieštukas ir pakuotė (svarbiausias)
**Kur:** pagrindinis puslapis po antrašte. **Failas:** `assets/hero.png`. **Santykis:** 2:1 (2400×1200).

**A variantas (su įkelta pieštuko nuotrauka):**
```
Use the uploaded injection pen as the exact reference: keep its shape, proportions, knurled knob,
dose window, cartridge viewing window and threaded tip exactly the same. Change the main body colour to
satin matte medical blue (#2F6FD0); keep the knob, collar and cartridge holder light grey. Remove all
printed or embossed text. Place the pen lying horizontally in front of an upright long white carton
[PAKUOTĖS aprašymas]. Glossy pure white surface with a faint mirror reflection, soft contact shadows,
wide composition, generous empty white space. Aspect ratio 2:1.
[STILIAUS BLOKAS]
```

**B variantas (be nuotraukos):**
```
[PIEŠTUKO aprašymas] [PAKUOTĖS aprašymas]
Composition: the pen lies horizontally in the foreground, knob to the left, tip to the right; the
carton stands upright behind it, angled slightly towards the camera so the front and one side panel
are visible. Glossy pure white surface with a faint mirror reflection and soft contact shadows. Wide
composition, objects centred, generous empty white space. Aspect ratio 2:1.
[STILIAUS BLOKAS]
```

## 2. Pieštukas vienas
**Kur:** hero telefone ir skiltis „Vienas pieštukas, dozė ratuku“. **Failas:** `assets/pen.png`. **Santykis:** 3:2.

```
[PIEŠTUKO aprašymas]
The pen alone, floating at a gentle 15° diagonal, viewed slightly from above so the knurled knob, the
dose window and the cartridge viewing window are all visible. Pure white seamless background, soft
shadow beneath. Aspect ratio 3:2.
[STILIAUS BLOKAS]
```

## 3. Dozės ratukas ir langelis: stambus planas
**Kur:** dozavimo skiltis, žingsnis „Nustatykite dozę“. **Failas:** `assets/dial-macro.png`. **Santykis:** 16:9.

```
[PIEŠTUKO aprašymas]
Extreme close-up macro of the back end of the pen: the light-grey knurled dose-selector knob in
sharp focus, the blue body and the small square dose window beside it. Shallow depth of field, a thin
specular highlight along the satin blue body, light-grey seamless background. Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 4. Užtaiso langelis: stambus planas
**Kur:** skiltis „Matote, kiek liko“ arba kokybės skiltis. **Failas:** `assets/cartridge-macro.png`. **Santykis:** 16:9.

```
[PIEŠTUKO aprašymas]
Macro close-up of the light-grey cartridge holder: through its long rounded viewing window the clear
glass 3 mL cartridge, the pale clear liquid with a tiny air bubble and the grey rubber plunger are
visible in crisp detail; the threaded needle hub at the right. Light passes through the glass with a
subtle refraction. Shallow depth of field, light-grey background. Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 5. Išardytas pieštukas (Apple stiliaus animacijai)
**Kur:** scroll'o animacija „Kaip veikia pieštukas“. **Failas:** `assets/pen-exploded.png`. **Santykis:** 21:9.

```
[PIEŠTUKO aprašymas]
Technical exploded view of the pen laid out horizontally and perfectly aligned along one axis, parts
separated by even gaps: the knurled dose-selector knob, the internal dose mechanism with its number
drum and spring, the blue main body, the collar, the clear glass 3 mL cartridge with grey rubber
plunger and pale liquid, the light-grey cartridge holder with its viewing window, and a small
disposable pen needle with its outer shield. Pure white background, soft even light, every part crisp.
Aspect ratio 21:9.
[STILIAUS BLOKAS]
```

## 6. Dozės nustatymas rankomis
**Kur:** žingsniai „Kaip naudoti“. **Failas:** `assets/dialing.png`. **Santykis:** 4:5.

```
[PIEŠTUKO aprašymas]
Close-up of two hands holding the pen horizontally, a thumb and index finger turning the knurled grey
dose-selector knob, the dose window facing the camera. Bright soft morning light in a calm modern
home, light linen sleeve, natural skin texture, face not visible, no needle attached. Shallow depth of
field, precise and reassuring. Aspect ratio 4:5.
[STILIAUS BLOKAS]
```

## 7. Pakuotė viena (pack shot)
**Kur:** patikrinimo puslapis ir skiltis „Pakuotė“. **Failas:** `assets/carton.png`. **Santykis:** 4:3.

```
[PAKUOTĖS aprašymas]
The carton alone, standing upright at a three-quarter angle so the front panel and the side panel
with the blank lot/expiry box and the blank 2D-code square are both visible. Pure white seamless
background, soft contact shadow. Aspect ratio 4:3.
[STILIAUS BLOKAS]
```

## 8. Atidaryta pakuotė (išpakavimas)
**Kur:** skiltis „Pakuotėje“. **Failas:** `assets/unboxing.png`. **Santykis:** 3:2.

```
[PAKUOTĖS aprašymas] [PIEŠTUKO aprašymas]
Top-down flat lay: the carton lying open with its tuck flap lifted, the blue pen resting beside it on
a white moulded pulp insert, a small row of sealed disposable pen needles and a neatly folded blank
paper leaflet. Pure white surface, soft shadows, orderly composition. Aspect ratio 3:2.
[STILIAUS BLOKAS]
```

## 9. QR kodo skenavimas telefonu
**Kur:** patikrinimo puslapio viršus. **Failas:** `assets/scan.png`. **Santykis:** 4:3.

```
[PAKUOTĖS aprašymas]
A hand holding a modern smartphone, scanning the small square 2D code on the side panel of the carton.
The phone screen shows only a soft green circle with a white check mark, nothing else. A bright modern
pharmacy counter softly blurred in the background. Aspect ratio 4:3.
[STILIAUS BLOKAS]
```
> Ekrane ar kode gali atsirasti „šiukšlių“. Tada ekraną uždengsiu tikru patikrinimo puslapio vaizdu.

## 10. Kokybės kontrolės laboratorija
**Kur:** patikrinimo puslapis ir skiltis „Kiekviena partija ištirta“. **Failas:** `assets/lab-qc.png`. **Santykis:** 3:2.

```
Pharmaceutical quality-control laboratory: gloved hands of a scientist placing a clear glass 3 mL
cartridge into the autosampler tray of an HPLC instrument. White laboratory, brushed stainless steel,
light-blue nitrile gloves, a rack of cartridges in the foreground. Clean, bright, precise, shallow
depth of field. Aspect ratio 3:2.
[STILIAUS BLOKAS]
```

## 11. Sterili gamybos linija
**Kur:** skiltis „Pagaminta pagal ES GMP“. **Failas:** `assets/fill-line.png`. **Santykis:** 16:9.

```
Aseptic cartridge filling line inside a pharmaceutical cleanroom: rows of clear glass 3 mL cartridges
in a nest tray moving on a stainless-steel conveyor behind clear isolator glass, cool white even light,
an operator in a full white cleanroom suit softly blurred in the background. Orderly, precise,
high-end industrial photography. Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 12. Gydytojo konsultacija
**Kur:** blokas „Klausimai medikams“. **Failas:** `assets/consult.png`. **Santykis:** 16:9.

```
A physician in a white coat showing a slim blue injection pen to a middle-aged patient across a light
oak desk in a modern, bright clinic with large windows and soft daylight. Candid documentary style,
seen from slightly behind the patient's shoulder, the physician in soft focus, natural expressions,
calm and trustworthy atmosphere. Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 13. Mechanizmo vizualas (tamsus)
**Kur:** juodas mechanizmo blokas. **Failas:** `assets/molecule.png`. **Santykis:** 16:9.

```
Abstract scientific macro visual on a pure black background: three translucent glowing spheres in
sky blue, mint green and crimson red, overlapping at the centre where a delicate bright white peptide
chain structure floats. Fine particle bokeh, soft volumetric light, elegant and minimal, lots of black
negative space at the top for a headline. Aspect ratio 16:9. No text.
```

## 14. Savaitės ritualas (natiurmortas)
**Kur:** kortelė „Viena injekcija per savaitę“. **Failas:** `assets/week.png`. **Santykis:** 4:5.

```
[PIEŠTUKO aprašymas]
Minimal still life: the blue pen lying diagonally on a light linen surface next to a small blank paper
desk calendar with one square circled in red marker and a clear glass of water, soft morning sunlight
with gentle window-frame shadows. Calm, clean, airy. No readable text. Aspect ratio 4:5.
[STILIAUS BLOKAS]
```

## 15. Vaistinė
**Kur:** skiltis „Kur įsigyti“ (po registracijos). **Failas:** `assets/pharmacy.png`. **Santykis:** 16:9.

```
[PAKUOTĖS aprašymas]
A pharmacist in a modern, bright pharmacy handing the long white carton across the counter to a
customer seen from behind. Shelves softly blurred, natural light, friendly and professional.
Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 16. Dalinimosi paveikslėlis (Telegram / Viber / Facebook peržiūra)
**Failas:** `assets/og.png`. **Santykis:** 1200×630.

```
[PIEŠTUKO aprašymas] [PAKUOTĖS aprašymas]
The pen and the carton placed in the right third of the frame on a pure white background, the left
half completely empty for a title. Soft shadow, premium studio light. Aspect ratio 1.91:1.
[STILIAUS BLOKAS]
```

---

## Ko negeneruoti

- Adatos be apsaugos, kraujo ar injekcijos į odą stambiu planu.
- Svarstyklių, centimetrų juostų, „lieknėjimo“ kūnų.
- Lilly / Mounjaro logotipo, levandų ir purpurinių spalvų, jų išdėstymo „vienas prie vieno“.
- Gydytojų „stock“ pozomis, žiūrinčių į kamerą.
- Neoninių ir violetinių „AI“ gradientų.
