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

## Your batch file (batch_10.json)

```json
[
 {
  "item": "NJDVM",
  "anonymous": {
   "clef": "G-1",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "fl",
   "pae": "4''F8AE4F8AxC/{DF8.6ED}8{xC'A}",
   "notes": "| F5 q  A5 e  E5 e  F5 q  A5 e  Db5 e | D5 e  F5 e  E5 e.  D5 s  Db5 e  A4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "fl",
    "pae": "''4F{8AE}4F{8AxC}/{DF}{8.E6D}{8xC'A}{''EA}/{F6GA}{8G6AB}{8AF}{'''C''G}/{AC}",
    "notes": "| F5 q  A5 e  E5 e  F5 q  A5 e  Db5 e | D5 e  F5 e  E5 e.  D5 s  Db5 e  A4 e  E5 e  A5 e | F5 e  G5 s  A5 s  G5 e  A5 s  Bb5 s  A5 e  F5 e  C6 e  G5 e | A5 e  C5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6,A3B'C}/4D8.-6F8C-D-/2E4-8-3{,AB'CD}/4E8.-",
    "notes": "| A3 s  B3 32nd  C#4 32nd | D4 q  rest e.  F#4 s  C#4 e  rest e  D4 e  rest e | E4 h  rest q  rest e  A3 32nd  B3 32nd  C#4 32nd  D4 32nd | E4 q  rest e. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "(8'DFE)(8DFE)(8DFA)(8''DDD)/(8'DFE)(8DFE)",
    "notes": "| D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  A4 e(3:2)  D5 e(3:2)  D5 e(3:2)  D5 e(3:2) | D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2) |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "V",
    "pae": "8-''E6{GF}{ED}/{C'B}{AG}8.A6B8Gq8F8E8G6FE/4B",
    "notes": "| rest e  E5 e  G5 s  F#5 s  E5 s  D5 s | C5 s  B4 s  A4 s  G4 s  A4 e.  B4 s  G4 e  F#4 e(g)  E4 e  G4 e  F#4 s  E4 s | B4 q |",
    "text": "Amour dans ce séjour aimable"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
