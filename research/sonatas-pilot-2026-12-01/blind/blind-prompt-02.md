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
  "item": "XDMQQ",
  "anonymous": {
   "clef": "C-3",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "A",
   "pae": "=4/4-'8AB''4C'A/''CC{'6B''C'BA}",
   "notes": "| rest x4 bars | rest q  A4 e  B4 e  C5 q  A4 q | C5 q  C5 q  B4 s  C5 s  B4 s  A4 s |",
   "text": "Poiché il fato vuol così"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl princ",
    "pae": "4''EC/D{8ED}4CE/'B''E'B''C/2.'A{8B''C}/4D{8'B''D}4C'A/",
    "notes": "| E5 q  C#5 q | D5 q  E5 e  D5 e  C#5 q  E5 q | B4 q  E5 q  B4 q  C#5 q | A4 h.  B4 e  C#5 e | D5 q  B4 e  D5 e  C#5 q  A4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{6''AECE}{'A''C'BA}{BExGB}{''ExGFE}/{AxGFG}{AFBA}",
    "notes": "| A5 s  E5 s  C#5 s  E5 s  A4 s  C#5 s  B4 s  A4 s  B4 s  E4 s  G#4 s  B4 s  E5 s  G#5 s  F#5 s  E5 s | A5 s  G#5 s  F#5 s  G#5 s  A5 s  F#5 s  B5 s  A5 s |"
   },
   "C": {
    "clef": "C-3",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "V",
    "pae": "4-'8AB''4C'A/''CC{'6B''C'BA}4G/8A6FG8AA2G/",
    "notes": "| rest q  A4 e  B4 e  C5 q  A4 q | C5 q  C5 q  B4 s  C5 s  B4 s  A4 s  G4 q | A4 e  F4 s  G4 s  A4 e  A4 e  G4 h |",
    "text": "Perch'il fato vuol così"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "b",
    "pae": "48,GABG/GABG/{8BBA}4.B/48AGFB/'2.C/",
    "notes": "| G3 q  A3 e  Bb3 q  G3 e | G3 q  A3 e  Bb3 q  G3 e | Bb3 e  Bb3 e  A3 e  Bb3 q. | A3 q  G3 e  F3 q  Bb3 e | C4 h. |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
