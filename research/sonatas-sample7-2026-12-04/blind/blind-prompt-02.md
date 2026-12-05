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
  "item": "PQQZL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "treble",
   "pae": "''8F/{8D6C'B}{''8C'6BA}{8B''6CD}{6EFGA}/8B4F8B{8GtF}8-8B/",
   "notes": "| F5 e | D5 e  C5 s  Bb4 s  C5 e  Bb4 s  A4 s  Bb4 e  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s | Bb5 e  F5 q  Bb5 e  G5 e  F5 e  rest e  Bb5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "5-{'DEFGAB''C}/{8D6DD}{8DD}{D'A}{FD}/{A6AA}{8A''D}'4.At",
    "notes": "| rest 64th  D4 64th  E4 64th  F#4 64th  G4 64th  A4 64th  B4 64th  C#5 64th | D5 e  D5 s  D5 s  D5 e  D5 e  D5 e  A4 e  F#4 e  D4 e | A4 e  A4 s  A4 s  A4 e  D5 e  A4 q. |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{6'D3EFGAB''C}/4D{8.6DD}4DD/D'AF{6DEFG}/4A8.6{AA}4A''D/'A8.6{,AA}4A''E/",
    "notes": "| D4 s  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q  D5 q | A4 q  A3 e.  A3 s  A3 q  E5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C8-{3'CDEF}4G8.-3{GAB}/{''8CC'BA}4G4-/,4A8-{3AB'CD}'4E8.-3{EFG}/",
    "notes": "| C4 q  rest e  C4 32nd  D4 32nd  E4 32nd  F4 32nd  G4 q  rest e.  G4 32nd  A4 32nd  B4 32nd | C5 e  C5 e  B4 e  A4 e  G4 q  rest q | A3 q  rest e  A3 32nd  B3 32nd  C4 32nd  D4 32nd  E4 q  rest e.  E4 32nd  F4 32nd  G4 32nd |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl",
    "pae": "8''F/{D6C'B}{8''C6'BA}{8B6''CD}{EFGA}/8B4F8B{GF}-B/",
    "notes": "| F5 e | D5 e  C5 s  Bb4 s  C5 e  Bb4 s  A4 s  Bb4 e  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s | Bb5 e  F5 q  Bb5 e  G5 e  F5 e  rest e  Bb5 e |"
   }
  }
 },
 {
  "item": "NQSLT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "2/4",
   "voice": "treble",
   "pae": "{''8DD}(8{6DCD};3)(8{6EDC};3)/{8D'xF}4G/(8{6AB''C};3)(8{6CDE};3){8.D6C}/",
   "notes": "| D5 e  D5 e  D5 s(3:2)  C5 s(3:2)  D5 s(3:2)  Eb5 s(3:2)  D5 s(3:2)  C5 s(3:2) | D5 e  Gb4 e  G4 q | A4 s(3:2)  Bb4 s(3:2)  C5 s(3:2)  C5 s(3:2)  D5 s(3:2)  Eb5 s(3:2)  D5 e.  C5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "8''F'B''GF/4.E6FG/8FEDC/",
    "notes": "| F#5 e  B4 e  G5 e  F#5 e | E5 q.  F#5 s  G5 s | F#5 e  E5 e  D5 e  C#5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8D/4B{6''DC'BA}/{8.''D6'B}{G''GFE}/{DC'BA}q''C6.3{'BAB''C}/4'B8{AD}/",
    "notes": "| D4 e | B4 q  D5 s  C5 s  B4 s  A4 s | D5 e.  B4 s  G4 s  G5 s  F#5 s  E5 s | D5 s  C5 s  B4 s  A4 s  C5 s(g)  B4 s.  A4 32nd  B4 s.  C5 32nd | B4 q  A4 e  D4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "{8''DD}({6DCD})({EDC})/{8D'xF}4G/({6AB''C})({CDE}){8.D6C}/",
    "notes": "| D5 e  D5 e  D5 s(3:2)  C5 s(3:2)  D5 s(3:2)  Eb5 s(3:2)  D5 s(3:2)  C5 s(3:2) | D5 e  Gb4 e  G4 q | A4 s(3:2)  Bb4 s(3:2)  C5 s(3:2)  C5 s(3:2)  D5 s(3:2)  Eb5 s(3:2)  D5 e.  C5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 2",
    "pae": "$xFC -/{8FEFG}/4F{8EG}/{8FEFG}/4F{8EG}/4FG/2A/{8AGGF}/4F8E-/",
    "notes": "| rest q | F#4 e  E4 e  F#4 e  G4 e | F#4 q  E4 e  G4 e | F#4 e  E4 e  F#4 e  G4 e | F#4 q  E4 e  G4 e | F#4 q  G4 q | A4 h | A4 e  G4 e  G4 e  F#4 e | F#4 q  E4 e  rest e |"
   }
  }
 },
 {
  "item": "TMHKG",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "{6'BAB''C}/4'B''GD'B/''C'A--/{8''AGFE}{DC'BA}/4B''DG-/",
   "notes": "| B4 s  A4 s  B4 s  C5 s | B4 q  G5 q  D5 q  B4 q | C5 q  A4 q  rest q  rest q | A5 e  G5 e  F#5 e  E5 e  D5 e  C5 e  B4 e  A4 e | B4 q  D5 q  G5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{6''GFED}{C'BAG}q4G2A/{6''FExDxC}{'BAGF}q4F2G/",
    "notes": "| G5 s  F#5 s  E5 s  D5 s  C5 s  B4 s  A4 s  G4 s  G4 q(g)  A4 h | F#5 s  E5 s  D#5 s  C#5 s  B4 s  A4 s  G4 s  F#4 s  F#4 q(g)  G4 h |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "org",
    "pae": "{8''D6C'B}{8AG}{FDD''D}/4'AB{8.6''CD}{8EF}/2E",
    "notes": "| D5 e  C#5 s  B4 s  A4 e  G4 e  F#4 e  D4 e  D4 e  D5 e | A4 q  B4 q  C#5 e.  D5 s  E5 e  F#5 e | E5 h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "arp (cemb, pf)",
    "pae": "{''8BBBB}4.B{6AG}/{8FFFF}4F{6FEDC}/{'8BBBB}4.B{6AG}/{8FD}",
    "notes": "| Bb5 e  Bb5 e  Bb5 e  Bb5 e  Bb5 q.  A5 s  G5 s | F5 e  F5 e  F5 e  F5 e  F5 q  F5 s  Eb5 s  D5 s  C5 s | Bb4 e  Bb4 e  Bb4 e  Bb4 e  Bb4 q.  A4 s  G4 s | F4 e  D4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "org",
    "pae": "{6'BAB''C}/4'B''GD'B/''C'A2-/{8''AGFE}{DC'BA}/4B''DG-/D'G{8''GFED}/",
    "notes": "| B4 s  A4 s  B4 s  C5 s | B4 q  G5 q  D5 q  B4 q | C5 q  A4 q  rest h | A5 e  G5 e  F#5 e  E5 e  D5 e  C5 e  B4 e  A4 e | B4 q  D5 q  G5 q  rest q | D5 q  G4 q  G5 e  F#5 e  E5 e  D5 e |"
   }
  }
 },
 {
  "item": "XCRLV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "{6''xABGF}{8EE}/g'B4''G8E-/{6xABGF}",
   "notes": "| A#5 s  B5 s  G5 s  F#5 s  E5 e  E5 e | B4 e(g)  G5 q  E5 e  rest e | A#5 s  B5 s  G5 s  F#5 s |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "b",
    "pae": "8-/{'CCCC}/{,BBBB}/{AAAA}/{G6.G3F}8{EC}/",
    "notes": "| rest e | C4 e  C4 e  C4 e  C4 e | B3 e  B3 e  B3 e  B3 e | A3 e  A3 e  A3 e  A3 e | G3 e  G3 s.  F3 32nd  E3 e  C3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "{6''xABGF}8{EE}/'gB48''GE8-/6{xABGF}8{EE}8/'gB488''GE-/{6B'''C''AG}8{FF}488/AF-/{6FGBG}8E-/4.8'B''xD/8E",
    "notes": "| A#5 s  B5 s  G5 s  F#5 s  E5 e  E5 e | B4 e(g)  G5 q  E5 e  rest e | A#5 s  B5 s  G5 s  F#5 s  E5 e  E5 e | B4 e(g)  G5 q  E5 e  rest e | B5 s  C6 s  A5 s  G5 s  F#5 e  F#5 e | A5 q  F#5 e  rest e | F#5 s  G5 s  B5 s  G5 s  E5 e  rest e | B4 q.  D#5 e | E5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8''G/{8.Gt3FE}{8DD}/{8.D3ED}{8C'B}/{6BA''C'A}{AGGF}/4G-/",
    "notes": "| G5 e | G5 e.  F#5 32nd  E5 32nd  D5 e  D5 e | D5 e.  E5 32nd  D5 32nd  C5 e  B4 e | B4 s  A4 s  C5 s  A4 s  A4 s  G4 s  G4 s  F#4 s | G4 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "clav",
    "pae": "{8BB}/4''E{6qqFEr}{8DE}/{nEF}{'BB}/4''F{6qqGFr}{8EF}/{xFG}{EE}/4A{8.6GA}/8qG4F{8EE}/4A",
    "notes": "| Bb4 e  Bb4 e | Eb5 q  F5 s(g)  Eb5 s(g)  D5 e  Eb5 e | E5 e  F5 e  Bb4 e  Bb4 e | F5 q  G5 s(g)  F5 s(g)  Eb5 e  F5 e | Gb5 e  G5 e  Eb5 e  Eb5 e | Ab5 q  G5 e.  Ab5 s | G5 e(g)  F5 q  Eb5 e  Eb5 e | Ab5 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
