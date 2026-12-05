# Paveikslėlių promptai (Grok Imagine)

Promptai parašyti angliškai, nes Grok angliškai duoda tikslesnius rezultatus. Kiekvieno prompto
pabaigoje pridėk bendrą **STILIAUS BLOKĄ**: tada visi paveikslėliai atrodys kaip viena fotosesija.

Kiekvienam paveikslėliui nurodyta, kur jis eis svetainėje ir kokiu failo vardu jį išsaugoti
(`assets/…`). Įkelk failą tokiu vardu, ir aš jį įstatysiu.

## Bendros taisyklės

- **Jokio teksto paveikslėliuose.** AI tekstą sugadina (kreivos raidės), todėl etiketes, dozes
  ir pavadinimus dedu HTML'e arba ant švarios pakuotės pats.
- **Jokių Lilly / Mounjaro / Zepbound formų ir spalvų.** Prompte nerašyk prekių ženklų.
  Mūsų pieštukas yra savas: baltas, su grafito mygtuku ir spalvotu dozės žiedu.
- **Jokių „prieš / po“ kūno nuotraukų ir lieknėjimo kūnų.** Ukrainoje receptinių vaistų
  reklama ribojama, o tokie vaizdai būtų laikomi klaidinančiu poveikio žadėjimu.
- **Žmonės neturi būti panašūs į realius asmenis.** Veidus geriau rodyti iš šono, nefokuse
  arba iš viso nerodyti.
- **Kokybė:** generuok didžiausia raiška, išsirink geriausią iš 4–8 variantų ir, jei reikia,
  padidink (upscale). Pakuotės nuotraukoms fonas turi būti grynai baltas (#FFFFFF),
  nes svetainės fonas baltas.
- **Kraštinių santykis** nurodytas prie kiekvieno paveikslėlio. Jei Grok leidžia pasirinkti
  santykį nustatymuose, rinkis ten; jei ne, jis jau įrašytas prompte.

## STILIAUS BLOKAS (pridėk prie kiekvieno prompto)

```
Premium pharmaceutical product photography in the style of a flagship consumer-tech launch.
Clean, calm, precise. Soft diffused key light from the upper left, gentle cool fill, soft contact
shadows, high dynamic range, crisp focus, photorealistic, medium-format camera look.
Colour palette: pure white, light grey, graphite, with one crimson red accent (#E0103A).
No text, no letters, no numbers, no logos, no brand names, no watermarks.
```

---

## 1. Hero: pieštukas ir pakuotė (svarbiausias)
**Kur:** pagrindinis puslapis, po antrašte. **Failas:** `assets/hero.png`. **Santykis:** 2:1 (pvz. 2400×1200).

```
A sleek white prefilled injection pen lying horizontally on a glossy white surface, in front of an
upright minimalist pharmaceutical carton. The carton is matte white card with crisp edges, a single
crimson red band along the bottom edge, and large clean blank areas where a label will be printed.
The pen: smooth glossy white cylindrical body, frosted translucent light-grey cap on the left end,
a small dark rectangular dose window in the middle, a thin crimson ring near the right end, and a
graphite push button with fine vertical knurling at the right end. A faint mirror reflection of both
objects on the floor. Wide composition, products centred, generous empty white space all around,
pure white seamless background. Aspect ratio 2:1.
```

### 1b–1d. Ta pati scena kitoms dozėms (nebūtina)
Su jomis spalvų taškeliai hero dalyje perjungs nuotraukas. **Failai:** `assets/hero-2.png`,
`assets/hero-4.png`, `assets/hero-8.png` (`hero.png` lieka 12 mg).
Tame pačiame prompte pakeisk `crimson red` į:
- 2 mg: `sky blue (#2F8CFF)`
- 4 mg: `mint green (#17B897)`
- 8 mg: `warm amber (#F2A516)`

> Patarimas: AI kiekvieną kartą nupieš kiek kitokią pakuotę. Geriau sugeneruoti vieną gerą
> 12 mg nuotrauką ir kitas spalvas perdažyti Photoshop'e (raudona juosta ir žiedas), tada
> visos keturios bus identiškos.

## 2. Pieštuko stambus planas
**Kur:** dozavimo skiltis „Kaip naudoti pieštuką“. **Failas:** `assets/pen-macro.png`. **Santykis:** 16:9.

```
Extreme close-up macro of the end of a white prefilled injection pen: a small dark rectangular dose
window with a soft glow inside, a thin crimson ring, and a graphite push button with fine vertical
knurling. Shallow depth of field, the dose window in sharp focus, the rest falling off softly.
Light-grey seamless background, elegant studio lighting with a thin specular highlight running along
the glossy white body. Aspect ratio 16:9.
```

## 3. Injekcija (gyvenimiška, rami)
**Kur:** kortelė „Viena injekcija per savaitę“ arba dozavimo skiltis. **Failas:** `assets/inject.png`. **Santykis:** 4:5.

```
Close-up of a person's hands calmly holding a white prefilled injection pen flat against the side of
the lower abdomen, a light grey t-shirt lifted slightly. Bright, soft morning light in a calm modern
home, shallow depth of field, natural skin texture, face not visible, no needle visible. Tasteful,
reassuring, clinical but human. Aspect ratio 4:5.
```

## 4. Gydytojo konsultacija
**Kur:** blokas „Klausimai medikams“ ir kontaktų skiltis. **Failas:** `assets/consult.png`. **Santykis:** 16:9.

```
A physician in a white coat talking with a middle-aged patient across a light oak desk in a modern,
bright clinic with large windows and soft daylight. A tablet lies on the desk. Candid documentary
style, both people seen in three-quarter view from slightly behind the patient, the physician in soft
focus, natural expressions, calm and trustworthy atmosphere, neutral interior with a single crimson
accent object. Aspect ratio 16:9.
```

## 5. Kokybės kontrolės laboratorija
**Kur:** patikrinimo puslapis ir skiltis „Kiekviena partija ištirta“. **Failas:** `assets/lab-qc.png`. **Santykis:** 3:2.

```
Pharmaceutical quality-control laboratory: gloved hands of a scientist placing a small clear glass
vial into the autosampler tray of an HPLC instrument. White laboratory, brushed stainless steel,
light-blue nitrile gloves, a rack of vials with one crimson cap in the foreground. Clean, bright,
precise, shallow depth of field. Aspect ratio 3:2.
```

## 6. Sterili gamybos linija
**Kur:** nauja skiltis „Pagaminta pagal ES GMP“ (pasitikėjimui). **Failas:** `assets/fill-line.png`. **Santykis:** 16:9.

```
Aseptic filling line inside a pharmaceutical cleanroom: rows of small glass cartridges moving on a
stainless-steel conveyor behind clear isolator glass, cool white even light, an operator in a full
white cleanroom suit softly blurred in the background. Orderly, precise, high-end industrial
photography. Aspect ratio 16:9.
```

## 7. QR kodo skenavimas telefonu
**Kur:** patikrinimo puslapio viršus. **Failas:** `assets/scan.png`. **Santykis:** 4:3.

```
A hand holding a modern smartphone, scanning a square QR code printed on the side panel of a white
medicine carton that has a crimson red band. The phone screen shows only a soft green circle with a
white check mark, nothing else. A bright modern pharmacy counter softly blurred in the background.
Aspect ratio 4:3.
```
> Telefono ekrane ir QR kode gali atsirasti „šiukšlių“. Jei taip nutiks, ekraną galiu uždengti
> tikru mūsų patikrinimo puslapio vaizdu.

## 8. Mechanizmo vizualas (tamsus)
**Kur:** juodas mechanizmo blokas, kaip fonas už žiedų. **Failas:** `assets/molecule.png`. **Santykis:** 16:9.

```
Abstract scientific macro visual on a pure black background: three translucent glowing spheres in
sky blue, mint green and crimson red, overlapping at the centre where a delicate bright white peptide
chain structure floats. Fine particle bokeh, soft volumetric light, elegant and minimal, lots of
black negative space at the top for a headline. Aspect ratio 16:9.
```

## 9. Savaitės ritualas (natiurmortas)
**Kur:** kortelė „Viena injekcija per savaitę“. **Failas:** `assets/week.png`. **Santykis:** 4:5.

```
Minimal still life: a white prefilled injection pen lying diagonally on a light linen surface next to
a small blank paper desk calendar with one square circled in red marker, a clear glass of water, soft
morning sunlight with gentle window-frame shadows. Calm, clean, airy. No readable text. Aspect ratio 4:5.
```

## 10. Vaistinė
**Kur:** skiltis „Kur įsigyti“ (po registracijos). **Failas:** `assets/pharmacy.png`. **Santykis:** 16:9.

```
A pharmacist in a modern, bright pharmacy handing a white medicine carton with a crimson band across
the counter to a customer seen from behind. Shelves softly blurred, natural light, friendly and
professional, calm colours. Aspect ratio 16:9.
```

## 11. Dalinimosi paveikslėlis (Facebook / Telegram / Viber nuorodos peržiūra)
**Failas:** `assets/og.png`. **Santykis:** 1200×630.

```
The white prefilled injection pen and white carton with a crimson band from the hero shot, placed on
the right third of the frame on a pure white background, the left half completely empty for a title.
Soft shadow, premium studio light. Aspect ratio 1.91:1.
```

---

## Ko geriau negeneruoti

- Pieštuko su matoma adata ar kraujo.
- Svarstyklių, centimetrų juostų, „lieknėjimo“ kūnų.
- Gydytojų su stetoskopu „stock“ pozomis, žiūrinčių tiesiai į kamerą (atrodo pigiai).
- Neoninių, violetinių „AI“ gradientų.
