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

## Your batch file (batch_06.json)

```json
[
 {
  "item": "VXWGW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "i",
   "pae": "4.'F8F{8.''C6D}{CDC'B}/{8AF}2''F4E/",
   "notes": "| F4 q.  F4 e  C5 e.  D5 s  C5 s  D5 s  C5 s  Bb4 s | A4 e  F4 e  F5 h  E5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8-''E4F8-{6ED}{8CD}/{E'A}{''C6DC}{'8B''6CD}{EDC'B}/",
    "notes": "| rest e  E5 e  F#5 q  rest e  E5 s  D5 s  C#5 e  D5 e | E5 e  A4 e  C#5 e  D5 s  C#5 s  B4 e  C#5 s  D5 s  E5 s  D5 s  C#5 s  B4 s |"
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
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "'4.F8F''8.{C6D}{CDC'B}/8{AF}''2F4E/",
    "notes": "| F4 q.  F4 e  C5 e.  D5 s  C5 s  D5 s  C5 s  Bb4 s | A4 e  F4 e  F5 h  E5 q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "cemb",
    "pae": "''{6FGFE}/{D'B''CD}{EFGA}{BAGF}{GFED}/{ECDE}{FGAB}'''{C''BAG}{FEDC}/6qqEr{6DxCDE}{FDnC'B}",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 s  Bb4 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s  Bb5 s  A5 s  G5 s  F5 s  G5 s  F5 s  Eb5 s  D5 s | Eb5 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s | Eb5 s(g)  D5 s  Db5 s  D5 s  Eb5 s  F5 s  D5 s  C5 s  Bb4 s |"
   }
  }
 },
 {
  "item": "GVWHT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "treble",
   "pae": "{'8B''CDEF'B}/''4GF4-/(4{8EDE};3)4D4-/",
   "notes": "| Bb4 e  C5 e  D5 e  Eb5 e  F5 e  Bb4 e | G5 q  F5 q  rest q | Eb5 e(3:2)  D5 e(3:2)  Eb5 e(3:2)  D5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "8''EEEEED/4E8-{6DC}{'BA}{GF}/4E8-{6FG}{AB}{''CD}/8EEEEED/",
    "notes": "| Eb5 e  Eb5 e  Eb5 e  Eb5 e  Eb5 e  D5 e | Eb5 q  rest e  D5 s  C5 s  Bb4 s  Ab4 s  G4 s  F4 s | Eb4 q  rest e  F4 s  G4 s  Ab4 s  Bb4 s  C5 s  D5 s | Eb5 e  Eb5 e  Eb5 e  Eb5 e  Eb5 e  D5 e |",
    "text": "Et in terra pax, hominibus bonae voluntatis"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "{8'B''CDEF'B}/4''GF-/({8EDE})4D-/({8C'B''C})4'B-/",
    "notes": "| Bb4 e  C5 e  D5 e  Eb5 e  F5 e  Bb4 e | G5 q  F5 q  rest q | Eb5 e(3:2)  D5 e(3:2)  Eb5 e(3:2)  D5 q  rest q | C5 e(3:2)  Bb4 e(3:2)  C5 e(3:2)  Bb4 q  rest q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "S solo",
    "pae": "8'D/F{6DE8F}8G/AD-B/4A{6GF}8G/{FE}D",
    "notes": "| D4 e | F#4 e  D4 s  E4 s  F#4 e  G4 e | A4 e  D4 e  rest e  B4 e | A4 q  G4 s  F#4 s  G4 e | F#4 e  E4 e  D4 e |",
    "text": "Vendetta mi grida quell'ombra diletta"
   },
   "D": {
    "clef": "G-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "ob",
    "pae": "'{8B''CDE}4.F8'B/4.''G{6FE}4.D{6ED}/",
    "notes": "| Bb4 e  C5 e  D5 e  Eb5 e  F5 q.  Bb4 e | G5 q.  F5 s  Eb5 s  D5 q.  Eb5 s  D5 s |"
   }
  }
 },
 {
  "item": "FNKJQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c/",
   "voice": "pf",
   "pae": "'4G/''C8.E6C4G8.G6E/'''4.C''6BA4GC/'B''CDE//4.F8G4A",
   "notes": "| G4 q | C5 q  E5 e.  C5 s  G5 q  G5 e.  E5 s | C6 q.  B5 s  A5 s  G5 q  C5 q | B4 q  C5 q  D5 q  E5 q | F5 q.  G5 e  A5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "ob 1",
    "pae": "{8'DEFG}/4AA''DD/EE2F/qq6EFr4E{8DC}2D/",
    "notes": "| D4 e  E4 e  F4 e  G4 e | A4 q  A4 q  D5 q  D5 q | E5 q  E5 q  F5 h | E5 s(g)  F5 s(g)  E5 q  D5 e  C5 e  D5 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "fl 2",
    "pae": "{8'G6AB}{''CDEF}8G4D8'B/{6''C'G8''EEE}",
    "notes": "| G4 e  A4 s  B4 s  C5 s  D5 s  E5 s  F#5 s  G5 e  D5 q  B4 e | C5 s  G4 s  E5 e  E5 e  E5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "'4G/''C8.{E6C}4G8.{G6E}/'''4.Ct''6{BA}4GC/'B''CDE/4.Ft8G4A",
    "notes": "| G4 q | C5 q  E5 e.  C5 s  G5 q  G5 e.  E5 s | C6 q.  B5 s  A5 s  G5 q  C5 q | B4 q  C5 q  D5 q  E5 q | F5 q.  G5 e  A5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "'4G{6FGAB}''4.C{6'BA}/{6B''DEF}{8G'B}{6(AB''C)8'B}4-/",
    "notes": "| G4 q  F#4 s  G4 s  A4 s  B4 s  C5 q.  B4 s  A4 s | B4 s  D5 s  E5 s  F#5 s  G5 e  B4 e  A4 s(3:2)  B4 s(3:2)  C5 s(3:2)  B4 e  rest q |"
   }
  }
 },
 {
  "item": "GPSHV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "i",
   "pae": "4'FAB/''C4.'B8''C/4'A''CD/2'G4''E/FD'nB/",
   "notes": "| F4 q  A4 q  Bb4 q | C5 q  Bb4 q.  C5 e | A4 q  C5 q  D5 q | G4 h  E5 q | F5 q  D5 q  B4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4.A8D8.6{BBAG}/4E8.{E6F}4GF/8{BC}2D",
    "notes": "| A5 q.  D5 e  B5 e.  B5 s  A5 e.  G5 s | E5 q  E5 e.  F#5 s  G5 q  F#5 q | B5 e  C#5 e  D5 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "keyb",
    "pae": "''C/'G''CEF/8{GFED}4CA/G'G''FD/",
    "notes": "| C5 q | G4 q  C5 q  E5 q  F5 q | G5 e  F5 e  E5 e  D5 e  C5 q  A5 q | G5 q  G4 q  F5 q  D5 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "S solo",
    "pae": "4-/=16/'2A4B/''C{8'B''C}'4A/''2C4D/E{8DE}4C/2E4F/EDC/2D4C/'2B4-/=6/",
    "notes": "| rest q | rest x16 bars | A4 h  B4 q | C#5 q  B4 e  C#5 e  A4 q | C#5 h  D5 q | E5 q  D5 e  E5 e  C#5 q | E5 h  F#5 q | E5 q  D5 q  C#5 q | D5 h  C#5 q | B4 h  rest q | rest x6 bars |",
    "text": "Jesu decus angelicum, in aure dulce canticum"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "",
    "pae": "'4GB''C/D8CD'4B/''4D8EDC'B/AG4A",
    "notes": "| G4 q  B4 q  C5 q | D5 q  C5 e  D5 e  B4 q | D5 q  E5 e  D5 e  C5 e  B4 e | A4 e  G4 e  A4 q |",
    "text": "Si dormite, si riposate"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
