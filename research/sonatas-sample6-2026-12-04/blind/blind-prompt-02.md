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
  "item": "TMWZF",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c/",
   "voice": "pf",
   "pae": "''2D+{8DFEC}/'2B4F{8GA}/4B",
   "notes": "| D5 h~  D5 e  F5 e  Eb5 e  C5 e | Bb4 h  F4 q  G4 e  A4 e | Bb4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "pf",
    "pae": "''2D+{8DFEC}/'2B4F{8GA}/4BB''CD/",
    "notes": "| D5 h~  D5 e  F5 e  Eb5 e  C5 e | Bb4 h  F4 q  G4 e  A4 e | Bb4 q  Bb4 q  C5 q  D5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "{8.'F6E8F}{8.A6G8E}/4.D8{,AB'C}/{8.D6C8E}{8.F6E8xG}/4.A+4A",
    "notes": "| F#4 e.  E4 s  F#4 e  A4 e.  G4 s  E4 e | D4 q.  A3 e  B3 e  C#4 e | D4 e.  C#4 s  E4 e  F#4 e.  E4 s  G#4 e | A4 q.~  A4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "8-{'GAB''CD}/6{EDEF}{8EGFD}/{C'GAB''CD}/",
    "notes": "| rest e  G4 e  A4 e  B4 e  C5 e  D5 e | E5 s  D5 s  E5 s  F5 s  E5 e  G5 e  F5 e  D5 e | C5 e  G4 e  A4 e  B4 e  C5 e  D5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "org",
    "pae": "{8'B''D}{C'A}/G6-D{EFGA}/4.B8''C/4D'B/",
    "notes": "| B4 e  D5 e  C5 e  A4 e | G4 e  rest s  D4 s  E4 s  F#4 s  G4 s  A4 s | B4 q.  C5 e | D5 q  B4 q |"
   }
  }
 },
 {
  "item": "CNQJS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "''{6FnEFG8F}{8FB'''D}/''{6FnEFG8F}{FB'''D}/''{6FnEFG8F}{8F'''CbE}/",
   "notes": "| F5 s  E5 s  F5 s  G5 s  F5 e  F5 e  Bb5 e  D6 e | F5 s  E5 s  F5 s  G5 s  F5 e  F5 e  Bb5 e  D6 e | F5 s  E5 s  F5 s  G5 s  F5 e  F5 e  C6 e  Eb6 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "{''6FnEFG8F}{FB'''D}/{''6FnEFG8F}{FB'''D}/",
    "notes": "| F5 s  E5 s  F5 s  G5 s  F5 e  F5 e  Bb5 e  D6 e | F5 s  E5 s  F5 s  G5 s  F5 e  F5 e  Bb5 e  D6 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "{8.''F6G8F}{FB'''D}/8''F4Et{6DFFBB'''D}/",
    "notes": "| F5 e.  G5 s  F5 e  F5 e  Bb5 e  D6 e | F5 e  Eb5 q  D5 s  F5 s  F5 s  Bb5 s  Bb5 s  D6 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "fl",
    "pae": "8'A/!{''DCD}!f/i/{EDE}{EAC}/4.D",
    "notes": "| A4 e | D5 e  C#5 e  D5 e  D5 e  C#5 e  D5 e | D5 e  C#5 e  D5 e  D5 e  C#5 e  D5 e | E5 e  D5 e  E5 e  E5 e  A5 e  C#5 e | D5 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'8E4G8A/4B8A4G8F/4.E''8ExDE/{FE}nD4.xC/'4B",
    "notes": "| E4 e  G4 q  A4 e | B4 q  A4 e  G4 q  F#4 e | E4 q.  E5 e  D#5 e  E5 e | F#5 e  E5 e  D5 e  C#5 q. | B4 q |",
    "text": "Personne comme ce garçon"
   }
  }
 },
 {
  "item": "GTFQX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "''{8C'6A}6-{8A6F}6-/{8FG}A8-/{8B''6G}6-{'8A''6F}6-/",
   "notes": "| C5 e  A4 s  rest s  A4 e  F4 s  rest s | F4 e  G4 e  A4 e  rest e | Bb4 e  G5 s  rest s  A4 e  F5 s  rest s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''8D/D4G{6EC}/8D4G{6EC}/{8D6EC}{8D6EC}/{D'BAG}''4C/{'6B''xCCD}",
    "notes": "| D5 e | D5 e  G5 q  E5 s  C5 s | D5 e  G5 q  E5 s  C5 s | D5 e  E5 s  C5 s  D5 e  E5 s  C5 s | D5 s  B4 s  A4 s  G4 s  C5 q | B4 s  C#5 s  C#5 s  D5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8'G/{8''C3CEGE}6{CCCC}/{8.D3EF}{8ED}/{EC}-'G/8{''C3CEGE}{6CCCC}/{8.A3GF}{8ED}/{EC}",
    "notes": "| G4 e | C5 e  C5 32nd  E5 32nd  G5 32nd  E5 32nd  C5 s  C5 s  C5 s  C5 s | D5 e.  E5 32nd  F5 32nd  E5 e  D5 e | E5 e  C5 e  rest e  G4 e | C5 e  C5 32nd  E5 32nd  G5 32nd  E5 32nd  C5 s  C5 s  C5 s  C5 s | A5 e.  G5 32nd  F5 32nd  E5 e  D5 e | E5 e  C5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "{''8.C6'A}-{8.A6F}-/{8FG}A-/",
    "notes": "| C5 e.  A4 s  rest s  A4 e.  F4 s  rest s | F4 e  G4 e  A4 e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf primo",
    "pae": "{8'''CC}4C/{8''GG}4G/{8EE}{6CDEF}/4G-",
    "notes": "| C6 e  C6 e  C6 q | G5 e  G5 e  G5 q | E5 e  E5 e  C5 s  D5 s  E5 s  F5 s | G5 q  rest q |"
   }
  }
 },
 {
  "item": "PSLJW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "pf",
   "pae": "q8'A2B4.''D8'A/4BF-{8.''D6'A}/{8.B6F}{''8.D6'A}",
   "notes": "| A4 e(g)  Bb4 h  D5 q.  A4 e | Bb4 q  F4 q  rest q  D5 e.  A4 s | Bb4 e.  F4 s  D5 e.  A4 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6,A3B'C}/4D8.-6F8C-D-/2E4-8-3{,AB'CD}/4E8.-",
    "notes": "| A3 s  B3 32nd  C#4 32nd | D4 q  rest e.  F#4 s  C#4 e  rest e  D4 e  rest e | E4 h  rest q  rest e  A3 32nd  B3 32nd  C#4 32nd  D4 32nd | E4 q  rest e. |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "8q'A2B4.''D8'A/4BF-8.{''D6'A}/8.6{BF''D'A}{BF''D'A}/",
    "notes": "| A4 e(g)  Bb4 h  D5 q.  A4 e | Bb4 q  F4 q  rest q  D5 e.  A4 s | Bb4 e.  F4 s  D5 e.  A4 s  Bb4 e.  F4 s  D5 e.  A4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.C'8G''4.E'8B/{''CCCE}'4G8-xG/4.A8E''4.C'8xG/{AAA''C}4E-/",
    "notes": "| C5 q.  G4 e  E5 q.  B4 e | C5 e  C5 e  C5 e  E5 e  G4 q  rest e  G#4 e | A4 q.  E4 e  C5 q.  G#4 e | A4 e  A4 e  A4 e  C5 e  E5 q  rest q |"
   },
   "D": {
    "clef": "G-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "fl",
    "pae": "''4F{8AE}4F{8AxC}/{DF}{8.E6D}{8xC'A}{''EA}/{F6GA}{8G6AB}{8AF}{'''C''G}/{AC}",
    "notes": "| F5 q  A5 e  E5 e  F5 q  A5 e  Db5 e | D5 e  F5 e  E5 e.  D5 s  Db5 e  A4 e  E5 e  A5 e | F5 e  G5 s  A5 s  G5 e  A5 s  Bb5 s  A5 e  F5 e  C6 e  G5 e | A5 e  C5 e |"
   }
  }
 },
 {
  "item": "PXKXS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c/",
   "voice": "cemb",
   "pae": "6-'A/{8.A''6D}{8.D6E}8xC'4A{''6.A3B}/{8xC6DE}{8.E6D}4D",
   "notes": "| rest s  A4 s | A4 e.  D5 s  D5 e.  E5 s  Db5 e  A4 q  A5 s.  Bb5 32nd | Db5 e  D5 s  E5 s  E5 e.  D5 s  D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "4''C/8F8-4FgA4G{8.G6E}/4.F8A'''C8-{8.C6''A}/8F8-8.{'''C6''A}8F8-{8.'''C6''A}/",
    "notes": "| C5 q | F5 e  rest e  F5 q  A5 e(g)  G5 q  G5 e.  E5 s | F5 q.  A5 e  C6 e  rest e  C6 e.  A5 s | F5 e  rest e  C6 e.  A5 s  F5 e  rest e  C6 e.  A5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6-'A/{8.A''6D}{8.D6E}8xC'4A{''6AB}/{8xC6DE}{8.E6D}4D",
    "notes": "| rest s  A4 s | A4 e.  D5 s  D5 e.  E5 s  Db5 e  A4 q  A5 s  Bb5 s | Db5 e  D5 s  E5 s  E5 e.  D5 s  D5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/q6F{8E6DC}qC{'8B6AG}{6.G3A}8A-{''6FA}/{GE}{DF}{EC}{'B''D}q8D4C8-",
    "notes": "| C#5 s.  D5 32nd | F#5 s(g)  E5 e  D5 s  C#5 s  C#5 s(g)  B4 e  A4 s  G#4 s  G#4 s.  A4 32nd  A4 e  rest e  F#5 s  A5 s | G#5 s  E5 s  D5 s  F#5 s  E5 s  C#5 s  B4 s  D5 s  D5 e(g)  C#5 q  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/{8.E6D}q8E{D6C'B}{8A,A}{'6.A3B6''CC}/",
    "notes": "| C#5 s.  D5 32nd | E5 e.  D5 s  E5 e(g)  D5 e  C#5 s  B4 s  A4 e  A3 e  A4 s.  B4 32nd  C#5 s  C#5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
