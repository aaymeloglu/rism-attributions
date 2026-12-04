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
  "item": "RQXJV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "'{8B''C}{DG}/{FG}4A/g'B''{8B6AG}{FEDxC}/{8DDD}-://:8'''{C''B}4A/8'''{DC}4''B/{EA}{FF}4/G-://",
   "notes": "| B4 e  C5 e  D5 e  G5 e | F#5 e  G5 e  A5 q | B4 e(g)  B5 e  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s | D5 e  D5 e  D5 e  rest e | C6 e  B5 e  A5 q | D6 e  C6 e  B5 q | E5 q  A5 q  F#5 q  F#5 q | G5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "2''FtCt/(6{'AB''C})4C8F{6(EFG)8G}6{CEGB}/(6{AGF})4F8F{6(EFG)8G}6{CEGB}/",
    "notes": "| F5 h  C5 h | A4 s(3:2)  Bb4 s(3:2)  C5 s(3:2)  C5 q  F5 e  E5 s(3:2)  F5 s(3:2)  G5 s(3:2)  G5 e  C5 s  E5 s  G5 s  Bb5 s | A5 s(3:2)  G5 s(3:2)  F5 s(3:2)  F5 q  F5 e  E5 s(3:2)  F5 s(3:2)  G5 s(3:2)  G5 e  C5 s  E5 s  G5 s  Bb5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "V",
    "pae": "/=1/4-{8FG}4A''D/2C4-{8DE}/4F{8ED}{C'B}{AxG}/2A",
    "notes": "| rest | rest | rest q  F#4 e  G4 e  A4 q  D5 q | C#5 h  rest q  D5 e  E5 e | F#5 q  E5 e  D5 e  C#5 e  B4 e  A4 e  G#4 e | A4 h |",
    "text": "O schönes Land"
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
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'E{6FG}{8FEDC}/2C4,nB8-'D/2C,4nB-/",
    "notes": "| Eb4 q.  F4 s  G4 s  F4 e  Eb4 e  D4 e  C4 e | C4 h  B3 q  rest e  D4 e | C4 h  B3 q  rest q |"
   }
  }
 },
 {
  "item": "DPSQS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "''{8DCD}{EDE}/4.F4D8D/{'B''CD}{'A''CD}/{EGF}4E'8A/{8''DCD}{EDE}4./F48D'A/",
   "notes": "| D5 e  C#5 e  D5 e  E5 e  D5 e  E5 e | F#5 q.  D5 q  D5 e | B4 e  C#5 e  D5 e  A4 e  C#5 e  D5 e | E5 e  G5 e  F#5 e  E5 q  A4 e | D5 e  C#5 e  D5 e  E5 e  D5 e  E5 e | F#5 q.  D5 q  A4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4A'''6qC6''{8B6AG}8{GA}-E/({6FGF})({6ABA})'''{8D6-''6F}({EFE})({ABA})'''{8C6-''6E}/({DC'B})({AGF}){8.E''6D}({6CEC})'8A-A/({6GAB})8A({6B''CD})8C{C'B}-A/",
    "notes": "| A5 q  C#6 s(g)  B5 e  A5 s  G#5 s  G#5 e  A5 e  rest e  E5 e | F#5 s(3:2)  G#5 s(3:2)  F#5 s(3:2)  A5 s(3:2)  B5 s(3:2)  A5 s(3:2)  D6 e  rest s  F#5 s  E5 s(3:2)  F#5 s(3:2)  E5 s(3:2)  A5 s(3:2)  B5 s(3:2)  A5 s(3:2)  C#6 e  rest s  E5 s | D5 s(3:2)  C#5 s(3:2)  B4 s(3:2)  A4 s(3:2)  G#4 s(3:2)  F#4 s(3:2)  E4 e.  D5 s  C#5 s(3:2)  E5 s(3:2)  C#5 s(3:2)  A4 e  rest e  A4 e | G#4 s(3:2)  A4 s(3:2)  B4 s(3:2)  A4 e  B4 s(3:2)  C#5 s(3:2)  D5 s(3:2)  C#5 e  C#5 e  B4 e  rest e  A4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4-'gE{6DCDE}{8DE}4F/8-{''6DC}q8E{D6CD}{8FD}q8E4D/",
    "notes": "| rest q  E4 e(g)  D4 s  C#4 s  D4 s  E4 s  D4 e  E4 e  F#4 q | rest e  D5 s  C#5 s  E5 e(g)  D5 e  C#5 s  D5 s  F#5 e  D5 e  E5 e(g)  D5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'8A/{''6DCDE}{8DE}{6FEFG}{8FG}/{A6GA}{8B6AG}{8A6GA}{8B6AG}/{8A6GF}{8GF}{FE}",
    "notes": "| A4 e | D5 s  C#5 s  D5 s  E5 s  D5 e  E5 e  F#5 s  E5 s  F#5 s  G5 s  F#5 e  G5 e | A5 e  G5 s  A5 s  B5 e  A5 s  G5 s  A5 e  G5 s  A5 s  B5 e  A5 s  G5 s | A5 e  G5 s  F#5 s  G5 e  F#5 e  F#5 e  E5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "V",
    "pae": "/=1/4-{8FG}4A''D/2C4-{8DE}/4F{8ED}{C'B}{AxG}/2A",
    "notes": "| rest | rest | rest q  F#4 e  G4 e  A4 q  D5 q | C#5 h  rest q  D5 e  E5 e | F#5 q  E5 e  D5 e  C#5 e  B4 e  A4 e  G#4 e | A4 h |",
    "text": "O schönes Land"
   }
  }
 },
 {
  "item": "NLPKM",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/2",
   "voice": "vl",
   "pae": "2-''2AD/E4'A''BAG/FEFxG2A+/A1xG/2A",
   "notes": "| rest h  A5 h  D5 h | E5 h  A4 q  B5 q  A5 q  G5 q | F#5 q  E5 q  F#5 q  G#5 q  A5 h~ | A5 h  G#5 w | A5 h |"
  },
  "candidates": {
   "A": {
    "clef": "C-2",
    "key_signature": "bB",
    "time_signature": "3/2",
    "voice": "S",
    "pae": "=4/1'G2G/4.A6GF4G2F4E/2F--/1A2A/4.B6AB4A2G4F/2G--/",
    "notes": "| rest x4 bars | G4 w  G4 h | A4 q.  G4 s  F4 s  G4 q  F4 h  E4 q | F4 h  rest h  rest h | A4 w  A4 h | Bb4 q.  A4 s  Bb4 s  A4 q  G4 h  F4 q | G4 h  rest h  rest h |",
    "text": "Salve crux arbor vitae"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/2",
    "voice": "vl 1",
    "pae": "''2-2AD/E'4A''BAG/FEFxG2A/A1xG/2.A",
    "notes": "| rest h  A5 h  D5 h | E5 h  A4 q  B5 q  A5 q  G5 q | F#5 q  E5 q  F#5 q  G#5 q  A5 h | A5 h  G#5 w | A5 h. |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/2",
    "voice": "S",
    "pae": "2--'A/2.A4B''2xC/2.D4E2F/G2.E4D/2xC'A",
    "notes": "| rest h  rest h  A4 h | A4 h.  Bb4 q  Db5 h | D5 h.  E5 q  F5 h | G5 h  E5 h.  D5 q | Db5 h  A4 h |",
    "text": "Servire a più d'una"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "xFCG",
    "time_signature": "3/2",
    "voice": "vl",
    "pae": "2.,,A8B4.A8B/2,C,,A,C/D,,B,E/",
    "notes": "| A2 h.  B2 e  A2 q.  B2 e | C#3 h  A2 h  C#3 h | D3 h  B2 h  E3 h |"
   }
  }
 },
 {
  "item": "MLFJV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "'{6B''CDE8D}{6DEFG8D}/{6DEFGA'''C}''4B8-/{6'B''CDE8D}{6DEFGAB}/{6AGFEDxC}4D8-://:6'''{CD''B'''C8''A}",
   "notes": "| B4 s  C5 s  D5 s  E5 s  D5 e  D5 s  E5 s  F#5 s  G5 s  D5 e | D5 s  E5 s  F#5 s  G5 s  A5 s  C6 s  B5 q  rest e | B4 s  C5 s  D5 s  E5 s  D5 e  D5 s  E5 s  F#5 s  G5 s  A5 s  B5 s | A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  D5 q  rest e | C6 s  D6 s  B5 s  C6 s  A5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "V",
    "pae": "/=1/4-{8FG}4A''D/2C4-{8DE}/4F{8ED}{C'B}{AxG}/2A",
    "notes": "| rest | rest | rest q  F#4 e  G4 e  A4 q  D5 q | C#5 h  rest q  D5 e  E5 e | F#5 q  E5 e  D5 e  C#5 e  B4 e  A4 e  G#4 e | A4 h |",
    "text": "O schönes Land"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4.'A4-8-/=2/{8AAA}A{6FGAB}/4A8-{AAA}/B{6B''CD'B}q8A4.G/",
    "notes": "| A4 q.  rest q  rest e | rest x2 bars | A4 e  A4 e  A4 e  A4 e  F#4 s  G4 s  A4 s  B4 s | A4 q  rest e  A4 e  A4 e  A4 e | B4 e  B4 s  C#5 s  D5 s  B4 s  A4 e(g)  G4 q. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{,3AB'C}/4D8.-{,3AB'C}4D8.-{,AB'C}/{8D6DC}{8DE}{FGAB}/4.C",
    "notes": "| A3 32nd  B3 32nd  C#4 32nd | D4 q  rest e.  A3 32nd  B3 32nd  C#4 32nd  D4 q  rest e.  A3 e.  B3 e.  C#4 e. | D4 e  D4 s  C#4 s  D4 e  E4 e  F#4 e  G4 e  A4 e  B4 e | C#4 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "6''G/4.G3-{GFE4}D8{C6'BA}/{8BG}{''8.G6G}{8G6AB}4xF/",
    "notes": "| G5 s | G5 q.  rest 32nd  G5 32nd  F5 32nd  Eb5 32nd  D5 q  C5 e  Bb4 s  A4 s | Bb4 e  G4 e  G5 e.  G5 s  G5 e  A5 s  Bb5 s  Gb5 q |"
   }
  }
 },
 {
  "item": "KJDWW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "org",
   "pae": "{'8B''F+}{6.3FGFE}{6.3DC'8B}6.-'''{3C''6.B3A}/{6G3FE8B}",
   "notes": "| B4 e  F#5 e~  F#5 s.  G5 32nd  F#5 s.  E5 32nd  D5 s.  C#5 32nd  B4 e  rest s.  C#6 32nd  B5 s.  A5 32nd | G5 s  F#5 32nd  E5 32nd  B5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "org",
    "pae": "''4C{'6BAGF}{''8DC}4-/C{'6BAGF}{8nEF}4-/",
    "notes": "| C5 q  Bb4 s  Ab4 s  G4 s  F4 s  Db5 e  C5 e  rest q | C5 q  Bb4 s  Ab4 s  G4 s  F4 s  E4 e  F4 e  rest q |"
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
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{'8B''F+}{6.3FGFE}{DC'8B}6.3-{'''C''BA}/{8G3FE8B+}{3BAGF6ED}{6.C'3B8A}",
    "notes": "| B4 e  F#5 e~  F#5 s.  G5 32nd  F#5 s.  E5 32nd  D5 s.  C#5 32nd  B4 e  rest s.  C#6 32nd  B5 s.  A5 32nd | G5 e  F#5 32nd  E5 32nd  B5 e~  B5 32nd  A5 32nd  G5 32nd  F#5 32nd  E5 s  D5 s  C#5 s.  B4 32nd  A4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl solo",
    "pae": "2''G+{8GA}{8.G6F}/{ED8C}-G{A6FG}{8AA}/",
    "notes": "| G5 h~  G5 e  Ab5 e  G5 e.  F5 s | Eb5 s  D5 s  C5 e  rest e  G5 e  Ab5 e  F5 s  G5 s  Ab5 e  Ab5 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
