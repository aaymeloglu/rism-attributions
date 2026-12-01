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

## Your batch file (batch_10.json)

```json
[
 {
  "item": "ZXCFX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "4''A+{6AEA'''C}q8'''C{8.''B6A8.B6A}/4BA4.'''D8''B/6.38{'''C''AA}{BGGt}{6AFFC}8{xDA}/{6GF8E}4-",
   "notes": "| A5 q~  A5 s  E5 s  A5 s  C#6 s  C#6 e(g)  B5 e.  A5 s  B5 e.  A5 s | B5 q  A5 q  D6 q.  B5 e | C#6 s.  A5 32nd  A5 e  B5 s.  G#5 32nd  G#5 e  A5 s  F#5 s  F#5 s  C#5 s  D#5 e  A5 e | G#5 s  F#5 s  E5 e  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8''GDGB}{6AGFE}{8D'''D}/{8''GDGB}{6AGFE}{8D'''D}/",
    "notes": "| G5 e  D5 e  G5 e  B5 e  A5 s  G5 s  F#5 s  E5 s  D5 e  D6 e | G5 e  D5 e  G5 e  B5 e  A5 s  G5 s  F#5 s  E5 s  D5 e  D6 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.G6-A{8.F6F}{8.G6G}/4.E6-F{8.D6D}{8.E6E}/4.C6-D{'8.B6G}{''8.G6C}/2F",
    "notes": "| G5 q.  rest s  A5 s  F5 e.  F5 s  G5 e.  G5 s | E5 q.  rest s  F5 s  D5 e.  D5 s  E5 e.  E5 s | C5 q.  rest s  D5 s  B4 e.  G4 s  G5 e.  C5 s | F5 h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''G+{6GDGB}qB{8.A6GqB8.A6G}/4AtG4.'''C8''A/6.B",
    "notes": "| G5 q~  G5 s  D5 s  G5 s  B5 s  B5 s(g)  A5 e.  G5 s  B5 s(g)  A5 e.  G5 s | A5 q  G5 q  C6 q.  A5 e | B5 s. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4D8-{6DC}{8D,A'DF}/4D8-{6DC}{8D,A'DF}/4E8-{6ED}{8E,A'EG}/4E8-",
    "notes": "| D4 q  rest e  D4 s  C#4 s  D4 e  A3 e  D4 e  F#4 e | D4 q  rest e  D4 s  C#4 s  D4 e  A3 e  D4 e  F#4 e | E4 q  rest e  E4 s  D4 s  E4 e  A3 e  E4 e  G4 e | E4 q  rest e |"
   }
  }
 },
 {
  "item": "KKRPS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''2.F4G/AFBA/2.G4E/GEAG/",
   "notes": "| F#5 h.  G5 q | A5 q  F#5 q  B5 q  A5 q | G5 h.  E5 q | G5 q  E5 q  A5 q  G5 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "S solo",
    "pae": "4-/=3/2-'8.6B''C/4.8D'B''ED/4C--'8A''C/'{BG}{B''D}{xC'A}{''CE}/2D-/",
    "notes": "| rest q | rest x3 bars | rest h  B4 e.  C5 s | D5 q.  B4 e  E5 q.  D5 e | C5 q  rest q  rest q  A4 e  C5 e | B4 e  G4 e  B4 e  D5 e  C#5 e  A4 e  C#5 e  E5 e | D5 h  rest h |",
    "text": "Wer zum Opfer Blut und Schweiß seinem Vaterlande zollt"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''2.F4G/AFBA/2.G4E/GEAG/",
    "notes": "| F#5 h.  G5 q | A5 q  F#5 q  B5 q  A5 q | G5 h.  E5 q | G5 q  E5 q  A5 q  G5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl princ",
    "pae": "8-''D4A+{8A6GF}{8ED}/{xCD}4E+{8E'A}{''D6EF}/{8GEAG}{FD}F-/",
    "notes": "| rest e  D5 e  A5 q~  A5 e  G5 s  F5 s  E5 e  D5 e | Db5 e  D5 e  E5 q~  E5 e  A4 e  D5 e  E5 s  F5 s | G5 e  E5 e  A5 e  G5 e  F5 e  D5 e  F5 e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8-''D4A+{8A6GF}8{ED}/x{CD}4E+8{E'A}{''D6EF}/8{GEAG}{FD}F-/",
    "notes": "| rest e  D5 e  A5 q~  A5 e  G5 s  F5 s  E5 e  D5 e | C5 e  D5 e  E5 q~  E5 e  A4 e  D5 e  E5 s  F5 s | G5 e  E5 e  A5 e  G5 e  F5 e  D5 e  F5 e  rest e |"
   }
  }
 },
 {
  "item": "NQKRS",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "B",
   "pae": "8,EFGABAGF/GFED4E,,B/",
   "notes": "| Eb3 e  F3 e  G3 e  Ab3 e  Bb3 e  Ab3 e  G3 e  F3 e | G3 e  F3 e  Eb3 e  D3 e  Eb3 q  Bb2 q |",
   "text": "O che incendio"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "i",
    "pae": "{'8GAG}/4F8G4A8B/{GAB}''4.C/q8D{C'BA}qB{AGF}/4G8D",
    "notes": "| G4 e  A4 e  G4 e | F#4 q  G4 e  A4 q  B4 e | G4 e  A4 e  B4 e  C5 q. | D5 e(g)  C5 e  B4 e  A4 e  B4 e(g)  A4 e  G4 e  F#4 e | G4 q  D4 e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "C1",
    "pae": "''4D6DC'BABAGxF4G''6DC'BA8G/",
    "notes": "| D5 q  D5 s  C5 s  B4 s  A4 s  B4 s  A4 s  G4 s  F#4 s  G4 q  D5 s  C5 s  B4 s  A4 s  G4 e |",
    "text": "Deus"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'E,B'CD}{EFGA}{BAGF}{GFED}/{E,B'CD}{EFGA}{BAGF}{GFED}/",
    "notes": "| Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s | Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'E,B'CD}{EFGA}{BAGF}{GFED}/{E,B'CD}{EFGA}{BAGF}{GFED}/{E,B'CD}{EFGA}{BAGF}{GFED}/",
    "notes": "| Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s | Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s | Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s |"
   }
  }
 },
 {
  "item": "LWJKL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "cl",
   "pae": "=21/2''EnEt/FxFt/1G/2AnAt/4B{8.B6B}4GE/'B{8.''F6F}4FF/E-2-/",
   "notes": "| rest x21 bars | Eb5 h  E5 h | F5 h  Gb5 h | G5 w | Ab5 h  A5 h | Bb5 q  Bb5 e.  Bb5 s  G5 q  Eb5 q | Bb4 q  F5 e.  F5 s  F5 q  F5 q | Eb5 q  rest q  rest h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "'4A/xAB''nC/CDxD/E",
    "notes": "| A4 q | A#4 q  B4 q  C5 q | C#5 q  D5 q  D#5 q | E5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "cl",
    "pae": "=56/2''EnEt/FxFt/1Gt/2AtnAt/4B{8.B6B}4GE/'B{8.''F6F}4GG/2''EnEt/",
    "notes": "| rest x56 bars | Eb5 h  E5 h | F5 h  Gb5 h | G5 w | Ab5 h  A5 h | Bb5 q  Bb5 e.  Bb5 s  G5 q  Eb5 q | Bb4 q  F5 e.  F5 s  G5 q  G5 q | Eb5 h  E5 h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "''GbAnA/bBnB'''C/xCD''B/G--/",
    "notes": "| G5 q  G#5 q  A5 q | A#5 q  B5 q  C6 q | C#6 q  D6 q  B5 q | G5 q  rest q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "pf",
    "pae": "1''C/bD/nD/bE/nE/F/xF/G/",
    "notes": "| C5 w | C#5 w | D5 w | D#5 w | E5 w | F5 w | F#5 w | G5 w |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
