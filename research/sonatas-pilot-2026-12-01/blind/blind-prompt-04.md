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
  "item": "KGCST",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "2-{''8AFED}/{DC'BA}{B''DCE}/4D",
   "notes": "| rest h  A5 e  F#5 e  E5 e  D5 e | D5 e  C#5 e  B4 e  A4 e  B4 e  D5 e  C#5 e  E5 e | D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "cemb",
    "pae": "''gE({8DCD})/'4A--''nC/'4xAB-{''8.G6E}/{8DC}'''4E",
    "notes": "| E5 e(g)  D5 e(3:2)  C#5 e(3:2)  D5 e(3:2) | A4 q  rest q  rest q  C5 q | A#4 q  B4 q  rest q  G5 e.  E5 s | D5 e  C#5 e  E6 q |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "B solo",
    "pae": "2-/=23/2(-)4,BB/4.8BA4GF/E-FG/AB{8.6'C,B}{AG}/4F-2-/",
    "notes": "| rest h | rest x23 bars | rest h  Bb3 q  Bb3 q | Bb3 q.  Ab3 e  G3 q  F3 q | Eb3 q  rest q  F3 q  G3 q | Ab3 q  Bb3 q  C4 e.  Bb3 s  Ab3 e.  G3 s | F3 q  rest q  rest h |",
    "text": "La più gran bestialità"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "4.'B8''C{D'BAB}/{8.''F6D8C'B}{BAGF}/{GBA''C}{'B''DCE}/{8.E6D8C'B}{BAGF}",
    "notes": "| Bb4 q.  C5 e  D5 e  Bb4 e  A4 e  Bb4 e | F5 e.  D5 s  C5 e  Bb4 e  Bb4 e  A4 e  G4 e  F4 e | G4 e  Bb4 e  A4 e  C5 e  Bb4 e  D5 e  C5 e  Eb5 e | Eb5 e.  D5 s  C5 e  Bb4 e  Bb4 e  A4 e  G4 e  F4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4F{6AGFE}4D'A/{'8F6DE}{8FG}{A,A}8-8A/",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A3 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
