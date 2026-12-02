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
  "item": "SPFSZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "2/4",
   "voice": "S",
   "pae": "8-/=/2-4-'A/2B''4.D{6C'B}/2.A''8DF/qF2E'4A''G/q8G2F4E",
   "notes": "| rest e | rest | rest h  rest q  A4 q | B4 h  D5 q.  C#5 s  B4 s | A4 h.  D5 e  F#5 e | F#5 e(g)  E5 h  A4 q  G5 q | G5 e(g)  F#5 h  E5 q |",
   "text": "De tous les coeurs c'est au tien"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "org",
    "pae": "'4FGB/2A4G/FB''D/2C'4B/",
    "notes": "| F4 q  G4 q  Bb4 q | A4 h  G4 q | F4 q  Bb4 q  D5 q | C5 h  Bb4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/2",
    "voice": "vl 1",
    "pae": "'6C/4C2G4E/!{8DFDF}!f/i/!{EGEG}!f/!{8DFDF}!f/",
    "notes": "| C4 s | C4 q  G4 h  Eb4 q | D4 e  F4 e  D4 e  F4 e  D4 e  F4 e  D4 e  F4 e | D4 e  F4 e  D4 e  F4 e  D4 e  F4 e  D4 e  F4 e | Eb4 e  G4 e  Eb4 e  G4 e  Eb4 e  G4 e  Eb4 e  G4 e | D4 e  F4 e  D4 e  F4 e  D4 e  F4 e  D4 e  F4 e |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "xFCG",
    "time_signature": "6/4",
    "voice": "org",
    "pae": "4,EFA+A{8GF}4E+/EA'C+C{8,BB}/2.B4E/",
    "notes": "| E3 q  F#3 q  A3 q~  A3 q  G#3 e  F#3 e  E3 q~ | E3 q  A3 q  C#4 q~  C#4 q  B3 e  B3 e | B3 h.  E3 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/2",
    "voice": "V",
    "pae": "'4A/2B''4.D{6C'B}/2.A''8DF/2E'4A''G/2Fq8E4D",
    "notes": "| A4 q | B4 h  D5 q.  C#5 s  B4 s | A4 h.  D5 e  F#5 e | E5 h  A4 q  G5 q | F#5 h  E5 e(g)  D5 q |",
    "text": "Du dieu des coeurs on adore l'empire"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
