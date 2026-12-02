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
  "item": "WFBSZ",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "bc",
   "pae": "4-8-6-,B4GA/{8.B6E8.E6'E}4DC/{8.,B6A8.G6}",
   "notes": "| rest q  rest e  rest s  B3 s  G3 q  A3 q | B3 e.  E3 s  E3 e.  E4 s  D4 q  C4 q | B3 e.  A3 s  G3 e. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "({''6FGAFGA})/{8CC}({6FGAFGA})/{8DD}({'''6DC''BAGF})/({EGFEDC})",
    "notes": "| F5 s(3:2)  G5 s(3:2)  A5 s(3:2)  F5 s(3:2)  G5 s(3:2)  A5 s(3:2) | C5 e  C5 e  F5 s(3:2)  G5 s(3:2)  A5 s(3:2)  F5 s(3:2)  G5 s(3:2)  A5 s(3:2) | D5 e  D5 e  D6 s(3:2)  C6 s(3:2)  Bb5 s(3:2)  A5 s(3:2)  G5 s(3:2)  F5 s(3:2) | E5 s(3:2)  G5 s(3:2)  F5 s(3:2)  E5 s(3:2)  D5 s(3:2)  C5 s(3:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "6{(''FGAFGA;6)}/8{CC}6{(FGAFGA;6)}/8{DD}6{('''DC''BAGF;6)}/{(EGFEDC;6)}{('BAG''DC'B;6)}/8{A''C}-",
    "notes": "| F5 s(6:2)  G5 s(6:2)  A5 s(6:2)  F5 s(6:2)  G5 s(6:2)  A5 s(6:2) | C5 e  C5 e  F5 s(6:2)  G5 s(6:2)  A5 s(6:2)  F5 s(6:2)  G5 s(6:2)  A5 s(6:2) | D5 e  D5 e  D6 s(6:2)  C6 s(6:2)  Bb5 s(6:2)  A5 s(6:2)  G5 s(6:2)  F5 s(6:2) | E5 s(6:2)  G5 s(6:2)  F5 s(6:2)  E5 s(6:2)  D5 s(6:2)  C5 s(6:2)  Bb4 s(6:2)  A4 s(6:2)  G4 s(6:2)  D5 s(6:2)  C5 s(6:2)  Bb4 s(6:2) | A4 e  C5 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "4({6''FGAFGA};6)/{8CC}4({6FGAFGA};6)/{8DD}4({6'''DC''BAGF};6)/4({6EGFEDC};6)4({6'BAG''DC'B};6)/{8A''C}",
    "notes": "| F5 s(6:2)  G5 s(6:2)  A5 s(6:2)  F5 s(6:2)  G5 s(6:2)  A5 s(6:2) | C5 e  C5 e  F5 s(6:2)  G5 s(6:2)  A5 s(6:2)  F5 s(6:2)  G5 s(6:2)  A5 s(6:2) | D5 e  D5 e  D6 s(6:2)  C6 s(6:2)  Bb5 s(6:2)  A5 s(6:2)  G5 s(6:2)  F5 s(6:2) | E5 s(6:2)  G5 s(6:2)  F5 s(6:2)  E5 s(6:2)  D5 s(6:2)  C5 s(6:2)  Bb4 s(6:2)  A4 s(6:2)  G4 s(6:2)  D5 s(6:2)  C5 s(6:2)  Bb4 s(6:2) | A4 e  C5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "'2D^''D'4.D8D/4D4--3-{''DC'B}{AG5FEDC}/4,BBB'B/",
    "notes": "| [D4 D5] h  D4 q.  D4 e | D4 q  rest q  rest q  rest 32nd  D5 32nd  C5 32nd  Bb4 32nd  A4 32nd  G4 32nd  F4 64th  E4 64th  D4 64th  C4 64th | Bb3 q  Bb3 q  Bb3 q  Bb4 q |"
   }
  }
 },
 {
  "item": "CRMJP",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "S",
   "pae": "8'B6BB8BB{6B''C'B''C}/8''D'B4--/8''D6DD",
   "notes": "| Bb4 e  Bb4 s  Bb4 s  Bb4 e  Bb4 e  Bb4 s  C5 s  Bb4 s  C5 s | D5 e  Bb4 e  rest q  rest q | D5 e  D5 s  D5 s |",
   "text": "Armisi la vendetta in questo cor e Tesifone spietata"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "'6{DDDD}{DDDD}8D{DDD}/EDEF4D4-/6{FFFF}{FFFF}8F{FFF}/GFGA4F4-/",
    "notes": "| D4 s  D4 s  D4 s  D4 s  D4 s  D4 s  D4 s  D4 s  D4 e  D4 e  D4 e  D4 e | E4 e  D4 e  E4 e  F#4 e  D4 q  rest q | F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 e  F#4 e  F#4 e  F#4 e | G4 e  F#4 e  G4 e  A4 e  F#4 q  rest q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "4'A2A/4.B{6AB}4''C/C{8DCDC}/{'BAB''C}{'B''C}/",
    "notes": "| A4 q  A4 h | B4 q.  A4 s  B4 s  C#5 q | C#5 q  D5 e  C#5 e  D5 e  C#5 e | B4 e  A4 e  B4 e  C#5 e  B4 e  C#5 e |",
    "text": "Se per brama di gioire"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=10/4--8-'B/''2F8-G/2E8DC/4Eq8D4.C'8B/4xA8FFB''C/8.D{3EDE}4.E8F/2F4-/",
    "notes": "| rest x10 bars | rest q  rest q  rest e  B4 e | F#5 h  rest e  G5 e | E5 h  D5 e  C#5 e | E5 q  D5 e(g)  C#5 q.  B4 e | A#4 q  F#4 e  F#4 e  B4 e  C#5 e | D5 e.  E5 32nd  D5 32nd  E5 32nd  E5 q.  F#5 e | F#5 h  rest q |",
    "text": "Amour je languis dans le chaînes"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "488888.3344''A-{'AB''C}/{'B''CD}C-/A-{CDE}/{DEF}E-/",
    "notes": "| A5 q  rest e  A4 e  B4 e  C#5 e | B4 e.  C#5 32nd  D5 32nd  C#5 q  rest q | A5 q  rest e  C#5 e  D5 e  E5 e | D5 e.  E5 32nd  F#5 32nd  E5 q  rest q |"
   }
  }
 },
 {
  "item": "WNSPV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "{'6B''CDE}{FFFF}{GFFF}{BFFF}/{GFFF}{BFFF}{GFED}{EDC'B}/{8xAF}-",
   "notes": "| B4 s  C#5 s  D5 s  E5 s  F#5 s  F#5 s  F#5 s  F#5 s  G5 s  F#5 s  F#5 s  F#5 s  B5 s  F#5 s  F#5 s  F#5 s | G5 s  F#5 s  F#5 s  F#5 s  B5 s  F#5 s  F#5 s  F#5 s  G5 s  F#5 s  E5 s  D5 s  E5 s  D5 s  C#5 s  B4 s | A#4 e  F#4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl 2",
    "pae": "4-8-'G{8.C6D8.E6F}/4.G8G4.A8A/4G8-E4.F6-F/",
    "notes": "| rest q  rest e  G4 e  C4 e.  D4 s  E4 e.  F4 s | G4 q.  G4 e  A4 q.  A4 e | G4 q  rest e  E4 e  F4 q.  rest s  F4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "6'{B''CDE}{FFFF}{GFFF}{BFFF}/{GFFF}{BFFF}{GFED}{EDC'B}/x8{AF}-",
    "notes": "| B4 s  C#5 s  D5 s  E5 s  F#5 s  F#5 s  F#5 s  F#5 s  G5 s  F#5 s  F#5 s  F#5 s  B5 s  F#5 s  F#5 s  F#5 s | G5 s  F#5 s  F#5 s  F#5 s  B5 s  F#5 s  F#5 s  F#5 s  G5 s  F#5 s  E5 s  D5 s  E5 s  D5 s  C#5 s  B4 s | A4 e  F#4 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "vl princ 1",
    "pae": "4.'B{6''CD}4ED/GFE-/4.C8E{D'B''FD}/4.C8E{D'B''FD}/",
    "notes": "| Bb4 q.  C5 s  D5 s  Eb5 q  D5 q | G5 q  F5 q  Eb5 q  rest q | C5 q.  Eb5 e  D5 e  Bb4 e  F5 e  D5 e | C5 q.  Eb5 e  D5 e  Bb4 e  F5 e  D5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "4'G/''CDED/8{C'GAB}4''CD/EFGF/{8EDEF}4GG/",
    "notes": "| G4 q | C5 q  D5 q  E5 q  D5 q | C5 e  G4 e  A4 e  B4 e  C5 q  D5 q | E5 q  F5 q  G5 q  F5 q | E5 e  D5 e  E5 e  F5 e  G5 q  G5 q |"
   }
  }
 },
 {
  "item": "FDRBT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "6/8",
   "voice": "fp",
   "pae": "8'A/4.''D{8CDE}/4F8D{'AA''D}/4D8C{DCD}/",
   "notes": "| A4 e | D5 q.  C#5 e  D5 e  E5 e | F#5 q  D5 e  A4 e  A4 e  D5 e | D5 q  C#5 e  D5 e  C#5 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "T 1 coro",
    "pae": "=11/2-4-,8GG/'C-,B-'C-D-/4EC-8,GG/'8C-,B-'C-D-/4E",
    "notes": "| rest x11 bars | rest h  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q  C4 q  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q |",
    "text": "Laßt uns gehn sie aufzufinden es mag sie Gefahr bedrohn"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "'8A/''4.D{8CDE}/4F8D{8'AA''D}/4D8C{DCD}/4.xD8E-'A/",
    "notes": "| A4 e | D5 q.  C#5 e  D5 e  E5 e | F#5 q  D5 e  A4 e  A4 e  D5 e | D5 q  C#5 e  D5 e  C#5 e  D5 e | D#5 q.  E5 e  rest e  A4 e |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "B",
    "pae": "8,G/4.'C8,{B'C}D/4E8C,4G8G/'4C,8B'C,B'C/4.xC8D-",
    "notes": "| G3 e | C4 q.  B3 e  C4 e  D4 e | E4 q  C4 e  G3 q  G3 e | C4 q  B3 e  C4 e  B3 e  C4 e | C#4 q.  D4 e  rest e |",
    "text": "Im einsamen Garten sah ich die Rose der Rosen"
   },
   "D": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "T 1 coro",
    "pae": "=11/2-4-,8GG/'C-,B-'C-D-/4EC-8,GG/'8C-,B-'C-D-/4E",
    "notes": "| rest x11 bars | rest h  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q  C4 q  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q |",
    "text": "Laßt uns gehn sie aufzufinden es mag sie Gefahr bedrohn"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
