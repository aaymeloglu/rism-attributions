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
  "item": "KDCPT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "''4E8D4E8D/4C'8nB''4C8-/''4.F4F8F/'4.B4B8-",
   "notes": "| Eb5 q  D5 e  Eb5 q  D5 e | C5 q  B4 e  C5 q  rest e | F5 q.  F5 q  F5 e | Bb4 q.  Bb4 q  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "48''EDED/C'nB''C-/4.F48FF/4.'B+48B-/",
    "notes": "| Eb5 q  D5 e  Eb5 q  D5 e | C5 q  B4 e  C5 q  rest e | F5 q.  F5 q  F5 e | Bb4 q.~  Bb4 q  rest e |"
   },
   "B": {
    "clef": "C-4",
    "key_signature": "xFC",
    "time_signature": "2/2",
    "voice": "T",
    "pae": "4.'D8C4DC/,BxAB-/4.'E8E4ED/C,B'CD/2ED/D",
    "notes": "| D4 q.  C#4 e  D4 q  C#4 q | B3 q  A#3 q  B3 q  rest q | E4 q.  E4 e  E4 q  D4 q | C#4 q  B3 q  C#4 q  D4 q | E4 h  D4 h | D4 h |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "T",
    "pae": "4-8(-)48--/=5/48--,GG/8'C,B'CC,BA/48GEGG/8AGABAB/48'CCC,B/",
    "notes": "| rest q  rest e  rest q  rest e | rest x5 bars | rest q  rest e  G3 q  G3 e | C4 e  B3 e  C4 e  C4 e  B3 e  A3 e | G3 q  E3 e  G3 q  G3 e | A3 e  G3 e  A3 e  B3 e  A3 e  B3 e | C4 q  C4 e  C4 q  B3 e |",
    "text": "Nato io son nello stato romano"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "=6/4-8-'GGG/''C'B''CC'BA/4G8EGGG/{AG}ABAB/48''CCCC/",
    "notes": "| rest x6 bars | rest q  rest e  G4 e  G4 e  G4 e | C5 e  B4 e  C5 e  C5 e  B4 e  A4 e | G4 q  E4 e  G4 e  G4 e  G4 e | A4 e  G4 e  A4 e  B4 e  A4 e  B4 e | C5 q  C5 e  C5 q  C5 e |",
    "text": "Einstens im Römerlande geboren"
   }
  }
 },
 {
  "item": "BRKRZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "org",
   "pae": "{8'DFAF}{GAB''C}/4.D8nC{'B''xCDE}/",
   "notes": "| D4 e  F#4 e  A4 e  F#4 e  G4 e  A4 e  B4 e  C#5 e | D5 q.  C5 e  B4 e  C#5 e  D5 e  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl princ",
    "pae": "'4E/4.A''8C4.E8C/4.Dqq6{EDC}r8E{FEDC}/'4.B8E''4.D'8B/4.8''CD{8EDC'B}/4.8AF",
    "notes": "| E4 q | A4 q.  C#5 e  E5 q.  C#5 e | D5 q.  E5 s(g)  D5 s(g)  C#5 s(g)  E5 e  F#5 e  E5 e  D5 e  C#5 e | B4 q.  E4 e  D5 q.  B4 e | C#5 q.  D5 e  E5 e  D5 e  C#5 e  B4 e | A4 q.  F#4 e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "8'B/{GAB''C}{DE'FG}/{AFBA}",
    "notes": "| B4 e | G#4 e  A4 e  B4 e  C#5 e  D#5 e  E5 e  F#4 e  G#4 e | A4 e  F#4 e  B4 e  A4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "org",
    "pae": "{8'DFAF}{GAB''C}/4.D8nC{'B''xCDE}/4.F8A+4AG/F{8GF}4E{8FE}/",
    "notes": "| D4 e  F#4 e  A4 e  F#4 e  G4 e  A4 e  B4 e  C#5 e | D5 q.  C5 e  B4 e  C#5 e  D5 e  E5 e | F#5 q.  A5 e~  A5 q  G5 q | F#5 q  G5 e  F#5 e  E5 q  F#5 e  E5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "S solo",
    "pae": "'6.3GA/8BB6.3''{CD6E}C8C'B''8.E6E/86.3EDC{C'B}AAG''C{C'B}A/3{GF}6E",
    "notes": "| G#4 s.  A4 32nd | B4 e  B4 e  C#5 s.  D#5 32nd  E5 s  C#5 s  C#5 e  B4 e  E5 e.  E5 s | E5 e  D#5 s.  C#5 32nd  C#5 e  B4 s.  A4 32nd  A4 e  G#4 s.  C#5 32nd  C#5 e  B4 s.  A4 32nd | G#4 32nd  F#4 32nd  E4 s |",
    "text": "Sommi dei se giusti siete"
   }
  }
 },
 {
  "item": "VXJVQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "3/4",
   "voice": "",
   "pae": "{''8C8D}4E'4A/4B4E4B/{''8C8E8D8C'8B8A}/4G{8F8G}4E/",
   "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e | G#4 q  F#4 e  G#4 e  E4 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "org",
    "pae": "8{''CD}4E'A/BEB/8{''CEDC'BA}/4G8{FG}4E/8{AB}4''C'A/8{''FExDC'BA}/",
    "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e | G#4 q  F#4 e  G#4 e  E4 q | A4 e  B4 e  C#5 q  A4 q | F#5 e  E5 e  D#5 e  C#5 e  B4 e  A4 e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "8''{CD}4E'A/BEB/8''{CEDC'BA}/",
    "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "{8''CD}4E'A/BEB/{8''CEDC'BA}/4Gt{8FG}4E/",
    "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e | G#4 q  F#4 e  G#4 e  E4 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "'{8B''C}4D'G/ADA/{8B''DC'BAG}/4F{8EF}4D/",
    "notes": "| B4 e  C5 e  D5 q  G4 q | A4 q  D4 q  A4 q | B4 e  D5 e  C5 e  B4 e  A4 e  G4 e | F#4 q  E4 e  F#4 e  D4 q |"
   }
  }
 },
 {
  "item": "DZXBV",
  "anonymous": {
   "clef": "G-1",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "fl",
   "pae": "4''GB6B'''C8D/4''BGA/BAG/",
   "notes": "| G5 q  B5 q  B5 s  C6 s  D6 e | B5 q  G5 q  A5 q | B5 q  A5 q  G5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "{6''FGFE}/{8DFDB}4F/{8FBF'''D}4''B/{6AB'''C''B}{AGFE}{DC'BA}/",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 e  F5 e  D5 e  Bb5 e  F5 q | F5 e  Bb5 e  F5 e  D6 e  Bb5 q | A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "2''A^'A{''3AB8.'''C}/{6''BAGF}{8EFED}/{6CDC'B}4A-/2''A^'A{''3AB8.'''C}/{6''BAGF}4EA^C^'E/''G^'B^E''G^'B^E-/",
    "notes": "| [A5 A4] h  A5 32nd  B5 32nd  C#6 e. | B5 s  A5 s  G#5 s  F#5 s  E5 e  F#5 e  E5 e  D5 e | C#5 s  D5 s  C#5 s  B4 s  A4 q  rest q | [A5 A4] h  A5 32nd  B5 32nd  C#6 e. | B5 s  A5 s  G#5 s  F#5 s  E5 q  [A5 C#5 E4] q | [G#5 B4 E4] q  [G#5 B4 E4] q  rest q |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "T",
    "pae": "=32/,2.B/'C/4DC,B/AGF/2F4E/2D4-/",
    "notes": "| rest x32 bars | Bb3 h. | C4 h. | D4 q  C4 q  Bb3 q | A3 q  G3 q  F3 q | F3 h  Eb3 q | D3 h  rest q |",
    "text": "E soccorso d’incognita mano"
   },
   "D": {
    "clef": "G-1",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "fl",
    "pae": "''4GB{6B'''C8D}/''4BGA/BAG/FD",
    "notes": "| G5 q  B5 q  B5 s  C6 s  D6 e | B5 q  G5 q  A5 q | B5 q  A5 q  G5 q | F#5 q  D5 q |"
   }
  }
 },
 {
  "item": "WXSJH",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "vl",
   "pae": "''8C/6{FACC}8{C'Bt}/6{A''C'FF}8F-/=1/",
   "notes": "| C5 e | F5 s  A5 s  C5 s  C5 s  C5 e  Bb4 e | A4 s  C5 s  F4 s  F4 s  F4 e  rest e | rest |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "=15/4-8-''F/({6FED})8D({6DC'B})8B/g''F({6EDC})8C-C/({6DFE})({EGF})({FGF})",
    "notes": "| rest x15 bars | rest q  rest e  F5 e | F5 s(3:2)  Eb5 s(3:2)  D5 s(3:2)  D5 e  D5 s(3:2)  C5 s(3:2)  Bb4 s(3:2)  Bb4 e | F5 e(g)  Eb5 s(3:2)  D5 s(3:2)  C5 s(3:2)  C5 e  rest e  C5 e | D5 s(3:2)  F5 s(3:2)  Eb5 s(3:2)  Eb5 s(3:2)  G5 s(3:2)  F5 s(3:2)  F5 s(3:2)  G5 s(3:2)  F5 s(3:2) |",
    "text": "Sospiri del cor mio"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''C'BAB}/{''CCCC}{DEFD}/i/{CCCC}",
    "notes": "| C5 s  Bb4 s  A4 s  Bb4 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''Ct4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}6-'{G''CE}/8{D'D}{EF}/",
    "notes": "| C5 q  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s  G4 s  C5 s  E5 s | D5 e  D4 e  E4 e  F4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "8''C/{6FACC}{8C'Bt}/{6A''C'FF}8F-/=1/4-8-''C/8(6{FAF};3)({CCC})({CDC})({'B''C'B})/({A''C'A})({FFF})8F-/",
    "notes": "| C5 e | F5 s  A5 s  C5 s  C5 s  C5 e  Bb4 e | A4 s  C5 s  F4 s  F4 s  F4 e  rest e | rest | rest q  rest e  C5 e | F5 s(3:2)  A5 s(3:2)  F5 s(3:2)  C5 s(3:2)  C5 s(3:2)  C5 s(3:2)  C5 s(3:2)  D5 s(3:2)  C5 s(3:2)  Bb4 s(3:2)  C5 s(3:2)  Bb4 s(3:2) | A4 s(3:2)  C5 s(3:2)  A4 s(3:2)  F4 s(3:2)  F4 s(3:2)  F4 s(3:2)  F4 e  rest e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
