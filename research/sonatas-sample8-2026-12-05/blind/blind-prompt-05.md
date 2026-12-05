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
  "item": "GNWXD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "cl in A 1",
   "pae": "4'B''C4.D8-/4ExG4.F8-/48BF8-48BF8-/8.6{FE}{DC}4D8'B-/",
   "notes": "| B4 q  C#5 q  D5 q.  rest e | E5 q  G#5 q  F#5 q.  rest e | B5 q  F#5 e  rest e  B5 q  F#5 e  rest e | F#5 e.  E5 s  D5 e.  C#5 s  D5 q  B4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-1",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "dessus 1",
    "pae": "G/''C{8CDEF}4G/4.E8D4C'G/''C{8CD}{EDEF}/2D'4G",
    "notes": "| G4 q | C5 q  C5 e  D5 e  E5 e  F5 e  G5 q | E5 q.  D5 e  C5 q  G4 q | C5 q  C5 e  D5 e  E5 e  D5 e  E5 e  F5 e | D5 h  G4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F4E8-D/{CCDD}{EFFF}/{FFFF}{FEBB}/",
    "notes": "| F#4 q  rest e  F#4 e  E4 q  rest e  D4 e | C#4 e  C#4 e  D4 e  D4 e  E4 e  F#4 e  F#4 e  F#4 e | F#4 e  F#4 e  F#4 e  F#4 e  F#4 e  E4 e  B4 e  B4 e |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "Bariton",
    "pae": "=8/,4.B8A4GF/GFE8-,,8B/,4E8EG4FB/2G4F-/",
    "notes": "| rest x8 bars | B3 q.  A3 e  G3 q  F#3 q | G3 q  F#3 q  E3 q  rest e  B2 e | E3 q  E3 e  G3 e  F#3 q  B3 q | G3 h  F#3 q  rest q |",
    "text": "Ah! le bon pays, Scapin!"
   },
   "D": {
    "clef": "C+4",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "T 2",
    "pae": "1-,A2nBB1'C2,A1'D2DC,G2.'D4C,BA2B1'C9D",
    "notes": "| rest semibrevis  A3 semibrevis  B3 minima  B3 minima  C4 semibrevis  A3 minima  D4 semibrevis  D4 minima  C4 minima  G3 minima  D4 minima  C4 semiminima  B3 semiminima  A3 semiminima  B3 minima  C4 semibrevis  D4 brevis |",
    "text": "Fu del fator mirabil magistero"
   }
  }
 },
 {
  "item": "RZZLS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "'8{FG}/6qq{FG}r{8.A6F8D}6qq{B''C}r{8.D6C'8B}/4.A+8{FFA}/gA{GFE}{8.D6C8D}/4E8-",
   "notes": "| F#4 e  G4 e | F#4 s(g)  G4 s(g)  A4 e.  F#4 s  D4 e  B4 s(g)  C#5 s(g)  D5 e.  C#5 s  B4 e | A4 q.  F#4 e  F#4 e  A4 e | A4 e(g)  G4 e  F#4 e  E4 e  D4 e.  C#4 s  D4 e | E4 q  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "8''D/4G8G4D8D/{8'B6B''CD'B}{8G-A}/''4C",
    "notes": "| D5 e | G5 q  G5 e  D5 q  D5 e | B4 e  B4 s  C5 s  D5 s  B4 s  G4 e  rest e  A4 e | C5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "''8G/{GE}G{GEC}/4D6{FE}8E-Ct/4A8xG6{AnGFEDC}/{'B''CD'B''C'A}8G-''G/",
    "notes": "| G5 e | G5 e  E5 e  G5 e  G5 e  E5 e  C5 e | D5 q  F5 s  E5 s  E5 e  rest e  C5 e | A5 q  G#5 e  A5 s  G5 s  F5 s  E5 s  D5 s  C5 s | B4 s  C5 s  D5 s  B4 s  C5 s  A4 s  G4 e  rest e  G5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "{8FG}/6qqFGr{8.6AF8D}6qqB''Cr{8.68DC'B}/4.A{8FFA}/8qA{8GFE}{8.68DCD}4/E8-",
    "notes": "| F#4 e  G4 e | F#4 s(g)  G4 s(g)  A4 e.  F#4 s  D4 e  B4 s(g)  C#5 s(g)  D5 e.  C#5 s  B4 e | A4 q.  F#4 e  F#4 e  A4 e | A4 e(g)  G4 e  F#4 e  E4 e  D4 e.  C#4 s  D4 e | E4 q  rest e |"
   },
   "D": {
    "clef": "C-4",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "T",
    "pae": "6-'FFFFF{,BxAB'C,A'C}/{DCD3ED6C,B}{'C,B'CDCD}/{EDE3FE6DC}{DCDEDE}/{C,B'CDCD}{,BAB'C,B'C}/{,AB'C,A'D,B}{'C,B'C,ABxG}/{AxGFA}{'CF}{E,B}4'C/8,B",
    "notes": "| rest s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  B3 s  A#3 s  B3 s  C#4 s  A#3 s  C#4 s | D4 s  C#4 s  D4 s  E4 32nd  D4 32nd  C#4 s  B3 s  C#4 s  B3 s  C#4 s  D4 s  C#4 s  D4 s | E4 s  D4 s  E4 s  F#4 32nd  E4 32nd  D4 s  C#4 s  D4 s  C#4 s  D4 s  E4 s  D4 s  E4 s | C#4 s  B3 s  C#4 s  D4 s  C#4 s  D4 s  B3 s  A3 s  B3 s  C#4 s  B3 s  C#4 s | A3 s  B3 s  C#4 s  A3 s  D4 s  B3 s  C#4 s  B3 s  C#4 s  A3 s  B3 s  G#3 s | A3 s  G#3 s  F#3 s  A3 s  C#4 s  F#4 s  E4 s  B3 s  C#4 q | B3 e |",
    "text": "In welcher ihr euch freuen werdet"
   }
  }
 },
 {
  "item": "RJZBB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "pf",
   "pae": "''4EEq6E{8DxCDE}/4FFq6F{8EDEF}/4GGxFnF/EbED-/",
   "notes": "| E5 q  E5 q  E5 s(g)  D5 e  C#5 e  D5 e  E5 e | F5 q  F5 q  F5 s(g)  E5 e  D5 e  E5 e  F5 e | G5 q  G5 q  F#5 q  F5 q | E5 q  D#5 q  D5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "'8A6B''C'8.B6A4xG-/8A6B''C'8.B6A4xG8-''C/",
    "notes": "| A4 e  B4 s  C5 s  B4 e.  A4 s  G#4 q  rest q | A4 e  B4 s  C5 s  B4 e.  A4 s  G#4 q  rest e  C5 e |",
    "text": "Sì bella bocca sì con baci"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4F{6AGFE}4D'A/{'8F6DE}{8FG}{A,A}8-8A/",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A3 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "pf",
    "pae": "4''EE6qE{8DxCDE}/4FF8gF{8EDEF}/4GGxFnF",
    "notes": "| E5 q  E5 q  E5 s(g)  D5 e  C#5 e  D5 e  E5 e | F5 q  F5 q  F5 e(g)  E5 e  D5 e  E5 e  F5 e | G5 q  G5 q  F#5 q  F5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'DEFE}{DEFG}{AFED}{xCEEG}/",
    "notes": "| D4 s  E4 s  F4 s  E4 s  D4 s  E4 s  F4 s  G4 s  A4 s  F4 s  E4 s  D4 s  C#4 s  E4 s  E4 s  G4 s |"
   }
  }
 },
 {
  "item": "MDCVD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "pf",
   "pae": "8'A/{6''DtC8D+}{6DAFC}{DtC8D+}{6DAFD}/{8'B(6''EFG)}{8FE}",
   "notes": "| A4 e | D5 s  C#5 s  D5 e~  D5 s  A5 s  F#5 s  C#5 s  D5 s  C#5 s  D5 e~  D5 s  A5 s  F#5 s  D5 s | B4 e  E5 s(3:2)  F#5 s(3:2)  G5 s(3:2)  F#5 e  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "clav",
    "pae": "8'A/{''6DC8D+}{6DAFC}{DC8D+}{6DAFD}/8'B",
    "notes": "| A4 e | D5 s  C#5 s  D5 e~  D5 s  A5 s  F#5 s  C#5 s  D5 s  C#5 s  D5 e~  D5 s  A5 s  F#5 s  D5 s | B4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "6'B/4.B8''CD6{C'B}8''C6{'BxA}/4B8F8.F6E8EF/D,B-6{'BA}{8GGFE}/4A",
    "notes": "| B4 s | B4 q.  C#5 e  D5 e  C#5 s  B4 s  C#5 e  B4 s  A#4 s | B4 q  F#4 e  F#4 e.  E4 s  E4 e  F#4 e | D4 e  B3 e  rest e  B4 s  A4 s  G4 e  G4 e  F#4 e  E4 e | A4 q |",
    "text": "Signor sia fregio del tuo cor"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1, ob 1",
    "pae": "8''-E{6EtxD8E}6-{AGF}{GFExD}/{E'B8''E}{6EtxD8E}6-{BAG}{AGFE}/{xD'B8''A}{6AtG8A}",
    "notes": "| rest e  E5 e  E5 s  D#5 s  E5 e  rest s  A5 s  G5 s  F#5 s  G5 s  F#5 s  E5 s  D#5 s | E5 s  B4 s  E5 e  E5 s  D#5 s  E5 e  rest s  B5 s  A5 s  G5 s  A5 s  G5 s  F#5 s  E5 s | D#5 s  B4 s  A5 e  A5 s  G5 s  A5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "4''F4-E4-/F4-2-/1'''C+/C+/4.C8''A{'''C''BAG}/4F4-2-/",
    "notes": "| F5 q  rest q  E5 q  rest q | F5 q  rest q  rest h | C6 w~ | C6 w~ | C6 q.  A5 e  C6 e  Bb5 e  A5 e  G5 e | F5 q  rest q  rest h |"
   }
  }
 },
 {
  "item": "RLTSK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": "''4E{6D'BAG}/q8G4A8-''E/{6.F3D}4A{6GF}/q8G{6FE8E}",
   "notes": "| E5 q  D5 s  B4 s  A4 s  G#4 s | G#4 e(g)  A4 q  rest e  E5 e | F#5 s.  D5 32nd  A5 q  G#5 s  F#5 s | G#5 e(g)  F#5 s  E5 s  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "4''E6{D'BAG}/q8E4A8-''E/6.3{FD}4A6{GF}/gG668{FED}8-E/",
    "notes": "| E5 q  D5 s  B4 s  A4 s  G#4 s | E4 e(g)  A4 q  rest e  E5 e | F#5 s.  D5 32nd  A5 q  G#5 s  F#5 s | G#5 e(g)  F#5 s  E5 s  D5 e  rest e  E5 e |"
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
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "S 1",
    "pae": "'8F6FF{FA}{A''C}/'8B4A{''6FD}/{C'A}{GB}{A''C}{'EG}/4F''C/",
    "notes": "| F4 e  F4 s  F4 s  F4 s  A4 s  A4 s  C5 s | Bb4 e  A4 q  F5 s  D5 s | C5 s  A4 s  G4 s  Bb4 s  A4 s  C5 s  E4 s  G4 s | F4 q  C5 q |",
    "text": "Sotto quel faggio ombroso"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "b",
    "pae": "8-/{'CCCC}/{,BBBB}/{AAAA}/{G6.G3F}8{EC}/",
    "notes": "| rest e | C4 e  C4 e  C4 e  C4 e | B3 e  B3 e  B3 e  B3 e | A3 e  A3 e  A3 e  A3 e | G3 e  G3 s.  F3 32nd  E3 e  C3 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
