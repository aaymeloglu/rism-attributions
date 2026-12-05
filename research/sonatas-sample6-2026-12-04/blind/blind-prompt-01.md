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
  "item": "VKNKT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "{''8C'8.E}{6DFE}/{EDDC}8C-/{E8.G}{6FAG}/{GFFE}8E-/",
   "notes": "| C5 e  E4 e.  D4 s  F4 s  E4 s | E4 s  D4 s  D4 s  C4 s  C4 e  rest e | E4 e  G4 e.  F4 s  A4 s  G4 s | G4 s  F4 s  F4 s  E4 s  E4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "''8{C'8.E}{6DFE}/{EDDC}8C-/{E8.G}{6FAG}/{GFFE}8E-/",
    "notes": "| C5 e  E4 e.  D4 s  F4 s  E4 s | E4 s  D4 s  D4 s  C4 s  C4 e  rest e | E4 e  G4 e.  F4 s  A4 s  G4 s | G4 s  F4 s  F4 s  E4 s  E4 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "!''8G{6BA}{8GF}/{G,B'CD}/!f",
    "notes": "| G5 e  B5 s  A5 s  G5 e  F#5 e | G5 e  B3 e  C4 e  D4 e | rest |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "b",
    "pae": "8-/{'CCCC}/{,BBBB}/{AAAA}/{G6.G3F}8{EC}/",
    "notes": "| rest e | C4 e  C4 e  C4 e  C4 e | B3 e  B3 e  B3 e  B3 e | A3 e  A3 e  A3 e  A3 e | G3 e  G3 s.  F3 32nd  E3 e  C3 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "S 1",
    "pae": "'8F6FF{FA}{A''C}/'8B4A{''6FD}/{C'A}{GB}{A''C}{'EG}/4F''C/",
    "notes": "| F4 e  F4 s  F4 s  F4 s  A4 s  A4 s  C5 s | Bb4 e  A4 q  F5 s  D5 s | C5 s  A4 s  G4 s  Bb4 s  A4 s  C5 s  E4 s  G4 s | F4 q  C5 q |",
    "text": "Sotto quel faggio ombroso"
   }
  }
 },
 {
  "item": "DBTTW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl",
   "pae": "4-DFA/''D{8F6AF}4D{8'A6''D'A}/",
   "notes": "| rest q  D4 q  F#4 q  A4 q | D5 q  F#5 e  A5 s  F#5 s  D5 q  A4 e  D5 s  A4 s |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "pf",
    "pae": ",({8A'CE})%G-2 ({'8A''CE})({C'AE})({AEC})/",
    "notes": "| A3 e(3:2)  C#4 e(3:2)  E4 e(3:2)  A4 e(3:2)  C#5 e(3:2)  E5 e(3:2)  C#5 e(3:2)  A4 e(3:2)  E4 e(3:2)  A4 e(3:2)  E4 e(3:2)  C#4 e(3:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "pf",
    "pae": "{(,8A'CE)}{(A''CE)}{(C'AE)}{(AEC)}/(8-{,B'D}){(EGB)}{(''E'BG)}{(BGD)}/",
    "notes": "| A3 e(3:2)  C#4 e(3:2)  E4 e(3:2)  A4 e(3:2)  C#5 e(3:2)  E5 e(3:2)  C#5 e(3:2)  A4 e(3:2)  E4 e(3:2)  A4 e(3:2)  E4 e(3:2)  C#4 e(3:2) | rest e(3:2)  B3 e(3:2)  D4 e(3:2)  E4 e(3:2)  G#4 e(3:2)  B4 e(3:2)  E5 e(3:2)  B4 e(3:2)  G#4 e(3:2)  B4 e(3:2)  G#4 e(3:2)  D4 e(3:2) |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{6''AECE}{'A''C'BA}{BExGB}{''ExGFE}/{AxGFG}{AFBA}",
    "notes": "| A5 s  E5 s  C#5 s  E5 s  A4 s  C#5 s  B4 s  A4 s  B4 s  E4 s  G#4 s  B4 s  E5 s  G#5 s  F#5 s  E5 s | A5 s  G#5 s  F#5 s  G#5 s  A5 s  F#5 s  B5 s  A5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6'D/4DFA''D/2F4D8.-6'D/4DFA{8.''D6F}/2A4F8.-",
    "notes": "| D4 s | D4 q  F#4 q  A4 q  D5 q | F#5 h  D5 q  rest e.  D4 s | D4 q  F#4 q  A4 q  D5 e.  F#5 s | A5 h  F#5 q  rest e. |"
   }
  }
 },
 {
  "item": "ZFLDG",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bBE",
   "time_signature": "3/8",
   "voice": "pf",
   "pae": "{6'B''D8FF}/{3EF6G8F}-/{8B6AGFE}/{DEDC8'B}/",
   "notes": "| Bb4 s  D5 s  F5 e  F5 e | Eb5 32nd  F5 32nd  G5 s  F5 e  rest e | Bb5 e  A5 s  G5 s  F5 s  Eb5 s | D5 s  Eb5 s  D5 s  C5 s  Bb4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/8",
    "voice": "vl",
    "pae": "{6'B''D8FF}/{3EF6G}8F-/{8B6AGFE}/{DEDC8'B}/{6'A''C8FF}/{6'B''D8G}",
    "notes": "| Bb4 s  D5 s  F5 e  F5 e | Eb5 32nd  F5 32nd  G5 s  F5 e  rest e | Bb5 e  A5 s  G5 s  F5 s  Eb5 s | D5 s  Eb5 s  D5 s  C5 s  Bb4 e | A4 s  C5 s  F5 e  F5 e | Bb4 s  D5 s  G5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/8",
    "voice": "vl princ",
    "pae": "{8''D6C'BAG}/{8''F6EDC'B}/{8''A6GFED}/8C4'A/{6F''D'D''D'E''D}/i/{8'F6GFED}/8A4,A/",
    "notes": "| D5 e  C#5 s  B4 s  A4 s  G4 s | F#5 e  E5 s  D5 s  C#5 s  B4 s | A5 e  G5 s  F#5 s  E5 s  D5 s | C#5 e  A4 q | F#4 s  D5 s  D4 s  D5 s  E4 s  D5 s | F#4 s  D5 s  D4 s  D5 s  E4 s  D5 s | F#4 e  G4 s  F#4 s  E4 s  D4 s | A4 e  A3 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/8",
    "voice": "mandoline",
    "pae": "{8'DGB}/{8.A3B''C}8'B/{GB''D}/{8.C3DE}8D/{6GDDCC'B}/{''ECC'BBA}/",
    "notes": "| D4 e  G4 e  B4 e | A4 e.  B4 32nd  C5 32nd  B4 e | G4 e  B4 e  D5 e | C5 e.  D5 32nd  E5 32nd  D5 e | G5 s  D5 s  D5 s  C5 s  C5 s  B4 s | E5 s  C5 s  C5 s  B4 s  B4 s  A4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/8",
    "voice": "pf",
    "pae": "{'6B''D8FF}/{3EF6G}8F-/{B6AGFE}/",
    "notes": "| Bb4 s  D5 s  F5 e  F5 e | Eb5 32nd  F5 32nd  G5 s  F5 e  rest e | Bb5 e  A5 s  G5 s  F5 s  Eb5 s |"
   }
  }
 },
 {
  "item": "BSPNL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "cemb",
   "pae": "8-'A/4.A8A''4D/F4.E8G/2F4D/",
   "notes": "| rest e  A4 e | A4 q.  A4 e  D5 q | F5 q  E5 q.  G5 e | F5 h  D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "S coro",
    "pae": "4.''E8'G/4AA/4.''F'8A/8.G6G4G/''4C+{6CE}DF/4E+{6ED}{C'B}/gB4.A8G/gG4G-/",
    "notes": "| Eb5 q.  G4 e | Ab4 q  Ab4 q | F5 q.  Ab4 e | G4 e.  G4 s  G4 q | C5 q~  C5 s  Eb5 s  D5 s  F5 s | Eb5 q~  Eb5 s  D5 s  C5 s  Bb4 s | Bb4 e(g)  Ab4 q.  G4 e | G4 e(g)  G4 q  rest q |",
    "text": "Sanctus Dominus Deus Sabaoth"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "S coro",
    "pae": "''4.E'8G/4AA/''4.F'8A/8.G6G4G/''4C+{6CE}DF/4E{6ED}{C'B}/4.A8G/gG4F-/",
    "notes": "| Eb5 q.  G4 e | Ab4 q  Ab4 q | F5 q.  Ab4 e | G4 e.  G4 s  G4 q | C5 q~  C5 s  Eb5 s  D5 s  F5 s | Eb5 q  Eb5 s  D5 s  C5 s  Bb4 s | Ab4 q.  G4 e | G4 e(g)  F4 q  rest q |",
    "text": "Sanctus Dominus Deus Sabaoth"
   },
   "C": {
    "clef": "G-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "8-'A/4.A8A4''D/F4.E8G/2F4D/'''D",
    "notes": "| rest e  A4 e | A4 q.  A4 e  D5 q | F5 q  E5 q.  G5 e | F5 h  D5 q | D6 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6-''{AAA}{ABBA}{GGGG}{GAAG}/{FFFF}{FGGF}{E'AAA}{''DFEG}/{FDDD}{FAGB}{AGFG}{AGFG}/8{A6GF}8.{E6D}4D-/",
    "notes": "| rest s  A5 s  A5 s  A5 s  A5 s  Bb5 s  Bb5 s  A5 s  G5 s  G5 s  G5 s  G5 s  G5 s  A5 s  A5 s  G5 s | F5 s  F5 s  F5 s  F5 s  F5 s  G5 s  G5 s  F5 s  E5 s  A4 s  A4 s  A4 s  D5 s  F5 s  E5 s  G5 s | F5 s  D5 s  D5 s  D5 s  F5 s  A5 s  G5 s  Bb5 s  A5 s  G5 s  F5 s  G5 s  A5 s  G5 s  F5 s  G5 s | A5 e  G5 s  F5 s  E5 e.  D5 s  D5 q  rest q |"
   }
  }
 },
 {
  "item": "NKVZN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "6/8",
   "voice": "i",
   "pae": "''4E'8E4F8G/4F8G4A8G/''4E'8G4A8B/4A8B''4C'8B/",
   "notes": "| Eb5 q  Eb4 e  F4 q  G4 e | F4 q  G4 e  Ab4 q  G4 e | Eb5 q  G4 e  Ab4 q  Bb4 e | Ab4 q  Bb4 e  C5 q  Bb4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "488888.3344''A-{'AB''C}/{'B''CD}C-/A-{CDE}/{DEF}E-/",
    "notes": "| A5 q  rest e  A4 e  B4 e  C#5 e | B4 e.  C#5 32nd  D5 32nd  C#5 q  rest q | A5 q  rest e  C#5 e  D5 e  E5 e | D5 e.  E5 32nd  F#5 32nd  E5 q  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "''4E'8E4F8G/4F8G4A8G/''4E'8G4A8B/4A8B''4C'8B/",
    "notes": "| Eb5 q  Eb4 e  F4 q  G4 e | F4 q  G4 e  Ab4 q  G4 e | Eb5 q  G4 e  Ab4 q  Bb4 e | Ab4 q  Bb4 e  C5 q  Bb4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "''4E'8E4F8G/4F8G4A8G/''4E'8G4A8B/4A8B''4C'8B/",
    "notes": "| Eb5 q  Eb4 e  F4 q  G4 e | F4 q  G4 e  Ab4 q  G4 e | Eb5 q  G4 e  Ab4 q  Bb4 e | Ab4 q  Bb4 e  C5 q  Bb4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4''E8'E4F8G/4F8G4A8G/4''E8'G4A8B/",
    "notes": "| Eb5 q  Eb4 e  F4 q  G4 e | F4 q  G4 e  Ab4 q  G4 e | Eb5 q  G4 e  Ab4 q  Bb4 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
