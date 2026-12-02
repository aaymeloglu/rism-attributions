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
  "item": "VFKPN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''8F-D-'A-F-/2.Dq8D8E6DE/8F-",
   "notes": "| F#5 e  rest e  D5 e  rest e  A4 e  rest e  F#4 e  rest e | D4 h.  D4 e(g)  E4 e  D4 s  E4 s | F#4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "2-8.-6A{8.6''DF}/8A-'''D-D-G-/F-D-''A-F-/D-'A-F-D-/1D/Et{6qD6qE}/8F-",
    "notes": "| rest h  rest e.  A4 s  D5 e.  F#5 s | A5 e  rest e  D6 e  rest e  D6 e  rest e  G6 e  rest e | F#6 e  rest e  D6 e  rest e  A5 e  rest e  F#5 e  rest e | D5 e  rest e  A4 e  rest e  F#4 e  rest e  D4 e  rest e | D4 w | E4 w  D4 s(g)  E4 s(g) | F#4 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.A8F4D8-D/q6F{8EDEF}4D-/q8'A4.''A8F4D8-D/q6F{8EDEF}4D-/",
    "notes": "| A5 q.  F#5 e  D5 q  rest e  D5 e | F#5 s(g)  E5 e  D5 e  E5 e  F#5 e  D5 q  rest q | A4 e(g)  A5 q.  F#5 e  D5 q  rest e  D5 e | F#5 s(g)  E5 e  D5 e  E5 e  F#5 e  D5 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C2C4C+/C2C4C+/C{8.Dt3CD}4E{,6G'CEG}/8qG4.F{6GF}",
    "notes": "| C4 q  C4 h  C4 q~ | C4 q  C4 h  C4 q~ | C4 q  D4 e.  C4 32nd  D4 32nd  E4 q  G3 s  C4 s  E4 s  G4 s | G4 e(g)  F4 q.  G4 s  F4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "3{'BAB''B}{'BAB''B}{'BAB''B}{'BAB''B}/6{BBAG}{FEDC}{D'BFD}4,B/",
    "notes": "| Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd | Bb5 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  D5 s  Bb4 s  F4 s  D4 s  Bb3 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
