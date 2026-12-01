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
  "item": "DGDSQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "{''6BAGF}{8EC}/{'BGAF}/{''6BAGF}{8DC}/{'BGAF}/{GEGB}/{''EGFA}/{G'EGB}/{''EGFA}/",
   "notes": "| Bb5 s  Ab5 s  G5 s  F5 s  Eb5 e  C5 e | Bb4 e  G4 e  Ab4 e  F4 e | Bb5 s  Ab5 s  G5 s  F5 s  D5 e  C5 e | Bb4 e  G4 e  Ab4 e  F4 e | G4 e  Eb4 e  G4 e  Bb4 e | Eb5 e  G5 e  F5 e  Ab5 e | G5 e  Eb4 e  G4 e  Bb4 e | Eb5 e  G5 e  F5 e  Ab5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''Ct4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}6-'{G''CE}/8{D'D}{EF}/",
    "notes": "| C5 q  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s  G4 s  C5 s  E5 s | D5 e  D4 e  E4 e  F4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''EC}/{8'BA}8-{6''FD}/{8C'B}-{6''BA}/{AGGF}{FEED}/",
    "notes": "| E5 s  C#5 s | B4 e  A4 e  rest e  F#5 s  D5 s | C#5 e  B4 e  rest e  B5 s  A5 s | A5 s  G#5 s  G#5 s  F#5 s  F#5 s  E5 s  E5 s  D5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''6BAGF8EC/'BGAF/''6BAGF8EC/'BGAF/''6BAGF8EC/'BGAF/",
    "notes": "| Bb5 s  Ab5 s  G5 s  F5 s  Eb5 e  C5 e | Bb4 e  G4 e  Ab4 e  F4 e | Bb5 s  Ab5 s  G5 s  F5 s  Eb5 e  C5 e | Bb4 e  G4 e  Ab4 e  F4 e | Bb5 s  Ab5 s  G5 s  F5 s  Eb5 e  C5 e | Bb4 e  G4 e  Ab4 e  F4 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "=15/4-8-''F/({6FED})8D({6DC'B})8B/g''F({6EDC})8C-C/({6DFE})({EGF})({FGF})",
    "notes": "| rest x15 bars | rest q  rest e  F5 e | F5 s(3:2)  Eb5 s(3:2)  D5 s(3:2)  D5 e  D5 s(3:2)  C5 s(3:2)  Bb4 s(3:2)  Bb4 e | F5 e(g)  Eb5 s(3:2)  D5 s(3:2)  C5 s(3:2)  C5 e  rest e  C5 e | D5 s(3:2)  F5 s(3:2)  Eb5 s(3:2)  Eb5 s(3:2)  G5 s(3:2)  F5 s(3:2)  F5 s(3:2)  G5 s(3:2)  F5 s(3:2) |",
    "text": "Sospiri del cor mio"
   }
  }
 },
 {
  "item": "DDBNM",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''{8D6E 'G}{8FG}{ B''6C'B}{ 8AG}/{''D6E'G}{8FG}{''6DEDE}{8.Dt6E}/{6DEDE}{6.D6C'6.B''3C}{'8.A6G}4G/",
   "notes": "| D5 e  E5 s  G4 s  F#4 e  G4 e  B4 e  C5 s  B4 s  A4 e  G4 e | D5 e  E5 s  G4 s  F#4 e  G4 e  D5 s  E5 s  D5 s  E5 s  D5 e.  E5 s | D5 s  E5 s  D5 s  E5 s  D5 s.  C5 s  B4 s.  C5 32nd  A4 e.  G4 s  G4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F4E8-D/{CCDD}{EFFF}/{FFFF}{FEBB}/",
    "notes": "| F#4 q  rest e  F#4 e  E4 q  rest e  D4 e | C#4 e  C#4 e  D4 e  D4 e  E4 e  F#4 e  F#4 e  F#4 e | F#4 e  F#4 e  F#4 e  F#4 e  F#4 e  E4 e  B4 e  B4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''{D6E'G}8{FG}{B6''C'B}8{AtG}/8''{D6E'G}8{FG}6''{DEDE}8.{D6E}/",
    "notes": "| D5 e  E5 s  G4 s  F#4 e  G4 e  B4 e  C5 s  B4 s  A4 e  G4 e | D5 e  E5 s  G4 s  F#4 e  G4 e  D5 s  E5 s  D5 s  E5 s  D5 e.  E5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4C^'F''C^'F''8C^'F6-{''DC'BAG}/i/!{F3AB''6C'A}!f!{G3B''C6D'B}!f/{F3AB''6C'A}",
    "notes": "| [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s |"
   },
   "D": {
    "clef": "G+2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "1.''D2EDC'B''DC'BA1''C2'B1A",
    "notes": "| D5 semibrevis  E5 minima  D5 minima  C5 minima  B4 minima  D5 minima  C5 minima  B4 minima  A4 minima  C5 semibrevis  B4 minima  A4 semibrevis |",
    "text": "Vidit Dominus Petrum et Andream"
   }
  }
 },
 {
  "item": "CVNXV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "6/8",
   "voice": "vl 2",
   "pae": "8-/{'CEE}{,B'EE}/{CEE}{CEE}/{,B'EE}{,B'CD}/{DEE}{CEE}/",
   "notes": "| rest e | C#4 e  E4 e  E4 e  B3 e  E4 e  E4 e | C#4 e  E4 e  E4 e  C#4 e  E4 e  E4 e | B3 e  E4 e  E4 e  B3 e  C#4 e  D4 e | D4 e  E4 e  E4 e  C#4 e  E4 e  E4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "pf primo",
    "pae": "8''D/6{'B''D'B''D'BG}{A''C'A''C'AF}/4G8-4-8''D/",
    "notes": "| D5 e | B4 s  D5 s  B4 s  D5 s  B4 s  G4 s  A4 s  C5 s  A4 s  C5 s  A4 s  F#4 s | G4 q  rest e  rest q  D5 e |"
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
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "=4/4-8--''8ED/4C8E'8B{''6ED}{'6BG}/4B",
    "notes": "| rest x4 bars | rest q  rest e  rest e  E5 e  D5 e | C#5 q  E5 e  B4 e  E5 s  D5 s  B4 s  G#4 s | B4 q |",
    "text": "Deh se m'ami in tal momento"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'4B''8C/4D8D4E8E/4.D'2B''8C/4D8D{EF}G/4E8D",
    "notes": "| B4 q  C5 e | D5 q  D5 e  E5 q  E5 e | D5 q.  B4 h  C5 e | D5 q  D5 e  E5 e  F#5 e  G5 e | E5 q  D5 e |",
    "text": "L'autre jour le biau Colas"
   }
  }
 },
 {
  "item": "PXHRB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "i",
   "pae": "''4bD/CC'BnB/''C-2(G)/A4GA/",
   "notes": "| Db5 q | C5 q  C5 q  Bb4 q  B4 q | C5 q  rest q  G5 h | A5 h  G5 q  A5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "(8'DFE)(8DFE)(8DFA)(8''DDD)/(8'DFE)(8DFE)",
    "notes": "| D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  A4 e(3:2)  D5 e(3:2)  D5 e(3:2)  D5 e(3:2) | D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C2C4C+/C2C4C+/C{8.Dt3CD}4E{,6G'CEG}/8qG4.F{6GF}",
    "notes": "| C4 q  C4 h  C4 q~ | C4 q  C4 h  C4 q~ | C4 q  D4 e.  C4 32nd  D4 32nd  E4 q  G3 s  C4 s  E4 s  G4 s | G4 e(g)  F4 q.  G4 s  F4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "8'A/{8.''E6F}{8EDCE}-'A/{6GBA''C}{'B''DCE}8qE{DC}-'A/",
    "notes": "| A4 e | E5 e.  F#5 s  E5 e  D5 e  C#5 e  E5 e  rest e  A4 e | G#4 s  B4 s  A4 s  C#5 s  B4 s  D5 s  C#5 s  E5 s  E5 e(g)  D5 e  C#5 e  rest e  A4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'FGFG}{AbBAB}{''CDCD}{CDCD}/{CDCD}",
    "notes": "| F4 s  G4 s  F4 s  G4 s  A4 s  A#4 s  A4 s  A#4 s  C5 s  D5 s  C5 s  D5 s  C5 s  D5 s  C5 s  D5 s | C5 s  D5 s  C5 s  D5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
