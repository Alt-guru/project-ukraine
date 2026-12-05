# Paveikslėlių promptai (Grok Imagine), v2: Aevamere tipo pieštukas

Pieštuko forma imama iš Aevamere: **daugkartinės dozės 3 ml pieštukas su dozės ratuku**
(kaip parkeris). Jo dalys:
- dangtelis su prispaudžiamu „klipu“;
- plona juosta tarp dangtelio ir korpuso;
- ilgas lygus korpusas su vieta etiketei;
- netoli galo stačiakampis dozės langelis su skaičių būgneliu;
- rifliuotas dozės ratukas ir apvalus mygtukas gale.

Iš Aevamere imame **tik formą**. Jų ženklo, šešiakampio monogramos ir užrašo
„research purposes only“ nenaudojame: registruotas vaistas neturi atrodyti kaip tyrimų peptidų prekė.

Mūsų skiriamieji ženklai:
- matinė balta spalva;
- **spalvota juosta tarp dangtelio ir korpuso**: 2 mg mėlyna, 4 mg mėtinė, 8 mg gintarinė, 12 mg raudona;
- ta pati spalva ant pakuotės krašto.

## Kaip naudoti

1. Kiekvieno prompto pradžioje naudok **PIEŠTUKO** ir (jei reikia) **PAKUOTĖS** aprašymą.
   Pabaigoje pridėk **STILIAUS BLOKĄ**. Tada pieštukas visuose paveikslėliuose bus tas pats.
2. Įrašyk `crimson red (#E0103A)` arba kitos dozės spalvą ten, kur parašyta `[DOSE COLOUR]`.
3. Išsaugok failą nurodytu vardu (`assets/…`) ir atsiųsk man.

## Bendros taisyklės

- **Jokio teksto ant pieštuko ir pakuotės.** AI raides sugadina. Etiketę (pavadinimą, dozę,
  LOT, EXP, QR) uždėsiu pats ant švarios vietos arba Photoshop'e.
- **Jokių „prieš / po“ ir lieknėjimo kūnų.** Ukrainoje receptinių vaistų reklama ribojama.
- **Žmonės neturi būti panašūs į realius asmenis.** Veidai iš šono, nefokuse arba visai nerodomi.
- **Pakuotės nuotraukoms fonas grynai baltas** (#FFFFFF), nes toks svetainės fonas.
  Generuok didžiausia raiška ir išsirink geriausią iš 4–8 variantų.
- **Spalvų variantai:** sugeneruok vieną gerą 12 mg nuotrauką, o kitas spalvas perdažyk
  Photoshop'e (juostą ir pakuotės kraštą). Taip visos keturios dozės bus identiškos.

---

## PIEŠTUKO aprašymas (kopijuok į promptą)

```
A premium multi-dose injection pen for a 3 mL cartridge, shaped like an elegant fountain pen,
about 16 cm long and 1.7 cm in diameter. Matte satin white polymer with a soft-touch finish and
precise injection-moulded seams. On the left: a domed cap with a slim integrated pocket clip running
along its length. Where the cap meets the barrel: a thin glossy band ring in [DOSE COLOUR]. The long
smooth cylindrical barrel has a large clean blank label area. Near the right end: a small
rounded-rectangle dose window with a raised frame, showing a single black "0" on a white number drum.
At the right end: a finely ribbed white dose-selector dial and a small round push button.
```

## PAKUOTĖS aprašymas (kopijuok į promptą)

```
A slim, long rectangular carton sized for one pen (about 19 × 5 × 3 cm), made of matte uncoated
white board with a very fine embossed hairline pattern of interlocking lines. A die-cut window on the
front shows the pen's dose window and dial inside. A thin band in [DOSE COLOUR] runs along the bottom
edge of the front. Large clean blank areas for the label. Crisp folded edges.
```

## STILIAUS BLOKAS (prie kiekvieno prompto pabaigos)

```
Premium pharmaceutical product photography in the style of a flagship consumer-tech launch.
Clean, calm, precise. Soft diffused key light from the upper left, gentle cool fill, soft contact
shadows, high dynamic range, crisp focus, photorealistic, medium-format camera look.
Colour palette: pure white, warm light grey, graphite, with one accent colour only: [DOSE COLOUR].
No text, no letters, no logos, no brand names, no watermarks.
```

---

## 1. Hero: pieštukas ir pakuotė (svarbiausias)
**Kur:** pagrindinis puslapis po antrašte. **Failas:** `assets/hero.png`. **Santykis:** 2:1 (2400×1200).

```
[PIEŠTUKO aprašymas] [PAKUOTĖS aprašymas]
Composition: the pen lies diagonally across the upper half of the frame, its dial end pointing to the
upper right; the closed slim carton lies flat and horizontal below it, slightly overlapping in depth,
with the pen's dial visible through the die-cut window. Both on a glossy pure white surface with a
faint mirror reflection and soft contact shadows. Wide composition, objects centred, generous empty
white space around them. Aspect ratio 2:1.
[STILIAUS BLOKAS]   (DOSE COLOUR = crimson red #E0103A)
```

**1b–1d. Kitos dozės** (`hero-2.png`, `hero-4.png`, `hero-8.png`). Geriausia perdažyti 12 mg
nuotrauką. Jei generuosi iš naujo, `[DOSE COLOUR]` pakeisk į:
`sky blue #2F8CFF` (2 mg), `mint green #17B897` (4 mg), `warm amber #F2A516` (8 mg).

## 2. Pieštukas vienas, „produkto portretas“
**Kur:** hero telefone ir kortelė „Keturios dozės, keturios spalvos“. **Failas:** `assets/pen.png`. **Santykis:** 3:2.

```
[PIEŠTUKO aprašymas]
The pen alone, floating at a gentle 20° diagonal, cap on, viewed slightly from above so the clip, the
colour band and the dose window are all visible. Pure white seamless background, soft shadow beneath.
Aspect ratio 3:2.
[STILIAUS BLOKAS]
```

## 3. Dozės ratukas: stambus planas
**Kur:** dozavimo skiltis „Kaip naudoti pieštuką“. **Failas:** `assets/dial-macro.png`. **Santykis:** 16:9.

```
[PIEŠTUKO aprašymas]
Extreme close-up macro of the right end of the pen: the rounded-rectangle dose window with its raised
frame and white number drum, the finely ribbed dose-selector dial and the round push button.
Shallow depth of field, the dose window in sharp focus, a thin specular highlight along the matte
barrel. Light warm-grey seamless background. Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 4. Pieštukas išardytas į dalis (Apple stiliaus animacijai)
**Kur:** scroll'o animacija „Kaip veikia pieštukas“. **Failas:** `assets/pen-exploded.png`. **Santykis:** 21:9.

```
[PIEŠTUKO aprašymas]
Technical exploded view of the pen laid out horizontally and perfectly aligned along one axis, parts
separated by even gaps: the cap with its clip, a small disposable pen needle with its outer shield,
the clear glass 3 mL cartridge with a grey rubber plunger and a pale clear liquid, the cartridge
holder, the barrel with the colour band, the dose window mechanism, the ribbed dial and the push
button. Pure white background, soft even light, subtle shadows, every part crisp. Aspect ratio 21:9.
[STILIAUS BLOKAS]
```

## 5. Dozės nustatymas rankomis
**Kur:** kortelė „Viena injekcija per savaitę“ arba žingsniai. **Failas:** `assets/dialing.png`. **Santykis:** 4:5.

```
[PIEŠTUKO aprašymas]
Close-up of two hands holding the pen horizontally, a thumb and index finger turning the ribbed
dose-selector dial, the dose window facing the camera. Bright soft morning light in a calm modern
home, light linen sleeve, natural skin texture, face not visible, no needle visible. Shallow depth of
field, reassuring and precise. Aspect ratio 4:5.
[STILIAUS BLOKAS]
```

## 6. Atidaryta pakuotė (išpakavimas)
**Kur:** skiltis „Pakuotėje“ (pieštukas, adatos, lapelis). **Failas:** `assets/unboxing.png`. **Santykis:** 3:2.

```
[PAKUOTĖS aprašymas] [PIEŠTUKO aprašymas]
Top-down view of the slim carton open, its lid folded back, the pen resting in a moulded white pulp
insert; beside it a small stack of sealed disposable pen needles and a neatly folded blank paper
leaflet. Pure white surface, soft shadows, orderly flat-lay composition. Aspect ratio 3:2.
[STILIAUS BLOKAS]
```

## 7. QR kodo skenavimas telefonu
**Kur:** patikrinimo puslapio viršus. **Failas:** `assets/scan.png`. **Santykis:** 4:3.

```
[PAKUOTĖS aprašymas]
A hand holding a modern smartphone, scanning a small square code printed on the end panel of the slim
carton. The phone screen shows only a soft green circle with a white check mark, nothing else. A bright
modern pharmacy counter softly blurred in the background. Aspect ratio 4:3.
[STILIAUS BLOKAS]
```
> Ekrane ar kode gali atsirasti „šiukšlių“. Tada ekraną uždengsiu tikru mūsų patikrinimo puslapio vaizdu.

## 8. Kokybės kontrolės laboratorija
**Kur:** patikrinimo puslapis ir skiltis „Kiekviena partija ištirta“. **Failas:** `assets/lab-qc.png`. **Santykis:** 3:2.

```
Pharmaceutical quality-control laboratory: gloved hands of a scientist placing a clear glass 3 mL
cartridge into the autosampler tray of an HPLC instrument. White laboratory, brushed stainless steel,
light-blue nitrile gloves, a rack of cartridges with one crimson cap in the foreground. Clean, bright,
precise, shallow depth of field. Aspect ratio 3:2.
[STILIAUS BLOKAS]   (DOSE COLOUR = crimson red)
```

## 9. Sterili gamybos linija
**Kur:** skiltis „Pagaminta pagal ES GMP“. **Failas:** `assets/fill-line.png`. **Santykis:** 16:9.

```
Aseptic cartridge filling line inside a pharmaceutical cleanroom: rows of clear glass 3 mL
cartridges moving on a stainless-steel conveyor behind clear isolator glass, cool white even light,
an operator in a full white cleanroom suit softly blurred in the background. Orderly, precise,
high-end industrial photography. Aspect ratio 16:9.
[STILIAUS BLOKAS]   (DOSE COLOUR = crimson red, used very sparingly)
```

## 10. Gydytojo konsultacija
**Kur:** blokas „Klausimai medikams“ ir kontaktų skiltis. **Failas:** `assets/consult.png`. **Santykis:** 16:9.

```
A physician in a white coat showing a white fountain-pen-shaped injection pen to a middle-aged
patient across a light oak desk in a modern, bright clinic with large windows and soft daylight.
Candid documentary style, seen from slightly behind the patient's shoulder, the physician in soft
focus, natural expressions, calm and trustworthy atmosphere. Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 11. Mechanizmo vizualas (tamsus)
**Kur:** juodas mechanizmo blokas, fonas už žiedų. **Failas:** `assets/molecule.png`. **Santykis:** 16:9.

```
Abstract scientific macro visual on a pure black background: three translucent glowing spheres in
sky blue, mint green and crimson red, overlapping at the centre where a delicate bright white peptide
chain structure floats. Fine particle bokeh, soft volumetric light, elegant and minimal, lots of black
negative space at the top for a headline. Aspect ratio 16:9. No text.
```

## 12. Savaitės ritualas (natiurmortas)
**Kur:** kortelė „Viena injekcija per savaitę“. **Failas:** `assets/week.png`. **Santykis:** 4:5.

```
[PIEŠTUKO aprašymas]
Minimal still life: the pen lying diagonally on a light linen surface next to a small blank paper desk
calendar with one square circled in red marker, a clear glass of water, soft morning sunlight with
gentle window-frame shadows. Calm, clean, airy. No readable text. Aspect ratio 4:5.
[STILIAUS BLOKAS]
```

## 13. Vaistinė
**Kur:** skiltis „Kur įsigyti“ (po registracijos). **Failas:** `assets/pharmacy.png`. **Santykis:** 16:9.

```
[PAKUOTĖS aprašymas]
A pharmacist in a modern, bright pharmacy handing the slim white carton across the counter to a
customer seen from behind. Shelves softly blurred, natural light, friendly and professional.
Aspect ratio 16:9.
[STILIAUS BLOKAS]
```

## 14. Dalinimosi paveikslėlis (Telegram / Viber / Facebook peržiūra)
**Failas:** `assets/og.png`. **Santykis:** 1200×630.

```
[PIEŠTUKO aprašymas] [PAKUOTĖS aprašymas]
The pen and the slim carton placed in the right third of the frame on a pure white background, the
left half completely empty for a title. Soft shadow, premium studio light. Aspect ratio 1.91:1.
[STILIAUS BLOKAS]
```

---

## Ko negeneruoti

- Pieštuko su nuimta adatos apsauga, kraujo ar injekcijos į odą stambiu planu.
- Svarstyklių, centimetrų juostų, „lieknėjimo“ kūnų.
- Gydytojų „stock“ pozomis, žiūrinčių tiesiai į kamerą.
- Neoninių ir violetinių „AI“ gradientų.
- Aevamere ženklo, šešiakampio monogramos ir užrašų „research use“.
