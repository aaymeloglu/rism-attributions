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
  "item": "ZPLNR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB[E]",
   "time_signature": "3",
   "voice": "vl 1",
   "pae": "2-'DG/AB''C/'B''2.C4C1.D/2DGF/",
   "notes": "| rest h  D4 h  G4 h | A4 h  Bb4 h  C5 h | Bb4 h  C5 h.  C5 q  D5 w. | D5 h  G5 h  F5 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3",
    "voice": "vl",
    "pae": "''4G4.G6{FG}/4.A8bB4A/FDG/",
    "notes": "| G5 q  G5 q.  F5 s  G5 s | A5 q.  A#5 e  A5 q | F5 q  D5 q  G5 q |"
   },
   "B": {
    "clef": "G-1",
    "key_signature": "n",
    "time_signature": "3",
    "voice": "dessus 1",
    "pae": "{''8C6CD}{8E6EF}{8GG}/{8.G6A8GFEG}/{6AGFE}4.D8C/",
    "notes": "| C5 e  C5 s  D5 s  E5 e  E5 s  F5 s  G5 e  G5 e | G5 e.  A5 s  G5 e  F5 e  E5 e  G5 e | A5 s  G5 s  F5 s  E5 s  D5 q.  C5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4G/D{8CD}{bEDC'B}/2BA/2.G4D/GAB''C6q'Bq''C/gC2.D",
    "notes": "| G5 q | D5 q  C5 e  D5 e  Eb5 e  D5 e  C5 e  Bb4 e | Bb4 h  A4 h | G4 h.  D4 q | G4 q  A4 q  Bb4 q  C5 q  Bb4 s(g)  C5 s(g) | C5 e(g)  D5 h. |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=10/4--8-'B/''2F8-G/2E8DC/4Eq8D4.C'8B/4xA8FFB''C/8.D{3EDE}4.E8F/2F4-/",
    "notes": "| rest x10 bars | rest q  rest q  rest e  B4 e | F#5 h  rest e  G5 e | E5 h  D5 e  C#5 e | E5 q  D5 e(g)  C#5 q.  B4 e | A#4 q  F#4 e  F#4 e  B4 e  C#5 e | D5 e.  E5 32nd  D5 32nd  E5 32nd  E5 q.  F#5 e | F#5 h  rest q |",
    "text": "Amour je languis dans le chaînes"
   }
  }
 },
 {
  "item": "CGWWK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "pf primo",
   "pae": "''4CEC/AG-/8-{'''8D''BAGF}/4FE-/CEC/xFG-/8-{'''EDC''BA}/{G'''DDD}''4xF/{8G'''DDD}",
   "notes": "| C5 q  E5 q  C5 q | A5 q  G5 q  rest q | rest e  D6 e  B5 e  A5 e  G5 e  F5 e | F5 q  E5 q  rest q | C5 q  E5 q  C5 q | F#5 q  G5 q  rest q | rest e  E6 e  D6 e  C6 e  B5 e  A5 e | G5 e  D6 e  D6 e  D6 e  F#5 q | G5 e  D6 e  D6 e  D6 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "{6AGFE}4/D'''DD/DC{6''EDC'B}4/A''GG/",
    "notes": "| A4 s  G4 s  F#4 s  E4 s | D4 q  D6 q  D6 q | D6 q  C#6 q  E5 s  D5 s  C#5 s  B4 s | A4 q  G5 q  G5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl1 conc",
    "pae": "{8''G6FbE}{DC'BA}{GAB''C}{DExFG}/{8xFD}6-{GnFG}{bEDC'B}{8A''F}/{D,B}",
    "notes": "| G5 e  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  A4 s  Bb4 s  C5 s  D5 s  Eb5 s  Gb5 s  G5 s | Gb5 e  D5 e  rest s  G5 s  F5 s  G5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 e  F5 e | D5 e  Bb3 e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "''2C{'6BAGF}/''4DCE/FG{8.6AC}/q4C'2B4A/",
    "notes": "| C5 h  Bb4 s  A4 s  G4 s  F4 s | D5 q  C5 q  E5 q | F5 q  G5 q  A5 e.  C5 s | C5 q(g)  Bb4 h  A4 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf primo",
    "pae": "4''CEC/AG-/8-{'''D''BAGF}/4FE-/",
    "notes": "| C5 q  E5 q  C5 q | A5 q  G5 q  rest q | rest e  D6 e  B5 e  A5 e  G5 e  F5 e | F5 q  E5 q  rest q |"
   }
  }
 },
 {
  "item": "HSZHP",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "pf primo",
   "pae": "'''{8CC}4C/''{8GG}4G/{8EE}{6CDEF}/4G-/",
   "notes": "| C6 e  C6 e  C6 q | G5 e  G5 e  G5 q | E5 e  E5 e  C5 s  D5 s  E5 s  F5 s | G5 q  rest q |"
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
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "V",
    "pae": "=17/4-8-6AA4''D8-6DD/4D'A2-/4.A8AxFF4-/2D4.nE8xF/8GG4-2-/",
    "notes": "| rest x17 bars | rest q  rest e  A4 s  A4 s  D5 q  rest e  D5 s  D5 s | D5 q  A4 q  rest h | A4 q.  A4 e  Gb4 e  Gb4 e  rest q | D4 h  E4 q.  Gb4 e | G4 e  G4 e  rest q  rest h |",
    "text": "Dove son chi m'aita"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf primo",
    "pae": "{8'''CC}4C/{8''GG}4G/{8EE}{6CDEF}/4G-",
    "notes": "| C6 e  C6 e  C6 q | G5 e  G5 e  G5 q | E5 e  E5 e  C5 s  D5 s  E5 s  F5 s | G5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf 1",
    "pae": "{'''8CC}4C/{''8GG}4G/{8EE}{6CDEF}/4G-/",
    "notes": "| C6 e  C6 e  C6 q | G5 e  G5 e  G5 q | E5 e  E5 e  C5 s  D5 s  E5 s  F5 s | G5 q  rest q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
