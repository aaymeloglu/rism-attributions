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

## Your batch file (batch_03.json)

```json
[
 {
  "item": "KGGPV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "vl",
   "pae": "4'B''D4.C{6FE}/{8D'B}''E{6FG}4.F{6AG}/",
   "notes": "| B4 q  D5 q  C#5 q.  F#5 s  E5 s | D5 e  B4 e  E5 e  F#5 s  G5 s  F#5 q.  A5 s  G5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "pf",
    "pae": "4.''E8D8{FEGE}/'4.B8nA{''C'B''E'B}/4G{8.G6G}4GA/8{''C'BnAB}4B4-/",
    "notes": "| Eb5 q.  D5 e  F5 e  Eb5 e  G5 e  Eb5 e | Bb4 q.  A4 e  C5 e  Bb4 e  Eb5 e  Bb4 e | G4 q  G4 e.  G4 s  G4 q  Ab4 q | C5 e  Bb4 e  A4 e  Bb4 e  Bb4 q  rest q |"
   },
   "B": {
    "clef": "G-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "fl",
    "pae": "''4DF4.E{6AG}/{8FD}{G6AB}4.A{'''6C''B}/{8AF}{8.F6E}{8DFGA}/4.B'''8C''4A{8B'''C}/",
    "notes": "| D5 q  F5 q  E5 q.  A5 s  G5 s | F5 e  D5 e  G5 e  A5 s  Bb5 s  A5 q.  C6 s  Bb5 s | A5 e  F5 e  F5 e.  E5 s  D5 e  F5 e  G5 e  A5 e | Bb5 q.  C6 e  A5 q  Bb5 e  C6 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "6'B/4.B8''CD6{C'B}8''C6{'BxA}/4B8F8.F6E8EF/D,B-6{'BA}{8GGFE}/4A",
    "notes": "| B4 s | B4 q.  C#5 e  D5 e  C#5 s  B4 s  C#5 e  B4 s  A#4 s | B4 q  F#4 e  F#4 e.  E4 s  E4 e  F#4 e | D4 e  B3 e  rest e  B4 s  A4 s  G4 e  G4 e  F#4 e  E4 e | A4 q |",
    "text": "Signor sia fregio del tuo cor"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "fl",
    "pae": "''4DF4.E8.{A6G}/8{FD}{G6AB}4.A'''6{C''B}/8{AF8.F6E}8{DFGA}/4B",
    "notes": "| D5 q  F5 q  E5 q.  A5 e.  G5 s | F5 e  D5 e  G5 e  A5 s  Bb5 s  A5 q.  C6 s  Bb5 s | A5 e  F5 e  F5 e.  E5 s  D5 e  F5 e  G5 e  A5 e | Bb5 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
