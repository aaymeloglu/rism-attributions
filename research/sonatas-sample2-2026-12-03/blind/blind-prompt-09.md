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

## Your batch file (batch_09.json)

```json
[
 {
  "item": "CPCWS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "3/4",
   "voice": "vl 1",
   "pae": "g''CgD4E{8DC'BA}/4''F{8EDC'B}/",
   "notes": "| C#5 e(g)  D5 e(g)  E5 q  D5 e  C#5 e  B4 e  A4 e | F#5 q  E5 e  D5 e  C#5 e  B4 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-3",
    "key_signature": "bB",
    "time_signature": "3/8",
    "voice": "A 2 solo",
    "pae": "'8.F6GAB/8''C'4B/{6AG}8F-/''8.D6C'BA/8G4F/E8-/",
    "notes": "| F4 e.  G4 s  A4 s  Bb4 s | C5 e  Bb4 q | A4 s  G4 s  F4 e  rest e | D5 e.  C5 s  Bb4 s  A4 s | G4 e  F4 q | E4 q  rest e |",
    "text": "Wie die Sonne Licht und Wonne"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "4-{'8AB}{''C'B}{AG}/4F''D{8C'B}{AG}/4F",
    "notes": "| rest q  A4 e  Bb4 e  C5 e  Bb4 e  A4 e  G4 e | F4 q  D5 q  C5 e  Bb4 e  A4 e  G4 e | F4 q |",
    "text": "Saltè quag giù o tur lu lu"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "qq''6CDr4E{8DC'BA}/''4F^'A^D{''8EDC'B}/{''6GtFGA}{8BGED}/{CD}2E/4.F^'A",
    "notes": "| C#5 s(g)  D5 s(g)  E5 q  D5 e  C#5 e  B4 e  A4 e | [F#5 A4 D4] q  E5 e  D5 e  C#5 e  B4 e | G#5 s  F#5 s  G#5 s  A5 s  B5 e  G#5 e  E5 e  D5 e | C#5 e  D5 e  E5 h | [F#5 A4] q. |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "S solo",
    "pae": "=13/4'A''CD/E8{DC}{'BA}/4''FED/C'B-/",
    "notes": "| rest x13 bars | A4 q  C#5 q  D5 q | E5 q  D5 e  C#5 e  B4 e  A4 e | F#5 q  E5 q  D5 q | C#5 q  B4 q  rest q |",
    "text": "Fleisch ist Fleisch und muß verderben"
   }
  }
 },
 {
  "item": "VGFRK",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bBE[A]",
   "time_signature": "c",
   "voice": "org",
   "pae": ",4.E6-,,G4AB/,C,,G4.A8A/4BG,C,,F/B",
   "notes": "| Eb3 q.  rest s  G2 s  Ab2 q  Bb2 q | C3 q  G2 q  Ab2 q.  Ab2 e | Bb2 q  G2 q  C3 q  F2 q | Bb2 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''2.F4G/AFBA/2.G4E/GEAG/",
    "notes": "| F#5 h.  G5 q | A5 q  F#5 q  B5 q  A5 q | G5 h.  E5 q | G5 q  E5 q  A5 q  G5 q |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "b",
    "pae": ",4.E6-,,G4bAB/,C,,G4.bA8A/4B,,G,C,,F/",
    "notes": "| Eb3 q.  rest s  G2 s  Ab2 q  Bb2 q | C3 q  G2 q  Ab2 q.  Ab2 e | Bb2 q  G2 q  C3 q  F2 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4F{6AGFE}4D'A/{'8F6DE}{8FG}{A,A}8-8A/",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A3 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4-''C-8.6CD/8'AA8.A6bBq8''D4C8-C/8.C6'G8GA",
    "notes": "| rest q  C5 q  rest q  C5 e.  D5 s | A4 e  A4 e  A4 e.  A#4 s  D5 e(g)  C5 q  rest e  C5 e | C5 e.  G4 s  G4 e  A4 e |",
    "text": "Who quits the lily's fleecy white"
   }
  }
 },
 {
  "item": "SXNMT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "6/8",
   "voice": "vl",
   "pae": "48--/=7/--/''AF/8qE{DCD}qE{DCD}/48FEGE/",
   "notes": "| rest q  rest e | rest x7 bars | rest q  rest e | A5 q  F#5 e | E5 e(g)  D5 e  C#5 e  D5 e  E5 e(g)  D5 e  C#5 e  D5 e | F#5 q  E5 e  G5 q  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "S solo",
    "pae": "=13/4-8-(-)''D'B/q6A8GFGq6A8GFG/4xG8A-",
    "notes": "| rest x13 bars | rest q  rest e  rest e  D5 e  B4 e | A4 s(g)  G4 e  F#4 e  G4 e  A4 s(g)  G4 e  F#4 e  G4 e | G#4 q  A4 e  rest e |",
    "text": "Chi vuol fare l'amore alla moda"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "48''AF/!q6E{8DCD}!f/48FE",
    "notes": "| A5 q  F#5 e | E5 s(g)  D5 e  C#5 e  D5 e  E5 s(g)  D5 e  C#5 e  D5 e | F#5 q  E5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6''F3GA}/4B-F-/D-gC{3'BA8.B}g''C{3'BA8.B}/",
    "notes": "| F5 s  G5 32nd  A5 32nd | Bb5 q  rest q  F5 q  rest q | D5 q  rest q  C5 e(g)  Bb4 32nd  A4 32nd  Bb4 e.  C5 e(g)  Bb4 32nd  A4 32nd  Bb4 e. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "4''E{8.6'AA}4AA/{6''F8.xD}q8D2E4E/(8{EAF})q8E4D+(8{DCD})q8E4(8{DCD})/",
    "notes": "| E5 q  A4 e.  A4 s  A4 q  A4 q | F#5 s  D#5 e.  D#5 e(g)  E5 h  E5 q | E5 e(3:2)  A5 e(3:2)  F#5 e(3:2)  E5 e(g)  D5 q~  D5 e(3:2)  C#5 e(3:2)  D5 e(3:2)  E5 e(g)  D5 e(3:2)  C#5 e(3:2)  D5 e(3:2) |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
