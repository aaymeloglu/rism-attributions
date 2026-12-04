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

## Your batch file (batch_04.json)

```json
[
 {
  "item": "NLLRZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3",
   "voice": "vl 1",
   "pae": "8-{''6ED8E}/8-{6FE8F}/8-{6DC8D}/",
   "notes": "| rest e  E5 s  D5 s  E5 e | rest e  F5 s  E5 s  F5 e | rest e  D5 s  C5 s  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "3/2",
    "voice": "C",
    "pae": "0-'4BAB''C'B''C'AGAB/",
    "notes": "| rest long  B4 q  A4 q  B4 q  C5 q  B4 q  C5 q  A4 q  G4 q  A4 q  B4 q |",
    "text": "Domine"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "''8-{6FE8F}/-{6GF8G}/-{6ED8E}/-{6FE8F}/-{6DC8D}/",
    "notes": "| rest e  F#5 s  E5 s  F#5 e | rest e  G5 s  F#5 s  G5 e | rest e  E5 s  D5 s  E5 e | rest e  F#5 s  E5 s  F#5 e | rest e  D5 s  C#5 s  D5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "{8'AAA}/{6A''C'BA8''E}/{DC'B}/{6A''C'BA8''E}/",
    "notes": "| A4 e  A4 e  A4 e | A4 s  C#5 s  B4 s  A4 s  E5 e | D5 e  C#5 e  B4 e | A4 s  C#5 s  B4 s  A4 s  E5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "S",
    "pae": "0--9-1.''C21'BAB''C'B21''C'AGA",
    "notes": "| rest long  rest long  rest breve  C5 w.  B4 h  A4 w  B4 h  C5 w  B4 h  C5 h  A4 w  G4 h  A4 w |"
   }
  }
 },
 {
  "item": "PFMGR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "vl",
   "pae": "//:=4/8-E-E-E/{DEFG}4F/E-''E/{6'B''DGB}4B8'''C-://",
   "notes": "| rest | rest x4 bars | rest e  E4 e  rest e  E4 e  rest e  E4 e | D4 e  E4 e  F4 e  G4 e  F4 q | E4 q  rest q  E5 q | B4 s  D5 s  G5 s  B5 s  B5 q  C6 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "3/1",
    "voice": "S",
    "pae": "9''C1C/1.C2'B''CD/9E1D/9C1-/",
    "notes": "| C#5 breve  C#5 w | C#5 w.  B4 h  C#5 h  D5 h | E5 breve  D5 w | C#5 breve  rest w |",
    "text": "Et in spiritum, sanctum Dominum"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "2''E4.G8G/2.'''C8.{''E6E}/48.6E{EE}E{EE}/4E2E4-/",
    "notes": "| E5 h  G5 q.  G5 e | C6 h.  E5 e.  E5 s | E5 q  E5 e.  E5 s  E5 q  E5 e.  E5 s | E5 q  E5 h  rest q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4-8'BB4BA/4.B8''C4.D8C/2'B-/",
    "notes": "| rest q  B4 e  B4 e  B4 q  A4 q | B4 q.  C5 e  D5 q.  C5 e | B4 h  rest h |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=3/4--'8AA/4.A8G{AB}/{''C'B}4A",
    "notes": "| rest x3 bars | rest q  rest q  A4 e  A4 e | A4 q.  G4 e  A4 e  Bb4 e | C5 e  Bb4 e  A4 q |",
    "text": "Kyrie eleison Christe eleison Kyrie eleison Christe audi nos"
   }
  }
 },
 {
  "item": "TRTKH",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "pf primo",
   "pae": "''2G4F/2E4-/2F4E/2D4-/-'''ED/C''BA/GAF/2E4D/",
   "notes": "| G5 h  F5 q | E5 h  rest q | F5 h  E5 q | D5 h  rest q | rest q  E6 q  D6 q | C6 q  B5 q  A5 q | G5 q  A5 q  F5 q | E5 h  D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''2C'4B''D/'nE''4.C{'8BAG}/{AG}4F2''G/4FA'nB''G/",
    "notes": "| C5 h  Bb4 q  Db5 q | E4 q  C5 q.  Bb4 e  Ab4 e  G4 e | Ab4 e  G4 e  F4 q  G5 h | F5 q  Ab5 q  B4 q  G5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "8''{E6FG}{AB'''CD}/8{FE}6{ED8C}/8{'''ED}6{DC8''B}/8{A'''C''A}//:8'E/{''C'B}{A6GA}/8{GF}8.{''G6F}/8{FE}6{DC8'B}/",
    "notes": "| E5 e  F#5 s  G#5 s  A5 s  B5 s  C#6 s  D6 s | F#6 e  E6 e  E6 s  D6 s  C#6 e | E6 e  D6 e  D6 s  C#6 s  B5 e | A5 e  C#6 e  A5 e | E4 e | C#5 e  B4 e  A4 e  G#4 s  A4 s | G#4 e  F#4 e  G#5 e.  F#5 s | F#5 e  E5 e  D5 s  C#5 s  B4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf primo",
    "pae": "4''CEC/AG-/8-{'''D''BAGF}/4FE-/",
    "notes": "| C5 q  E5 q  C5 q | A5 q  G5 q  rest q | rest e  D6 e  B5 e  A5 e  G5 e  F5 e | F5 q  E5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "8''{E6FG}{AB'''CD}/8{FE}6{ED8C}/8{'''ED}6{DC8''B}/8{A'''C''A}//:8'E/{''C'B}{6AG8A}/8{GF}8.{''G6F}/8{FE}6{DC8'B}/",
    "notes": "| E5 e  F#5 s  G#5 s  A5 s  B5 s  C#6 s  D6 s | F#6 e  E6 e  E6 s  D6 s  C#6 e | E6 e  D6 e  D6 s  C#6 s  B5 e | A5 e  C#6 e  A5 e | E4 e | C#5 e  B4 e  A4 s  G#4 s  A4 e | G#4 e  F#4 e  G#5 e.  F#5 s | F#5 e  E5 e  D5 s  C#5 s  B4 e |"
   }
  }
 },
 {
  "item": "XPXJR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "''4E6-{6EDC}{'8B''C'8.B6A}/4A8-{''6E'B}{''8C'A}8-{''6E'B}/''8C4E8D4(E)4-/",
   "notes": "| E5 q  rest s  E5 s  D5 s  C5 s  B4 e  C5 e  B4 e.  A4 s | A4 q  rest e  E5 s  B4 s  C5 e  A4 e  rest e  E5 s  B4 s | C5 e  E5 q  D5 e  E5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4F6-{FED}{8CD}{8.C6C}/'4B-{''6FC}{8D'B}-{''6FC}/8D4F8E4F-/",
    "notes": "| F#5 q  rest s  F#5 s  E5 s  D5 s  C#5 e  D5 e  C#5 e.  C#5 s | B4 q  rest q  F#5 s  C#5 s  D5 e  B4 e  rest e  F#5 s  C#5 s | D5 e  F#5 q  E5 e  F#5 q  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'G{6AB}{8''CD8.6'B''C}/{8C6GFEDC'B}{8A6''AGFEDC}/'{8B6''C'B}4AG-/",
    "notes": "| G4 q.  A4 s  B4 s  C5 e  D5 e  B4 e.  C5 s | C5 e  G5 s  F5 s  E5 s  D5 s  C5 s  B4 s  A4 e  A5 s  G5 s  F5 s  E5 s  D5 s  C5 s | B4 e  C5 s  B4 s  A4 q  G4 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "6-''CEG'''C''CB'B''A'A''G'G''F'F''E'E/6-''FEFEFGAgA8G6FEgG8F6ED/-CEG",
    "notes": "| rest s  C5 s  E5 s  G5 s  C6 s  C5 s  B5 s  B4 s  A5 s  A4 s  G5 s  G4 s  F5 s  F4 s  E5 s  E4 s | rest s  F5 s  E5 s  F5 s  E5 s  F5 s  G5 s  A5 s  A5 e(g)  G5 e  F5 s  E5 s  G5 e(g)  F5 e  E5 s  D5 s | rest s  C5 s  E5 s  G5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''2.G6qA8{G6FE}/2.D6qF8{E6DC}/'2.B''6qD8{C'6BA}/8.6{GF}4G-",
    "notes": "| G5 h.  A5 s(g)  G5 e  F#5 s  E5 s | D5 h.  F#5 s(g)  E5 e  D5 s  C5 s | B4 h.  D5 s(g)  C5 e  B4 s  A4 s | G4 e.  F#4 s  G4 q  rest q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
