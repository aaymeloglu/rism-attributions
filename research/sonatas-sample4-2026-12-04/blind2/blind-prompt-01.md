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
  "item": "RPNRK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "'4A''D{'8B''C}4D/4.C8D4EE/'A''D{'8B''C}4D/4.E8D2D/",
   "notes": "| A4 q  D5 q  B4 e  C#5 e  D5 q | C#5 q.  D5 e  E5 q  E5 q | A4 q  D5 q  B4 e  C#5 e  D5 q | E5 q.  D5 e  D5 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "{8B''C'B''C}4DD/2GD/8'{ABAB}4''CC/2AC/{8'B''CD'B2}A/i/{8B''CD'G}4FG/",
    "notes": "| B4 e  C5 e  B4 e  C5 e  D5 q  D5 q | G5 h  D5 h | A4 e  B4 e  A4 e  B4 e  C5 q  C5 q | A5 h  C5 h | B4 e  C5 e  D5 e  B4 e  A4 h | B4 e  C5 e  D5 e  B4 e  A4 h | B4 e  C5 e  D5 e  G4 e  F#4 q  G4 q |"
   },
   "B": {
    "clef": "C-3",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "A",
    "pae": "4-'8CF/EC4--8G''C/'AF4--{8CF}/{6DEFE}{DFED}{EFGF}{EGFE}/8F",
    "notes": "| rest q  C4 e  F4 e | E4 e  C4 e  rest q  rest q  G4 e  C5 e | A4 e  F4 e  rest q  rest q  C4 e  F4 e | D4 s  E4 s  F4 s  E4 s  D4 s  F4 s  E4 s  D4 s  E4 s  F4 s  G4 s  F4 s  E4 s  G4 s  F4 s  E4 s | F4 e |",
    "text": "Fuggir voglio il dio d'amor"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4FFFgA{8G6FG}/2A4F-/FFFgA{8G6FG}/2A4F-/'''2.Dq8D{C''6B'''C}/i/",
    "notes": "| F#5 q  F#5 q  F#5 q  A5 e(g)  G5 e  F#5 s  G5 s | A5 h  F#5 q  rest q | F#5 q  F#5 q  F#5 q  A5 e(g)  G5 e  F#5 s  G5 s | A5 h  F#5 q  rest q | D6 h.  D6 e(g)  C#6 e  B5 s  C#6 s | D6 h.  D6 e(g)  C#6 e  B5 s  C#6 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4'A''D8{'B''C}4D/4.C8D4EE/'A''D8{'B''C}4D/4.E8D2D/",
    "notes": "| A4 q  D5 q  B4 e  C#5 e  D5 q | C#5 q.  D5 e  E5 q  E5 q | A4 q  D5 q  B4 e  C#5 e  D5 q | E5 q.  D5 e  D5 h |"
   }
  }
 },
 {
  "item": "JHVWP",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''4AB4.A6-G/{8FE8.F6G}4EtD/AB4.A6-G/",
   "notes": "| A5 q  B5 q  A5 q.  rest s  G5 s | F#5 e  E5 e  F#5 e.  G5 s  E5 q  D5 q | A5 q  B5 q  A5 q.  rest s  G5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "=1/1''D/2D8D6DD8DD/1E/F/{8.E6D}4C8'BBBB/{8.''C6D}4E8-{6'AxG}{A''C'B''D}/",
    "notes": "| rest | D5 w | D5 h  D5 e  D5 s  D5 s  D5 e  D5 e | E5 w | F#5 w | E5 e.  D5 s  C#5 q  B4 e  B4 e  B4 e  B4 e | C#5 e.  D5 s  E5 q  rest e  A4 s  G#4 s  A4 s  C#5 s  B4 s  D5 s |",
    "text": "Gloria, in excelsis Deo et in terra pax"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "A''2E{6FEDC}/8'B-''C-D-'B-/4A''2E{6FEDC}/8'B-''C-D-'B-",
    "notes": "| A4 q  E5 h  F#5 s  E5 s  D5 s  C#5 s | B4 e  rest e  C#5 e  rest e  D5 e  rest e  B4 e  rest e | A4 q  E5 h  F#5 s  E5 s  D5 s  C#5 s | B4 e  rest e  C#5 e  rest e  D5 e  rest e  B4 e  rest e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4-''2D'4B/8-B''CD'GG-G/GGGAAA-A/8.A6A8AB{''6C'BAB}{''CDED}/{C'BAB}{''CDED} 8C6CC8C'B/BB4-",
    "notes": "| rest q  D5 h  B4 q | rest e  B4 e  C5 e  D5 e  G4 e  G4 e  rest e  G4 e | G4 e  G4 e  G4 e  A4 e  A4 e  A4 e  rest e  A4 e | A4 e.  A4 s  A4 e  B4 e  C5 s  B4 s  A4 s  B4 s  C5 s  D5 s  E5 s  D5 s | C5 s  B4 s  A4 s  B4 s  C5 s  D5 s  E5 s  D5 s  C5 e  C5 s  C5 s  C5 e  B4 e | B4 e  B4 e  rest q |",
    "text": "O sol che non mai stanco"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl princ 1",
    "pae": "2.''Cq8E{8D6C'B}/8A-G-A-B-/2.''Cq8E{8D6C'B}/8A-G-F-4-/",
    "notes": "| C5 h.  E5 e(g)  D5 e  C5 s  Bb4 s | A4 e  rest e  G4 e  rest e  A4 e  rest e  Bb4 e  rest e | C5 h.  E5 e(g)  D5 e  C5 s  Bb4 s | A4 e  rest e  G4 e  rest e  F4 e  rest e  rest q |"
   }
  }
 },
 {
  "item": "LLHVS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": "''4.Cqq6FEDr8E/4.C8E//:{GFDE}/4.C8E://",
   "notes": "| C5 q.  F5 s(g)  E5 s(g)  D5 s(g)  E5 e | C5 q.  E5 e | G5 e  F5 e  D5 e  E5 e | C5 q.  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "{'6B''D}{C'A}/8GD{6B''D}{C'A}/{G3AB}8A{''6C'B}{AxG}/{''C'B}{AxG}{''ED}{C'B}/q8B''4C",
    "notes": "| B4 s  D5 s  C5 s  A4 s | G4 e  D4 e  B4 s  D5 s  C5 s  A4 s | G4 s  A4 32nd  B4 32nd  A4 e  C5 s  B4 s  A4 s  G#4 s | C5 s  B4 s  A4 s  G#4 s  E5 s  D5 s  C5 s  B4 s | B4 e(g)  C5 q |",
    "text": "Spiegherò gli affetti miei"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "cl 1 in B|b",
    "pae": "'B8-6''qqEDCr8D/4'B8-''Dt/{FE}{CD}4/'B8-''Dt/{8FE}{CD}4/'B8-''D/8{CCCC}/{8.C3DnE}{8.33FED}/{8CCCC}/",
    "notes": "| Bb4 q  rest e  Eb5 s(g)  D5 s(g)  C5 s(g)  D5 e | Bb4 q  rest e  D5 e | F5 e  Eb5 e  C5 e  D5 e | Bb4 q  rest e  D5 e | F5 e  Eb5 e  C5 e  D5 e | Bb4 q  rest e  D5 e | C5 e  C5 e  C5 e  C5 e | C5 e.  D5 32nd  E5 32nd  F5 e.  E5 32nd  D5 32nd | C5 e  C5 e  C5 e  C5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "cl 1",
    "pae": "4'B8-qq6''EDCr8D/4'B8-8''Dt/{8FECD}/4'B8-8''Dt/{8FECD}/",
    "notes": "| Bb4 q  rest e  Eb5 s(g)  D5 s(g)  C5 s(g)  D5 e | Bb4 q  rest e  D5 e | F5 e  Eb5 e  C5 e  D5 e | Bb4 q  rest e  D5 e | F5 e  Eb5 e  C5 e  D5 e |"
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
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
