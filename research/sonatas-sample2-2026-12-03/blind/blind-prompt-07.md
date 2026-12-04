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

## Your batch file (batch_07.json)

```json
[
 {
  "item": "TPTQD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "pf",
   "pae": "848''FB'AgA4B6-{FGA}/{B''CDE}8{FG}{GF}6-{'FGA}/{B''CDE}",
   "notes": "| F5 e  Bb5 q  A4 e  A4 e(g)  Bb4 q  rest s  F4 s  G4 s  A4 s | Bb4 s  C5 s  D5 s  Eb5 s  F5 e  G5 e  G5 e  F5 e  rest s  F4 s  G4 s  A4 s | Bb4 s  C5 s  D5 s  Eb5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "''8F4B'8Aq8A4B6-{FGA}/{B''CDE}{8FG}{GF}6-{'FGA}/",
    "notes": "| F5 e  Bb5 q  A4 e  A4 e(g)  Bb4 q  rest s  F4 s  G4 s  A4 s | Bb4 s  C5 s  D5 s  Eb5 s  F5 e  G5 e  G5 e  F5 e  rest s  F4 s  G4 s  A4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6{''D'AB''C}{DEFG}8A4D8C/{DEFE}D4C8'B/{''C'A}",
    "notes": "| D5 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s  A5 e  D5 q  C#5 e | D5 e  E5 e  F#5 e  E5 e  D5 e  C#5 q  B4 e | C#5 e  A4 e |"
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
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "''{8DDDD}{6D'AB''C}{DEFG}/{FDDD}{D'AB''C}{DEFG}",
    "notes": "| D5 e  D5 e  D5 e  D5 e  D5 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s | F#5 s  D5 s  D5 s  D5 s  D5 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s |"
   }
  }
 },
 {
  "item": "CDGBJ",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "b",
   "pae": "{,8GGGG}{FFFF}/{EEEE}{D6DC}{8,,BG}/",
   "notes": "| G3 e  G3 e  G3 e  G3 e  F#3 e  F#3 e  F#3 e  F#3 e | E3 e  E3 e  E3 e  E3 e  D3 e  D3 s  C3 s  B2 e  G2 e |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "8-/{,C'EDC},{BAGF}/{E6CD}{8ExF}{GD}{,,BG}/",
    "notes": "| rest e | C3 e  E4 e  D4 e  C4 e  B3 e  A3 e  G3 e  F3 e | E3 e  C3 s  D3 s  E3 e  F#3 e  G3 e  D3 e  B2 e  G2 e |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "b",
    "pae": "8-/{'CCCC}/{,BBBB}/{AAAA}/{G6.G3F}8{EC}/",
    "notes": "| rest e | C4 e  C4 e  C4 e  C4 e | B3 e  B3 e  B3 e  B3 e | A3 e  A3 e  A3 e  A3 e | G3 e  G3 s.  F3 32nd  E3 e  C3 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "3{'BAB''B}{'BAB''B}{'BAB''B}{'BAB''B}/6{BBAG}{FEDC}{D'BFD}4,B/",
    "notes": "| Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd | Bb5 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  D5 s  Bb4 s  F4 s  D4 s  Bb3 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "!{'8A6A''C}!fff/{'8A''A}{A6GF}{8ED}4C/!{'8A6A''C}!fff/{'8A''E}{E6FD}{8C'B}4A/A8E",
    "notes": "| A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s | A4 e  A5 e  A5 e  G#5 s  F#5 s  E5 e  D5 e  C#5 q | A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s | A4 e  E5 e  E5 e  F#5 s  D5 s  C#5 e  B4 e  A4 q | A4 q  E4 e |"
   }
  }
 },
 {
  "item": "JNDVS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCGD",
   "time_signature": "c",
   "voice": "cemb",
   "pae": ",4B/'E2E{6GEAF}/4.B8''E4'B-/",
   "notes": "| B3 q | E4 q  E4 h  G#4 s  E4 s  A4 s  F#4 s | B4 q.  E5 e  B4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4'A/''D2D8{FD}/4G2G8{EC}/4D2D8{FD}/4G2G8{EC}/D",
    "notes": "| A4 q | D5 q  D5 h  F#5 e  D5 e | G5 q  G5 h  E5 e  C#5 e | D5 q  D5 h  F#5 e  D5 e | G5 q  G5 h  E5 e  C#5 e | D5 e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "4,B/'E2E6{GEAF}/4.B8''E4'B-/EGGA/",
    "notes": "| B3 q | E4 q  E4 h  G#4 s  E4 s  A4 s  F#4 s | B4 q.  E5 e  B4 q  rest q | E4 q  G#4 q  G#4 q  A4 q |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "T",
    "pae": "=7/4-8-,G'CCEC/,BB'DEFFFG/2E-/",
    "notes": "| rest x7 bars | rest q  rest e  G3 e  C4 e  C4 e  E4 e  C4 e | B3 e  B3 e  D4 e  E4 e  F4 e  F4 e  F4 e  G4 e | E4 h  rest h |",
    "text": "Cremona holdes Mädchen ach erschein"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "4,B/'E2E{6GEAF}/4.B8''E4'B-/EGG",
    "notes": "| B3 q | E4 q  E4 h  G#4 s  E4 s  A4 s  F#4 s | B4 q.  E5 e  B4 q  rest q | E4 q  G#4 q  G#4 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
