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

## Your batch file (batch_06.json)

```json
[
 {
  "item": "GLGHV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''2FE/2.F4G/{8AEFnG}4GF/{8nGFCD}",
   "notes": "| F#5 h  E5 h | F#5 h.  G#5 q | A5 e  E5 e  F#5 e  G5 e  G5 q  F#5 q | G5 e  F#5 e  C#5 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "S",
    "pae": "=3/2-'4B8BB/4A8FFGF{GA}/4B{8FG}4.bA8A/4GGB8BB/4A8FFA",
    "notes": "| rest x3 bars | rest h  Bb4 q  Bb4 e  Bb4 e | A4 q  F4 e  F4 e  G4 e  F4 e  G4 e  A4 e | Bb4 q  F4 e  G4 e  Ab4 q.  Ab4 e | G4 q  G4 q  Bb4 q  Bb4 e  Bb4 e | A4 q  F4 e  F4 e  A4 e |",
    "text": "Viele so unter der Erden schlafen"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{,3AB'C}/4D8.-{,3AB'C}4D8.-{,AB'C}/{8D6DC}{8DE}{FGAB}/4.C",
    "notes": "| A3 32nd  B3 32nd  C#4 32nd | D4 q  rest e.  A3 32nd  B3 32nd  C#4 32nd  D4 q  rest e.  A3 e.  B3 e.  C#4 e. | D4 e  D4 s  C#4 s  D4 e  E4 e  F#4 e  G4 e  A4 e  B4 e | C#4 q. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "A",
    "pae": "1'A/A/B/2AB/2A4GF/1G/A/",
    "notes": "| A4 w | A4 w | Bb4 w | A4 h  Bb4 h | A4 h  G4 q  F4 q | G4 w | A4 w |",
    "text": "Ojos claros y serenos"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "6{''EFEF}{EFEF}{EDED}{EDED}/{FGFG}{FGFG}{FEFE}{FEFE}/{GAGA}{GAGA}{GAGA}{GAGA}/",
    "notes": "| E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s | F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s | G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s |"
   }
  }
 },
 {
  "item": "DBLXX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "i",
   "pae": "{''8.D6E8FD}{8.G6G8.F6E}/4D{8CD}4E{8.D6E}/",
   "notes": "| D5 e.  Eb5 s  F5 e  D5 e  G5 e.  G5 s  F5 e.  Eb5 s | D5 q  C5 e  D5 e  Eb5 q  D5 e.  Eb5 s |"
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
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "6''G/4.G3-{GFE4}D8{C6'BA}/{8BG}{''8.G6G}{8G6AB}4xF/",
    "notes": "| G5 s | G5 q.  rest 32nd  G5 32nd  F5 32nd  Eb5 32nd  D5 q  C5 e  Bb4 s  A4 s | Bb4 e  G4 e  G5 e.  G5 s  G5 e  A5 s  Bb5 s  Gb5 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "org",
    "pae": "''4C{'6BAGF}{''8DC}4-/C{'6BAGF}{8nEF}4-/",
    "notes": "| C5 q  Bb4 s  Ab4 s  G4 s  F4 s  Db5 e  C5 e  rest q | C5 q  Bb4 s  Ab4 s  G4 s  F4 s  E4 e  F4 e  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{''8.D6bE8FD}{8.G6G8.F6bE}/4D{8.C6D}4bE{8.D6bE}/",
    "notes": "| D5 e.  Eb5 s  F5 e  D5 e  G5 e.  G5 s  F5 e.  Eb5 s | D5 q  C5 e.  D5 s  Eb5 q  D5 e.  Eb5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
