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

## Your batch file (batch_02.json)

```json
[
 {
  "item": "CFGRD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "i",
   "pae": "''8D/4G8Dq8E{DC'B}/4.A4A''8C/'{B''ED}{C'BA}/",
   "notes": "| D5 e | G5 q  D5 e  E5 e(g)  D5 e  C5 e  B4 e | A4 q.  A4 q  C5 e | B4 e  E5 e  D5 e  C5 e  B4 e  A4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl",
    "pae": "8--''G4F8E/4D'8A''4D8E/4F8E{GFE}/{DCD}4G8F/4E",
    "notes": "| rest e  rest e  G5 e  F#5 q  E5 e | D5 q  A4 e  D5 q  E5 e | F#5 q  E5 e  G5 e  F#5 e  E5 e | D5 e  C#5 e  D5 e  G5 q  F#5 e | E5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "vl 2",
    "pae": "$xFCG {8CEE}{,B'EE}/{8CEE}{,B'EE}/{,B'EE}{,B'CD}/!{8CEE}!f/{8CEE}{,B'EE}/",
    "notes": "| C#4 e  E4 e  E4 e  B3 e  E4 e  E4 e | C#4 e  E4 e  E4 e  B3 e  E4 e  E4 e | B3 e  E4 e  E4 e  B3 e  C#4 e  D4 e | C#4 e  E4 e  E4 e  C#4 e  E4 e  E4 e | C#4 e  E4 e  E4 e  B3 e  E4 e  E4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "''8C/4F8C{C'B}A/4.G4G8B/{A''D}C{'BA}G/4.F",
    "notes": "| C5 e | F5 q  C5 e  C5 e  Bb4 e  A4 e | G4 q.  G4 q  Bb4 e | A4 e  D5 e  C5 e  Bb4 e  A4 e  G4 e | F4 q. |",
    "text": "Toujours de tes rigueurs"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4-8-4-8'''D^''D/4'''D^''D8'''D''^D4'''D^''D8'''D''^D/{8'''D^''D'''C''B}A-B^'B/4''B^'B8''B'^B4''B^'B8''B^'B/{''BAG}8F--/",
    "notes": "| rest q  rest e  rest q  [D6 D5] e | [D6 D5] q  D6 e  D5 e  [D6 D5] q  D6 e  D5 e | [D6 D5] e  C#6 e  B5 e  A5 e  rest e  [B5 B4] e | [B5 B4] q  B5 e  B4 e  [B5 B4] q  [B5 B4] e | B5 e  A5 e  G5 e  F#5 e  rest e  rest e |"
   }
  }
 },
 {
  "item": "GBXVQ",
  "anonymous": {
   "clef": "C-3",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "A",
   "pae": "=7/2-4-8-'3{BG}{AF}/8EE8.E6Gq8FFE-3{BG}{AF}/",
   "notes": "| rest x7 bars | rest h  rest q  rest e  Bb4 32nd  G4 32nd  Ab4 32nd  F4 32nd | Eb4 e  Eb4 e  Eb4 e.  G4 s  F4 e(g)  F4 e  Eb4 e  rest e  Bb4 32nd  G4 32nd  Ab4 32nd  F4 32nd |",
   "text": "Pare appunto un amorino"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.C{8ED}({CGFEDC};6)/4.D{8FE}({DAGFED};6)/4.E{8GF}({EbBAGFE};6)/",
    "notes": "| C4 q.  E4 e  D4 e  C4 e(6:2)  G4 e(6:2)  F4 e(6:2)  E4 e(6:2)  D4 e(6:2)  C4 e(6:2) | D4 q.  F4 e  E4 e  D4 e(6:2)  A4 e(6:2)  G4 e(6:2)  F4 e(6:2)  E4 e(6:2)  D4 e(6:2) | E4 q.  G4 e  F4 e  E4 e(6:2)  A#4 e(6:2)  A4 e(6:2)  G4 e(6:2)  F4 e(6:2)  E4 e(6:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8'A4A({6''C'BA})8''E4E({6GFE})/4({6AGFEDC};6)",
    "notes": "| A4 e  A4 q  C#5 s(3:2)  B4 s(3:2)  A4 s(3:2)  E5 e  E5 q  G#5 s(3:2)  F#5 s(3:2)  E5 s(3:2) | A5 s(6:2)  G#5 s(6:2)  F#5 s(6:2)  E5 s(6:2)  D5 s(6:2)  C#5 s(6:2) |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "fag",
    "pae": "=7/2-4-8-,3{BGAF}/8{EE8.E6G}8qG{FE}-3{BGAF}/8{EE}6{EGGB}8qB{AG}-",
    "notes": "| rest x7 bars | rest h  rest q  rest e  Bb3 32nd  G3 32nd  Ab3 32nd  F3 32nd | Eb3 e  Eb3 e  Eb3 e.  G3 s  G3 e(g)  F3 e  Eb3 e  rest e  Bb3 32nd  G3 32nd  Ab3 32nd  F3 32nd | Eb3 e  Eb3 e  Eb3 s  G3 s  G3 s  Bb3 s  Bb3 e(g)  Ab3 e  G3 e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "pf",
    "pae": "2'AA/2.(A)4A/''C'BAE/FGA''C/'BGAF/2E4-",
    "notes": "| Ab4 h  Ab4 h | Ab4 h.  Ab4 q | C5 q  Bb4 q  Ab4 q  Eb4 q | F4 q  G4 q  Ab4 q  C5 q | Bb4 q  G4 q  Ab4 q  F4 q | Eb4 h  rest q |",
    "text": "[Verschwunden ist des Tages Licht]"
   }
  }
 },
 {
  "item": "LPBHX",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "S",
   "pae": "=4/2''D6{C'B}{AG}/8q''D4C2'A/8448B''DG'B/8qB4A8{GFED}//",
   "notes": "| rest x4 bars | D5 h  C5 s  B4 s  A4 s  G4 s | D5 e(g)  C5 q  A4 h | B4 e  D5 q  G5 q  B4 e | B4 e(g)  A4 q  G4 e  F#4 e  E4 e  D4 e |",
   "text": "Ecco ritorna la primavera"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "i",
    "pae": "2''D{6C'BAG}/q8''D4C2'A/{8B''DDGG'B}/{BAGFED}",
    "notes": "| D5 h  C5 s  B4 s  A4 s  G4 s | D5 e(g)  C5 q  A4 h | B4 e  D5 e  D5 e  G5 e  G5 e  B4 e | B4 e  A4 e  G4 e  F#4 e  E4 e  D4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "org",
    "pae": "2''G6{FEDC}/8{GF}4D8-",
    "notes": "| G5 h  F5 s  E5 s  D5 s  C5 s | G5 e  F5 e  D5 q  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "''gFgGA2G{6nFEDC}/{8GF}2D/8E4G'''C8''E/{ED}{C'B}{AG}",
    "notes": "| F5 e(g)  G5 e(g)  A5 q  G5 h  F5 s  E5 s  D5 s  C5 s | G5 e  F5 e  D5 h | E5 e  G5 q  C6 q  E5 e | E5 e  D5 e  C5 e  B4 e  A4 e  G4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "2''C{8'BAGF}/4..''C6'B2G/",
    "notes": "| C5 h  Bb4 e  A4 e  G4 e  F4 e | C5 q..  Bb4 s  G4 h |"
   }
  }
 },
 {
  "item": "JQMMG",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "8'A/4''DDDD/D6{DEFG}{AGFE}{DC'BA}/i/4GF2E/",
   "notes": "| A4 e | D5 q  D5 q  D5 q  D5 q | D5 q  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | D5 q  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | G4 q  F#4 q  E4 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/{8.E6D}q8E{D6C'B}{8A,A}{'6.A3B6''CC}/",
    "notes": "| C#5 s.  D5 32nd | E5 e.  D5 s  E5 e(g)  D5 e  C#5 s  B4 s  A4 e  A3 e  A4 s.  B4 32nd  C#5 s  C#5 s |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4.'G8A{B''C}4D+/{8DC'BA}4G''D/{8EDC'B}{''CD}4E/1D+/D/",
    "notes": "| G4 q.  A4 e  B4 e  C5 e  D5 q~ | D5 e  C5 e  B4 e  A4 e  G4 q  D5 q | E5 e  D5 e  C5 e  B4 e  C5 e  D5 e  E5 q | D5 w~ | D5 w |",
    "text": "Regna terrae, cantate Deo"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/q6F{8E6DC}qC{'8B6AG}{6.G3A}8A-{''6FA}/{GE}{DF}{EC}{'B''D}q8D4C8-",
    "notes": "| C#5 s.  D5 32nd | F#5 s(g)  E5 e  D5 s  C#5 s  C#5 s(g)  B4 e  A4 s  G#4 s  G#4 s.  A4 32nd  A4 e  rest e  F#5 s  A5 s | G#5 s  E5 s  D5 s  F#5 s  E5 s  C#5 s  B4 s  D5 s  D5 e(g)  C#5 q  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8'A/4''DDDD/D+{6DEFG}{AGFE}{DC'BA}/i/4GtF2E/",
    "notes": "| A4 e | D5 q  D5 q  D5 q  D5 q | D5 q~  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | D5 q~  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | G4 q  F#4 q  E4 h |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
