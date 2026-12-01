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
  "item": "KJHDD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''4.G8D{'''DC''BA}/4.8GDAD/",
   "notes": "| G5 q.  D5 e  D6 e  C6 e  B5 e  A5 e | G5 q.  D5 e  A5 q.  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "fl",
    "pae": "'''4.C''8B/{AAGtF}/4GC4.F8F/4.8B'''C''AtB/2Gt+{8GEAE}/",
    "notes": "| C6 q.  Bb5 e | A5 e  A5 e  G5 e  F5 e | G5 q  C5 q  F5 q.  F5 e | Bb5 q.  C6 e  A5 q.  Bb5 e | G5 h~  G5 e  E5 e  A5 e  E5 e |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "B solo",
    "pae": "2-/=23/2(-)4,BB/4.8BA4GF/E-FG/AB{8.6'C,B}{AG}/4F-2-/",
    "notes": "| rest h | rest x23 bars | rest h  Bb3 q  Bb3 q | Bb3 q.  Ab3 e  G3 q  F3 q | Eb3 q  rest q  F3 q  G3 q | Ab3 q  Bb3 q  C4 e.  Bb3 s  Ab3 e.  G3 s | F3 q  rest q  rest h |",
    "text": "La più gran bestialità"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.G8D{'''DC''BA}/4.G8D4.A8D//",
    "notes": "| G5 q.  D5 e  D6 e  C6 e  B5 e  A5 e | G5 q.  D5 e  A5 q.  D5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.G8D{'''DC''BA}/4.G8D4.A8D/4.B8D{'''DC''BA}/{GDGD}2E/",
    "notes": "| G5 q.  D5 e  D6 e  C6 e  B5 e  A5 e | G5 q.  D5 e  A5 q.  D5 e | B5 q.  D5 e  D6 e  C6 e  B5 e  A5 e | G5 e  D5 e  G5 e  D5 e  E5 h |"
   }
  }
 },
 {
  "item": "WFVHW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "4''F6-{DC'B}4AG/8{F''A}6-{'BAG}4FE/",
   "notes": "| F#5 q  rest s  D5 s  C#5 s  B4 s  A4 q  G4 q | F#4 e  A5 e  rest s  B4 s  A4 s  G4 s  F#4 q  E4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "{''8.Ft3EF}{8AFED}/q4C2'B4A/{8.Bt3AB}{8''D'BAG}/q4F2E4F/",
    "notes": "| F5 e.  E5 32nd  F5 32nd  A5 e  F5 e  E5 e  D5 e | C5 q(g)  Bb4 h  A4 q | Bb4 e.  A4 32nd  Bb4 32nd  D5 e  Bb4 e  A4 e  G4 e | F4 q(g)  E4 h  F4 q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "org",
    "pae": "''4C{'6BAGF}{''8DC}4-/C{'6BAGF}{8nEF}4-/",
    "notes": "| C5 q  Bb4 s  Ab4 s  G4 s  F4 s  Db5 e  C5 e  rest q | C5 q  Bb4 s  Ab4 s  G4 s  F4 s  E4 e  F4 e  rest q |"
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
    "time_signature": "c",
    "voice": "arp (cemb, pf)",
    "pae": "{''8BBBB}4.B{6AG}/{8FFFF}4F{6FEDC}/{'8BBBB}4.B{6AG}/{8FD}",
    "notes": "| Bb5 e  Bb5 e  Bb5 e  Bb5 e  Bb5 q.  A5 s  G5 s | F5 e  F5 e  F5 e  F5 e  F5 q  F5 s  Eb5 s  D5 s  C5 s | Bb4 e  Bb4 e  Bb4 e  Bb4 e  Bb4 q.  A4 s  G4 s | F4 e  D4 e |"
   }
  }
 },
 {
  "item": "ZWLQS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "ob 1",
   "pae": "2''DD/2.D8FF/{FGGG}{xGAAA}/xAB",
   "notes": "| D5 h  D5 h | D5 h.  F#5 e  F#5 e | F#5 e  G5 e  G5 e  G5 e  G#5 e  A5 e  A5 e  A5 e | A#5 e  B5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''F{8'DF}{EG,A'C}/4D''AGE/F(8{'DEF};3)({EFG})({,AB'C})/4D(8{''AAA};3)({GGG})({EEE})/",
    "notes": "| F#5 q  D4 e  F#4 e  E4 e  G4 e  A3 e  C#4 e | D4 q  A5 q  G5 q  E5 q | F#5 q  D4 e(3:2)  E4 e(3:2)  F#4 e(3:2)  E4 e(3:2)  F#4 e(3:2)  G4 e(3:2)  A3 e(3:2)  B3 e(3:2)  C#4 e(3:2) | D4 q  A5 e(3:2)  A5 e(3:2)  A5 e(3:2)  G5 e(3:2)  G5 e(3:2)  G5 e(3:2)  E5 e(3:2)  E5 e(3:2)  E5 e(3:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "cl 1",
    "pae": "2''EE/2.E8GG/{GAAA}{nABBB}/",
    "notes": "| Eb5 h  Eb5 h | Eb5 h.  G5 e  G5 e | G5 e  Ab5 e  Ab5 e  Ab5 e  A5 e  Bb5 e  Bb5 e  Bb5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "fl 1",
    "pae": "2''DD/2.D{8FF}/{FG}{GG}{xGA}{AA}/{xAB}",
    "notes": "| D5 h  D5 h | D5 h.  F#5 e  F#5 e | F#5 e  G5 e  G5 e  G5 e  G#5 e  A5 e  A5 e  A5 e | A#5 e  B5 e |"
   },
   "D": {
    "clef": "C-3",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "vla",
    "pae": "!8{,B'D,B'D}!f/i/!{EGEG}!f/!{DFDF}!f/",
    "notes": "| Bb3 e  D4 e  Bb3 e  D4 e  Bb3 e  D4 e  Bb3 e  D4 e | Bb3 e  D4 e  Bb3 e  D4 e  Bb3 e  D4 e  Bb3 e  D4 e | Eb4 e  G4 e  Eb4 e  G4 e  Eb4 e  G4 e  Eb4 e  G4 e | D4 e  F4 e  D4 e  F4 e  D4 e  F4 e  D4 e  F4 e |"
   }
  }
 },
 {
  "item": "CSHZF",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3",
   "voice": "vl 1",
   "pae": "{8'AB}{''C'A}/2''E4E/AAB/{8xGxFEDE'B}/4''C",
   "notes": "| A4 e  B4 e  C5 e  A4 e | E5 h  E5 q | A5 q  A5 q  B5 q | G#5 e  F#5 e  E5 e  D5 e  E5 e  B4 e | C5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "{''8G6FE}{DEDC}{'B''C'BA}{GABG}/''4.D8D4.G8G/4.A{6GA}{8B6AG}{FGFE}/",
    "notes": "| G5 e  F5 s  Eb5 s  D5 s  Eb5 s  D5 s  C5 s  Bb4 s  C5 s  Bb4 s  A4 s  G4 s  A4 s  Bb4 s  G4 s | D5 q.  D5 e  G5 q.  G5 e | A5 q.  G5 s  A5 s  Bb5 e  A5 s  G5 s  F5 s  G5 s  F5 s  Eb5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "{6AGFE}4/D'''DD/DC{6''EDC'B}4/A''GG/",
    "notes": "| A4 s  G4 s  F#4 s  E4 s | D4 q  D6 q  D6 q | D6 q  C#6 q  E5 s  D5 s  C#5 s  B4 s | A4 q  G5 q  G5 q |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "B",
    "pae": "4-8,DEFD/2A4A/'D4.D8E/xC,nBAGAE/",
    "notes": "| rest q  D3 e  E3 e  F3 e  D3 e | A3 h  A3 q | D4 q  D4 q.  E4 e | Db4 e  B3 e  A3 e  G3 e  A3 e  E3 e |",
    "text": "Chanter mille fois"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "B",
    "pae": "4.,,E8xFGEBB/4,EEF8FF/{6GFGA}{B'C,AB}{GD,,B,C}{DC,,BA}/",
    "notes": "| E2 q.  F#2 e  G2 e  E2 e  B2 e  B2 e | E3 q  E3 q  F#3 q  F#3 e  F#3 e | G3 s  F#3 s  G3 s  A3 s  B3 s  C4 s  A3 s  B3 s  G3 s  D3 s  B2 s  C3 s  D3 s  C3 s  B2 s  A2 s |",
    "text": "In deserto juxta torrentem"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
