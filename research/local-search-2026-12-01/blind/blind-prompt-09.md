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
  "item": "PQPHS",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFCGD",
   "time_signature": "3/8",
   "voice": "S",
   "pae": "6-/=5/8--6-'B/8BGA/{6.B3G}8B6-B/{6.B''3C}'8.A6G/{''6.C'3A}8F6-F/",
   "notes": "| rest s | rest x5 bars | rest e  rest e  rest s  B4 s | B4 e  G#4 e  A4 e | B4 s.  G#4 32nd  B4 e  rest s  B4 s | B4 s.  C#5 32nd  A4 e.  G#4 s | C#5 s.  A4 32nd  F#4 e  rest s  F#4 s |",
   "text": "Se il ciel l'abbandona non spera più"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cor 1",
    "pae": "'{866DAG}{8FA}{AAAA}/{A6AA}{8A6FG}{8AFAA}/",
    "notes": "| D4 e  A4 s  G4 s  F#4 e  A4 e  A4 e  A4 e  A4 e  A4 e | A4 e  A4 s  A4 s  A4 e  F#4 s  G4 s  A4 e  F#4 e  A4 e  A4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "Coro, vl (2), vla",
    "pae": "=1/4--''D//:D'B''C/D'B''D/D'AG/2A''4D/D'B''C/D'B''D/",
    "notes": "| rest | rest q  rest q  D5 q | D5 q  B4 q  C5 q | D5 q  B4 q  D5 q | D5 q  A4 q  G4 q | A4 h  D5 q | D5 q  B4 q  C5 q | D5 q  B4 q  D5 q |",
    "text": "Mein Vater ist tüchtig auf den bin ich stolz"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "''6B/{8BGA}/{6.B3G8B}6-B/{6.B'''3C}{''8AG}/{'''6.C''3A8F}",
    "notes": "| Bb5 s | Bb5 e  G5 e  Ab5 e | Bb5 s.  G5 32nd  Bb5 e  rest s  Bb5 s | Bb5 s.  C6 32nd  Ab5 e  G5 e | C6 s.  Ab5 32nd  F5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "C",
    "pae": "0-1-'2D4DD2GG4EFGE2G1G/",
    "notes": "| rest long  rest w  D4 h  D4 q  D4 q  G4 h  G4 h  E4 q  F4 q  G4 q  E4 q  G4 h  G4 w |",
    "text": "Gaudent in caelis animae sanctorum"
   }
  }
 },
 {
  "item": "JDPTG",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "S",
   "pae": "=10/2-4.'A8''C/8.6'BABA4BA/4.''D8'B''EC'BA/''E'E",
   "notes": "| rest x10 bars | rest h  A4 q.  C#5 e | B4 e.  A4 s  B4 e.  A4 s  B4 q  A4 q | D5 q.  B4 e  E5 e  C#5 e  B4 e  A4 e | E5 e  E4 e |",
   "text": "Ha un gusto da stordire"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=3//4''FC8-C/4'AG{8FA}/{GF}{GF}{GF}/4BA-/",
    "notes": "| rest x3 bars | F5 q  C5 q  rest e  C5 e | A4 q  G4 q  F4 e  A4 e | G4 e  F4 e  G4 e  F4 e  G4 e  F4 e | Bb4 q  A4 q  rest q |",
    "text": "Himmel und Erde sind voll seiner Güte"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "''4FC8.-6C/'q8B4AtG{8FA}/{GFGFGF}/4B",
    "notes": "| F5 q  C5 q  rest e.  C5 s | Bb4 e(g)  A4 q  G4 q  F4 e  A4 e | G4 e  F4 e  G4 e  F4 e  G4 e  F4 e | Bb4 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "''=4/4FC8-8C/4'AG{8FA}/{GF}{GF}{GF}/4BA4-/",
    "notes": "| rest x4 bars | F5 q  C5 q  rest e  C5 e | A4 q  G4 q  F4 e  A4 e | G4 e  F4 e  G4 e  F4 e  G4 e  F4 e | Bb4 q  A4 q  rest q |",
    "text": "Himmel und Erde sind voll seiner Güte"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''G+{6GDGB}qB{8.A6GqB8.A6G}/4AtG4.'''C8''A/6.B",
    "notes": "| G5 q~  G5 s  D5 s  G5 s  B5 s  B5 s(g)  A5 e.  G5 s  B5 s(g)  A5 e.  G5 s | A5 q  G5 q  C6 q.  A5 e | B5 s. |"
   }
  }
 },
 {
  "item": "ZBWVK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 2",
   "pae": "6'{FAFA}{FAFA}{FAFA}{FAFA}/{FAFA}{FAFA}{GAGA}{GAGA}/",
   "notes": "| F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s | F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  G4 s  A4 s  G4 s  A4 s  G4 s  A4 s  G4 s  A4 s |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "{6,GBGB}{GBGB}/{GBGB}{GBGB}/{GBGB}{GBGB}/{GBGB}{GBGB}/{ABAB}{ABAB}/",
    "notes": "| G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s | G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s | G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s | G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s  G3 s  Bb3 s | Ab3 s  Bb3 s  Ab3 s  Bb3 s  Ab3 s  Bb3 s  Ab3 s  Bb3 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "{6CECECE}{6CECECE}/{6CECECE}{6CECECE}/{6DEDEDE}{6DEDEDE}/",
    "notes": "| C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s | C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s  C#4 s  E4 s | D4 s  E4 s  D4 s  E4 s  D4 s  E4 s  D4 s  E4 s  D4 s  E4 s  D4 s  E4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEADGC",
    "time_signature": "2/4",
    "voice": "pf primo",
    "pae": "'{8E6.E3E}8{EE}/2E/{8E6.E3E}8{EE}/2E/5{nDFDFDFDF}{DFDFDFDF}{DFDFDFDF}{EFEFEFEF}/2(F)/",
    "notes": "| Eb4 e  Eb4 s.  Eb4 32nd  Eb4 e  Eb4 e | Eb4 h | Eb4 e  Eb4 s.  Eb4 32nd  Eb4 e  Eb4 e | Eb4 h | D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  D4 64th  F4 64th  Eb4 64th  F4 64th  Eb4 64th  F4 64th  Eb4 64th  F4 64th  Eb4 64th  F4 64th | F4 h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 2",
    "pae": "$xFC !{6FAFA}!fff/!{6FAFA}!f !{6GAGA}!f/",
    "notes": "| F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s | F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  F#4 s  A4 s  G4 s  A4 s  G4 s  A4 s  G4 s  A4 s  G4 s  A4 s |"
   }
  }
 },
 {
  "item": "KFVTZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "'4BF''E+{3EFDECD'B''C}/'4AF''F+{3FGEFDECD}/6D",
   "notes": "| Bb4 q  F4 q  Eb5 q~  Eb5 32nd  F5 32nd  D5 32nd  Eb5 32nd  C5 32nd  D5 32nd  Bb4 32nd  C5 32nd | A4 q  F4 q  F5 q~  F5 32nd  G5 32nd  Eb5 32nd  F5 32nd  D5 32nd  Eb5 32nd  C5 32nd  D5 32nd | D5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4'BF''E+3{EFDE}{CD'B''C}/4'AF''F+3{FGEF}{DECD}/'B",
    "notes": "| Bb4 q  F4 q  Eb5 q~  Eb5 32nd  F5 32nd  D5 32nd  Eb5 32nd  C5 32nd  D5 32nd  Bb4 32nd  C5 32nd | A4 q  F4 q  F5 q~  F5 32nd  G5 32nd  Eb5 32nd  F5 32nd  D5 32nd  Eb5 32nd  C5 32nd  D5 32nd | Bb4 32nd |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "fag",
    "pae": "=7/2-4-8-,3{BGAF}/8{EE8.E6G}8qG{FE}-3{BGAF}/8{EE}6{EGGB}8qB{AG}-",
    "notes": "| rest x7 bars | rest h  rest q  rest e  Bb3 32nd  G3 32nd  Ab3 32nd  F3 32nd | Eb3 e  Eb3 e  Eb3 e.  G3 s  G3 e(g)  F3 e  Eb3 e  rest e  Bb3 32nd  G3 32nd  Ab3 32nd  F3 32nd | Eb3 e  Eb3 e  Eb3 s  G3 s  G3 s  Bb3 s  Bb3 e(g)  Ab3 e  G3 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.G6-A{8.F6F}{8.G6G}/4.E6-F{8.D6D}{8.E6E}/4.C6-D{'8.B6G}{''8.G6C}/2F",
    "notes": "| G5 q.  rest s  A5 s  F5 e.  F5 s  G5 e.  G5 s | E5 q.  rest s  F5 s  D5 e.  D5 s  E5 e.  E5 s | C5 q.  rest s  D5 s  B4 e.  G4 s  G5 e.  C5 s | F5 h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''8F6-D}{8E6-C}{8D'6DE}8{FD}/{''8A6BA}8{GF}{E,6AB}{'8C,A}/",
    "notes": "| F#5 e  rest s  D5 s  E5 e  rest s  C#5 s  D5 e  D4 s  E4 s  F#4 e  D4 e | A5 e  B5 s  A5 s  G5 e  F#5 e  E5 e  A3 s  B3 s  C#4 e  A3 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
