# Blind incipit comparison

Each item in your batch file gives one **anonymous** musical opening (an "incipit", the first few bars of a movement, aria or part as catalogued in RISM) and up to four lettered **candidates**. For every candidate, decide whether it is the **same music** as the anonymous opening.

Any number of candidates may be the same music, including none. Several candidates may begin alike: many were chosen *because* they start the same way. Decide by what follows the opening figure.

Each opening is given three ways:
- `pae` is the original Plaine & Easie code.
- `notes` is a bar-by-bar reading of the sounding pitches and durations, decoded by the Verovio music engine.
  - Durations are w, h, q, e, s, 32nd and 64th, with a dot for a dotted note.
  - `(3:2)` marks a note inside a tuplet (three in the time of two).
  - `~` is a tie into the next note, `(g)` a grace note, and `[ ]` a chord.
- clef, key signature, time signature, voice and, for vocal music, the sung text.

Trust `notes` for pitch and rhythm, and use `pae` only to resolve doubts. Enharmonic spelling (G# vs Ab) is a guess and does not matter. A copy's key signature or metre may be miscatalogued, so weigh the notes over the signatures.

**same**: the melodic line agrees in pitch and rhythm beyond the opening figure, for most of the shorter of the two openings. Allow for:
- transposition to another key, octave or clef;
- copying differences: ornaments and grace notes, a tie versus a repeated note, a written-out versus an abbreviated figure, or one or two differing notes;
- one opening starting a few beats later than the other, such as a part entering after rests;
- different parts of the same texture, but only if they clearly move together.

For vocal items, a matching text supports "same", but the music must still agree. The same text set to different music is **different**.

**different**: the two share only a generic figure, such as a scale, an arpeggio, repeated notes, a fanfare or a cadence formula. Also different: they agree for a few notes and then diverge, or the rhythm disagrees.

**unsure**: genuinely undecidable from what is given, for example because one opening is too short to go beyond the shared figure.

Rules:
- Work only from the batch file. Do not use web search or any other tool to look anything up, and do not read any other file.
- Judge each candidate on its own evidence. Write down the pitches you compare before you decide.

Write your answers as a JSON array to the answers file you are given, one object per item. The example below is invented, not taken from any batch:

```json
[{"item": "QXZTB",
  "candidates": {
    "A": {"verdict": "different", "reason": "shares the rising triad C E G, then goes up to C where the anonymous line falls to F"},
    "B": {"verdict": "same", "notes_agreeing": 12, "reason": "C E G | F D B | C ... same pitches and rhythm a tone higher; one passing note differs"},
    "C": {"verdict": "unsure", "reason": "only four notes encoded; they agree"},
    "D": {"verdict": "different", "reason": "3/4 dotted rhythm against even eighths; contour differs from note 2"}
  }}]
```

`notes_agreeing` is required for "same". It is your count of notes that agree in pitch and rhythm.

## Your batch file (batch_05.json)

```json
[
 {
  "item": "HSKCV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "vl 1",
   "pae": "''4CgCDC/2E{8FC}/gC'4BA-/{8''DBAGFE}/'''4.C",
   "notes": "| C5 q  C5 e(g)  D5 q  C5 q | E5 h  F5 e  C5 e | C5 e(g)  Bb4 q  A4 q  rest q | D5 e  Bb5 e  A5 e  G5 e  F5 e  E5 e | C6 q. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl1 conc",
    "pae": "{8''G6FbE}{DC'BA}{GAB''C}{DExFG}/{8xFD}6-{GnFG}{bEDC'B}{8A''F}/{D,B}",
    "notes": "| G5 e  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  A4 s  Bb4 s  C5 s  D5 s  Eb5 s  Gb5 s  G5 s | Gb5 e  D5 e  rest s  G5 s  F5 s  G5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 e  F5 e | D5 e  Bb3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "=4/4BB/''C'B/''D8{E'B}/{8.B6A}8G-/",
    "notes": "| rest x4 bars | Bb4 q  Bb4 q | C5 q  Bb4 q | D5 q  Eb5 e  Bb4 e | Bb4 e.  Ab4 s  G4 e  rest e |",
    "text": "Trostlos fließen meine Tränen"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "gAr2''A8{GF}/{EFC'A}4F/''gE8'''{DC''BG}4E/i/'gA2''A8{GF}/",
    "notes": "| A4 e(g)  A5 h  G5 e  F5 e | E5 e  F5 e  C5 e  A4 e  F4 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | A4 e(g)  A5 h  G5 e  F5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "S solo",
    "pae": "=7/4--{8GB}/2Bq6B{8A6GA}/4AG{8B''D}/2Dq6D{8C6'B''C}/4C'B{8D'B}/2B4A/A''C{8'B''D}/{8.D3ED}4C'B/BA",
    "notes": "| rest x7 bars | rest q  rest q  G4 e  B4 e | B4 h  B4 s(g)  A4 e  G4 s  A4 s | A4 q  G4 q  B4 e  D5 e | D5 h  D5 s(g)  C5 e  B4 s  C5 s | C5 q  B4 q  D4 e  B4 e | B4 h  A4 q | A4 q  C5 q  B4 e  D5 e | D5 e.  E5 32nd  D5 32nd  C5 q  B4 q | B4 q  A4 q |",
    "text": "Wir freuen uns Herr Jesu Christ"
   }
  }
 },
 {
  "item": "QNCQS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "4.''G8B{8AGFG}/4ED8-{DE'B}/4''DC8-",
   "notes": "| G5 q.  B5 e  A5 e  G5 e  F#5 e  G5 e | E5 q  D5 q  rest e  D5 e  E5 e  B4 e | D5 q  C5 q  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "qq6'B''Dr4.G8B{AGFG}/q8F4ED8-qq3EDxCr{8DE'B}/4''DC",
    "notes": "| B4 s(g)  D5 s(g)  G5 q.  B5 e  A5 e  G5 e  F#5 e  G5 e | F#5 e(g)  E5 q  D5 q  rest e  E5 32nd(g)  D5 32nd(g)  C#5 32nd(g)  D5 e  E5 e  B4 e | D5 q  C5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "2''E6{EGFE}{DC'BA}/2G6{G''EDC}{'BAGF}/2E-/",
    "notes": "| Eb5 h  Eb5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  Ab4 s | G4 h  G4 s  Eb5 s  D5 s  C5 s  Bb4 s  Ab4 s  G4 s  F4 s | Eb4 h  rest h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "8-'AAA''4DE/8.F6E8DF4ED/{8.C3DE}",
    "notes": "| rest e  A4 e  A4 e  A4 e  D5 q  E5 q | F#5 e.  E5 s  D5 e  F#5 e  E5 q  D5 q | C#5 e.  D5 32nd  E5 32nd |",
    "text": "In convertendo, Dominus captivitatem Sion"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "S",
    "pae": "8-B''D6C'B8.A6A4B/8GA4xFG8GG/8A6AA8A6AA8.A6A4A/8B''C'B''C'B6BB8BB/B6BB4''C'A8.'B6B/8BB''CC4'AB/2-4-B/",
    "notes": "| rest e  Bb4 e  D5 e  C5 s  Bb4 s  A4 e.  A4 s  Bb4 q | G4 e  A4 e  Gb4 q  G4 q  G4 e  G4 e | A4 e  A4 s  A4 s  A4 e  A4 s  A4 s  A4 e.  A4 s  A4 q | Bb4 e  C5 e  Bb4 e  C5 e  Bb4 e  Bb4 s  Bb4 s  Bb4 e  Bb4 e | Bb4 e  Bb4 s  Bb4 s  C5 q  A4 q  Bb4 e.  Bb4 s | Bb4 e  Bb4 e  C5 e  C5 e  A4 q  Bb4 q | rest h  rest q  Bb4 q |",
    "text": "In exitu Israel, de Aegypto domus Jacob"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
