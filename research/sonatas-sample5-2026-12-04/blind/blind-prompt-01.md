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

## Your batch file (batch_01.json)

```json
[
 {
  "item": "MFKRW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "i",
   "pae": "''6.3{FG}/{AbBAB}{ABAB}{8A6.3DE}{3FEFGAGAB}/'''8C",
   "notes": "| F5 s.  G5 32nd | A5 s.  A#5 32nd  A5 s.  A#5 32nd  A5 s.  A#5 32nd  A5 s.  A#5 32nd  A5 e  D5 s.  E5 32nd  F5 32nd  E5 32nd  F5 32nd  G5 32nd  A5 32nd  G5 32nd  A5 32nd  A#5 32nd | C6 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'FGFG}{AbBAB}{''CDCD}{CDCD}/{CDCD}",
    "notes": "| F4 s  G4 s  F4 s  G4 s  A4 s  A#4 s  A4 s  A#4 s  C5 s  D5 s  C5 s  D5 s  C5 s  D5 s  C5 s  D5 s | C5 s  D5 s  C5 s  D5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "6{''EFEF}{EFEF}{EDED}{EDED}/{FGFG}{FGFG}{FEFE}{FEFE}/{GAGA}{GAGA}{GAGA}{GAGA}/",
    "notes": "| E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s | F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s | G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "pf",
    "pae": "{3,,EDED}{3,,EDED}{3,,EDED}{3,,EDED}8E-4-/{3,,EDED}{3,,EDED}{3,,EDED}{3,,EDED}8E-4-/",
    "notes": "| E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 e  rest e  rest q | E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 e  rest e  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4D{8DD}4D{6DCDE}/4F{8FF}4F{6FEFG}/{8AFGE}4F",
    "notes": "| D5 q  D5 e  D5 e  D5 q  D5 s  C#5 s  D5 s  E5 s | F#5 q  F#5 e  F#5 e  F#5 q  F#5 s  E5 s  F#5 s  G5 s | A5 e  F#5 e  G5 e  E5 e  F#5 q |"
   }
  }
 },
 {
  "item": "JQMMK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "cemb",
   "pae": ",8.6{BB}/48.6'E,{BB}'F,{BB}/4'GE8-{6''C'B}{AGFE}/4D",
   "notes": "| Bb3 e.  Bb3 s | Eb4 q  Bb3 e.  Bb3 s  F4 q  Bb3 e.  Bb3 s | G4 q  Eb4 q  rest e  C5 s  Bb4 s  Ab4 s  G4 s  F4 s  Eb4 s | D4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{8.6,BB}/4'E{8.6,BB}4'F{8.6,BB}/4'GE8-{''6C'B}{AGFE}/4D+{6DDEF}",
    "notes": "| Bb3 e.  Bb3 s | Eb4 q  Bb3 e.  Bb3 s  F4 q  Bb3 e.  Bb3 s | G4 q  Eb4 q  rest e  C5 s  Bb4 s  Ab4 s  G4 s  F4 s  Eb4 s | D4 q~  D4 s  D4 s  Eb4 s  F4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8'{AAAA}2''F+/8{FEED}2C+/8{C'BBA}4xGA+/AxG",
    "notes": "| A4 e  A4 e  A4 e  A4 e  F#5 h~ | F#5 e  E5 e  E5 e  D5 e  C#5 h~ | C#5 e  B4 e  B4 e  A4 e  G#4 q  A4 q~ | A4 q  G#4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "6''G/4.G3-{GFE4}D8{C6'BA}/{8BG}{''8.G6G}{8G6AB}4xF/",
    "notes": "| G5 s | G5 q.  rest 32nd  G5 32nd  F5 32nd  Eb5 32nd  D5 q  C5 e  Bb4 s  A4 s | Bb4 e  G4 e  G5 e.  G5 s  G5 e  A5 s  Bb5 s  Gb5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "''4G+{6GGFE}{8.D6C'8.B6A}/4G+{6GAB''C}4D+{3DDExFGAB'''C}/4D",
    "notes": "| G5 q~  G5 s  G5 s  F5 s  Eb5 s  D5 e.  C5 s  Bb4 e.  A4 s | G4 q~  G4 s  A4 s  Bb4 s  C5 s  D5 q~  D5 32nd  D5 32nd  Eb5 32nd  Gb5 32nd  G5 32nd  A5 32nd  Bb5 32nd  C6 32nd | D6 q |"
   }
  }
 },
 {
  "item": "DXRGV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "''2E'4A''A/4G{8FE}2F/2ED/",
   "notes": "| E5 h  A4 q  A5 q | G5 q  F5 e  E5 e  F5 h | E5 h  D5 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "org",
    "pae": "2A4.D''8D/4C'B4.A8B/{AGFE}",
    "notes": "| A4 h  D4 q.  D5 e | C5 q  Bb4 q  A4 q.  Bb4 e | A4 e  G4 e  F4 e  E4 e |"
   },
   "B": {
    "clef": "C-3",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "A solo",
    "pae": "=7/4-8'FAGC{6''C'B}{AG}/{AG}8F4--",
    "notes": "| rest x7 bars | rest q  F4 e  Ab4 e  G4 e  C4 e  C5 s  Bb4 s  Ab4 s  G4 s | Ab4 s  G4 s  F4 e  rest q  rest q |",
    "text": "Il divino eterno verbo"
   },
   "C": {
    "clef": "C-3",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "A solo",
    "pae": "=7/4-8'FAGC{6''C'B}{AG}/{AG}8F",
    "notes": "| rest x7 bars | rest q  F4 e  Ab4 e  G4 e  C4 e  C5 s  Bb4 s  Ab4 s  G4 s | Ab4 s  G4 s  F4 e |",
    "text": "Il divino eterno verbo"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''2F'4B''B/A{8GF}2Gt/FE/D4CF+/{8F'B}''4E+{8E6DC}{8D6ED}/2C",
    "notes": "| F#5 h  B4 q  B5 q | A5 q  G5 e  F#5 e  G5 h | F#5 h  E5 h | D5 h  C#5 q  F#5 q~ | F#5 e  B4 e  E5 q~  E5 e  D5 s  C#5 s  D5 e  E5 s  D5 s | C#5 h |"
   }
  }
 },
 {
  "item": "WWZHX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "8''C/4F8C{'A''C'F}/48EGBB/{8AB''C}{DE6GF}/48EDCC/",
   "notes": "| C5 e | F5 q  C5 e  A4 e  C5 e  F4 e | E4 q  G4 e  Bb4 q  Bb4 e | A4 e  Bb4 e  C5 e  D5 e  E5 e  G5 s  F5 s | E5 q  D5 e  C5 q  C5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'4B''8C/4D8D4E8E/4.D'2B''8C/4D8D{EF}G/4E8D",
    "notes": "| B4 q  C5 e | D5 q  D5 e  E5 q  E5 e | D5 q.  B4 h  C5 e | D5 q  D5 e  E5 e  F#5 e  G5 e | E5 q  D5 e |",
    "text": "L'autre jour le biau Colas"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "8''C/48FC{8'A''C'F}/48EGBB/{8AB''C}{DE6GF}/48EDCC/",
    "notes": "| C5 e | F5 q  C5 e  A4 e  C5 e  F4 e | E4 q  G4 e  Bb4 q  Bb4 e | A4 e  Bb4 e  C5 e  D5 e  E5 e  G5 s  F5 s | E5 q  D5 e  C5 q  C5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4-8-4-8'''D^''D/4'''D^''D8'''D''^D4'''D^''D8'''D''^D/{8'''D^''D'''C''B}A-B^'B/4''B^'B8''B'^B4''B^'B8''B^'B/{''BAG}8F--/",
    "notes": "| rest q  rest e  rest q  [D6 D5] e | [D6 D5] q  D6 e  D5 e  [D6 D5] q  D6 e  D5 e | [D6 D5] e  C#6 e  B5 e  A5 e  rest e  [B5 B4] e | [B5 B4] q  B5 e  B4 e  [B5 B4] q  [B5 B4] e | B5 e  A5 e  G5 e  F#5 e  rest e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "''gA8{GFG}/4A8AgG{FED}/48GGAA/8{BGB}{'''DC''B}/4B8AgA{GFG}/4A8AgG{FED}/4G",
    "notes": "| A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e  A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
