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
  "item": "BJTGM",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "vl 1",
   "pae": "''4GD'B/8G'''4DC''8B/4D'AF/8D'''4C''B8A/'4GD,A/8G",
   "notes": "| G5 q  D5 q  B4 q | G4 e  D6 q  C6 q  B5 e | D5 q  A4 q  F#4 q | D4 e  C6 q  B5 q  A5 e | G4 q  D4 q  A3 q | G3 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "'4.G{6B''C}{8D'G}/{A''D}-D{D6EF}/{8G'G}-''B{B6AG}/{8FD}{'AF}4D/",
    "notes": "| G4 q.  B4 s  C5 s  D5 e  G4 e | A4 e  D5 e  rest e  D5 e  D5 e  E5 s  F#5 s | G5 e  G4 e  rest e  B5 e  B5 e  A5 s  G5 s | F#5 e  D5 e  A4 e  F#4 e  D4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''C'{8.6GE}/{8C''GFE}4/'G{8.6D,B}/8{G''FED}/4''C'{8.6GE}/{8C''EDC}/-{GFE}/{ED}6-'{GAB}/4''C{'8.6GE}/",
    "notes": "| C5 q  G4 e.  E4 s | C4 e  G5 e  F5 e  E5 e | G4 q  D4 e.  B3 s | G3 e  F5 e  E5 e  D5 e | C5 q  G4 e.  E4 s | C4 e  E5 e  D5 e  C5 e | rest e  G5 e  F5 e  E5 e | E5 e  D5 e  rest s  G4 s  A4 s  B4 s | C5 q  G4 e.  E4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "qq6''DEFr8G-D-'B-/4G--/{6AB''C'B}{AB''C'B}q''D{8C6'BA}/{8GG}G-",
    "notes": "| D5 s(g)  E5 s(g)  F#5 s(g)  G5 e  rest e  D5 e  rest e  B4 e  rest e | G4 q  rest q  rest q | A4 s  B4 s  C5 s  B4 s  A4 s  B4 s  C5 s  B4 s  D5 s(g)  C5 e  B4 s  A4 s | G4 e  G4 e  G4 e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "gAr2''A8{GF}/{EFC'A}4F/''gE8'''{DC''BG}4E/i/'gA2''A8{GF}/",
    "notes": "| A4 e(g)  A5 h  G5 e  F5 e | E5 e  F5 e  C5 e  A4 e  F4 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | A4 e(g)  A5 h  G5 e  F5 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
