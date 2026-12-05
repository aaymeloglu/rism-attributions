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

## Your batch file (batch_04.json)

```json
[
 {
  "item": "NSDLC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "''4D8{DF}/4AA/EqqFExDr{8.E6F}/4.G8E/4D",
   "notes": "| D5 q  D5 e  F#5 e | A5 q  A5 q | E5 q  F#5 q(g)  E5 q(g)  D#5 q(g)  E5 e.  F#5 s | G5 q.  E5 e | D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "4A{8A''C}/4EE/4.'Bqq6''C'BxABr8''C/",
    "notes": "| A4 q  A4 e  C#5 e | E5 q  E5 q | B4 q.  C#5 s(g)  B4 s(g)  A#4 s(g)  B4 s(g)  C#5 e |",
    "text": "Bester Jüngling meinst du's ehrlich o so bin ich deine Braut"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''D8{DF}/4AA/E{6qFqEqxD}8.{E6F}/4.G8E/4D8{DF}/4E8{EG}/",
    "notes": "| D5 q  D5 e  F#5 e | A5 q  A5 q | E5 q  F#5 s(g)  E5 s(g)  D#5 s(g)  E5 e.  F#5 s | G5 q.  E5 e | D5 q  D5 e  F#5 e | E5 q  E5 e  G5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "''4D8{DF}/4AA/E{qq6FExDr}{8.6EF}/4.G8E/4D{8DF}/4E{8EG}/",
    "notes": "| D5 q  D5 e  F#5 e | A5 q  A5 q | E5 q  F#5 s(g)  E5 s(g)  D#5 s(g)  E5 e.  F#5 s | G5 q.  E5 e | D5 q  D5 e  F#5 e | E5 q  E5 e  G5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "org",
    "pae": "4'F{8FA}/4''CC/{8'G8(6AGxF;3)}{8GA}/4.B8G/",
    "notes": "| F4 q  F4 e  A4 e | C5 q  C5 q | G4 e  A4 s(3:2)  G4 s(3:2)  Gb4 s(3:2)  G4 e  A4 e | Bb4 q.  G4 e |"
   }
  }
 },
 {
  "item": "ZBBQS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "",
   "pae": "''8E/8qD{8C'6B6A}''{8E'8G}4.A8B/{''6C'6E''6D'6E}{''8E6D6C}{8C'8B}8-",
   "notes": "| E5 e | D5 e(g)  C#5 e  B4 s  A4 s  E5 e  G#4 e  A4 q.  B4 e | C#5 s  E4 s  D5 s  E4 s  E5 e  D5 s  C#5 s  C#5 e  B4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "B",
    "pae": "2.,F4F/FFD8C,,B/4,F-2-/4-FED/C2C4C/C'C,A8GF/",
    "notes": "| F3 h.  F3 q | F3 q  F3 q  D3 q  C3 e  Bb2 e | F3 q  rest q  rest h | rest q  F3 q  E3 q  D3 q | C3 q  C3 h  C3 q | C3 q  C4 q  A3 q  G3 e  F3 e |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "org",
    "pae": "8''E/{C6'BA}4''E4.'A8B/6{''C'E''D'E}8{''E6DC}8{C'B}-''E/",
    "notes": "| E5 e | C#5 e  B4 s  A4 s  E5 q  A4 q.  B4 e | C#5 s  E4 s  D5 s  E4 s  E5 e  D5 s  C#5 s  C#5 e  B4 e  rest e  E5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "ob",
    "pae": "8''C/q8'B{A6GF}{8''CF}q8F4.E8C/D4E{6FD}8C",
    "notes": "| C5 e | Bb4 e(g)  A4 e  G4 s  F4 s  C5 e  F5 e  F5 e(g)  E5 q.  C5 e | D5 e  E5 q  F5 s  D5 s  C5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "8''E/{C6'BA}4''E4.'A8B/6{''C'E''D'E}8{''E6DC}8{C'B}-''E/",
    "notes": "| E5 e | C#5 e  B4 s  A4 s  E5 q  A4 q.  B4 e | C#5 s  E4 s  D5 s  E4 s  E5 e  D5 s  C#5 s  C#5 e  B4 e  rest e  E5 e |"
   }
  }
 },
 {
  "item": "QXKSZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "{8.''E6F}/4.G8E{8.F6D8.G6'B}/{8.''D6C}4C-",
   "notes": "| E5 e.  F5 s | G5 q.  E5 e  F5 e.  D5 s  G5 e.  B4 s | D5 e.  C5 s  C5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "C-4",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "T",
    "pae": "=11/2-4-8-6.'C3D/8.E6Cq6E8D{6C,B}/8qB8AA{6.A3B6'C}C/",
    "notes": "| rest x11 bars | rest h  rest q  rest e  C#4 s.  D4 32nd | E4 e.  C#4 s  E4 s(g)  D4 e  C#4 s  B3 s | B3 e(g)  A3 e  A3 e  A3 s.  B3 32nd  C#4 s  C#4 s |",
    "text": "E pur bella la Cecchina"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'G{6AB}{8''CD8.6'B''C}/{8C6GFEDC'B}{8A6''AGFEDC}/'{8B6''C'B}4AG-/",
    "notes": "| G4 q.  A4 s  B4 s  C5 e  D5 e  B4 e.  C5 s | C5 e  G5 s  F5 s  E5 s  D5 s  C5 s  B4 s  A4 e  A5 s  G5 s  F5 s  E5 s  D5 s  C5 s | B4 e  C5 s  B4 s  A4 q  G4 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4D{8DD}4D{6DCDE}/4F{8FF}4F{6FEFG}/{8AFGE}4F",
    "notes": "| D5 q  D5 e  D5 e  D5 q  D5 s  C#5 s  D5 s  E5 s | F#5 q  F#5 e  F#5 e  F#5 q  F#5 s  E5 s  F#5 s  G5 s | A5 e  F#5 e  G5 e  E5 e  F#5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "clav",
    "pae": "qq{6''FED}r{8.E6F}/4.G8E{8.F6D8.G6'B}/{8.''D6C}4C-",
    "notes": "| F5 s(g)  E5 s(g)  D5 s(g)  E5 e.  F5 s | G5 q.  E5 e  F5 e.  D5 s  G5 e.  B4 s | D5 e.  C5 s  C5 q  rest q |"
   }
  }
 },
 {
  "item": "DMKRQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "pf",
   "pae": "2''D4E/2D4C/'B''C'A/''C'B-/",
   "notes": "| D5 h  Eb5 q | D5 h  C5 q | Bb4 q  C5 q  A4 q | C5 q  Bb4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "2''D4E/2D4C/'B''C'A/''C'B4-/2''E4D/2xC4D/''DnC'B/2A4-/",
    "notes": "| D5 h  Eb5 q | D5 h  C5 q | Bb4 q  C5 q  A4 q | C5 q  Bb4 q  rest q | Eb5 h  D5 q | Db5 h  D5 q | D5 q  C5 q  Bb4 q | A4 h  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "''2D4E/2D4C/'B''C'A/''C'B-/",
    "notes": "| D5 h  Eb5 q | D5 h  C5 q | Bb4 q  C5 q  A4 q | C5 q  Bb4 q  rest q |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "12/8",
    "voice": "T",
    "pae": "=/2.-4.'EF/4.E+4E8D4C8D4.,B/A4-8-2.-/",
    "notes": "| rest | rest h.  E4 q.  F4 q. | E4 q.~  E4 q  D4 e  C4 q  D4 e  B3 q. | A3 q.  rest q  rest e  rest h. |",
    "text": "Quel che voglio non lo trovo"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "''4D+/4.D8E4DC/'4.B''8C'4A",
    "notes": "| D5 q~ | D5 q.  Eb5 e  D5 q  C5 q | Bb4 q.  C5 e  A4 q |"
   }
  }
 },
 {
  "item": "HRQMK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "{8.'A6B8A}{6''AEFxCD'A}/{8.Bt6''C8'B}6-{''BAGFE}/{8.xCt6D8C+}{6CxGAEFC}/",
   "notes": "| A4 e.  Bb4 s  A4 e  A5 s  E5 s  F5 s  Db5 s  D5 s  A4 s | Bb4 e.  C5 s  Bb4 e  rest s  Bb5 s  A5 s  G5 s  F5 s  E5 s | Db5 e.  D5 s  Db5 e~  Db5 s  Ab5 s  A5 s  E5 s  F5 s  Db5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "org",
    "pae": "{8''D6C'B}{8AG}{FDD''D}/4'AB{8.6''CD}{8EF}/2E",
    "notes": "| D5 e  C#5 s  B4 s  A4 e  G4 e  F#4 e  D4 e  D4 e  D5 e | A4 q  B4 q  C#5 e.  D5 s  E5 e  F#5 e | E5 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "clav",
    "pae": "8'A/{''6DC8D+}{6DAFC}{DC8D+}{6DAFD}/8'B",
    "notes": "| A4 e | D5 s  C#5 s  D5 e~  D5 s  A5 s  F#5 s  C#5 s  D5 s  C#5 s  D5 e~  D5 s  A5 s  F#5 s  D5 s | B4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4-8-4-8'''D^''D/4'''D^''D8'''D''^D4'''D^''D8'''D''^D/{8'''D^''D'''C''B}A-B^'B/4''B^'B8''B'^B4''B^'B8''B^'B/{''BAG}8F--/",
    "notes": "| rest q  rest e  rest q  [D6 D5] e | [D6 D5] q  D6 e  D5 e  [D6 D5] q  D6 e  D5 e | [D6 D5] e  C#6 e  B5 e  A5 e  rest e  [B5 B4] e | [B5 B4] q  B5 e  B4 e  [B5 B4] q  [B5 B4] e | B5 e  A5 e  G5 e  F#5 e  rest e  rest e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "bc",
    "pae": "{8,,G,GxFE}{D,,B,CD}/{,,G,GxFE}{D,,B,CD}/{,,G,GBF}{BDbEF}/{,,B,BAG}{FGbED}/",
    "notes": "| G2 e  G3 e  Gb3 e  E3 e  D3 e  Bb2 e  C3 e  D3 e | G2 e  G3 e  Gb3 e  E3 e  D3 e  Bb2 e  C3 e  D3 e | G2 e  G3 e  Bb3 e  F3 e  Bb3 e  D3 e  Eb3 e  F3 e | Bb2 e  Bb3 e  A3 e  G3 e  F3 e  G3 e  Eb3 e  D3 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
