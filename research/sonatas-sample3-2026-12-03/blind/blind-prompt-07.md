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

## Your batch file (batch_07.json)

```json
[
 {
  "item": "DMWWX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "2''D+4D8'BA/4G8.6-''G(8FED)4'D/",
   "notes": "| D5 h~  D5 q  B4 e  A4 e | G4 q  rest e.  G5 s  F#5 e(3:2)  E5 e(3:2)  D5 e(3:2)  D4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "=6/2-4''EG/E8{DC}4D'B/''C'BAG/A''C'B''G/'B''G'A''xF/2G'G/",
    "notes": "| rest x6 bars | rest h  E5 q  G5 q | E5 q  D5 e  C5 e  D5 q  B4 q | C5 q  B4 q  A4 q  G4 q | A4 q  C5 q  B4 q  G5 q | B4 q  G5 q  A4 q  F#5 q | G5 h  G4 h |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "org",
    "pae": "{8''D6C'B}{8AG}{FDD''D}/4'AB{8.6''CD}{8EF}/2E",
    "notes": "| D5 e  C#5 s  B4 s  A4 e  G4 e  F#4 e  D4 e  D4 e  D5 e | A4 q  B4 q  C#5 e.  D5 s  E5 e  F#5 e | E5 h |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "bc",
    "pae": "{8,,G,GxFE}{D,,B,CD}/{,,G,GxFE}{D,,B,CD}/{,,G,GBF}{BDbEF}/{,,B,BAG}{FGbED}/",
    "notes": "| G2 e  G3 e  Gb3 e  E3 e  D3 e  Bb2 e  C3 e  D3 e | G2 e  G3 e  Gb3 e  E3 e  D3 e  Bb2 e  C3 e  D3 e | G2 e  G3 e  Bb3 e  F3 e  Bb3 e  D3 e  Eb3 e  F3 e | Bb2 e  Bb3 e  A3 e  G3 e  F3 e  G3 e  Eb3 e  D3 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "2",
    "voice": "bc",
    "pae": "4,BF/D{8C,,B}/4,B{8AG}/{8F,,F,F,,F}/{8,E,,F,E,,F}/{8,D,,F,D,,F}/{8,C,,F,C,,F}/{B,C}{DE}/4FF/B,,B",
    "notes": "| Bb3 q  F3 q | D3 q  C3 e  Bb2 e | Bb3 q  A3 e  G3 e | F3 e  F2 e  F3 e  F2 e | Eb3 e  F2 e  Eb3 e  F2 e | D3 e  F2 e  D3 e  F2 e | C3 e  F2 e  C3 e  F2 e | Bb2 e  C3 e  D3 e  Eb3 e | F3 q  F3 q | Bb3 q  Bb2 q |"
   }
  }
 },
 {
  "item": "CGLZG",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFC",
   "time_signature": "3/4",
   "voice": "cemb",
   "pae": "4'DDD/2E{8GE}/q8D4C{8,BAB'C}/{DtCDE}4D/",
   "notes": "| D4 q  D4 q  D4 q | E4 h  G4 e  E4 e | D4 e(g)  C#4 q  B3 e  A3 e  B3 e  C#4 e | D4 e  C#4 e  D4 e  E4 e  D4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "2''D4F/'BBB/2''C{8EC}/{8'BAGFGA}/",
    "notes": "| D5 h  F5 q | Bb4 q  Bb4 q  Bb4 q | C5 h  Eb5 e  C5 e | Bb4 e  A4 e  G4 e  F4 e  G4 e  A4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "'4DDD/2E{8GE}/q8D4C{,8BAB'C}/{DtCDE}4D/",
    "notes": "| D4 q  D4 q  D4 q | E4 h  G4 e  E4 e | D4 e(g)  C#4 q  B3 e  A3 e  B3 e  C#4 e | D4 e  C#4 e  D4 e  E4 e  D4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "''4EEE/2G4E/GFD/2.E/4CCC/2D{8FD}/{C'BAGAB}/''2.C//",
    "notes": "| E5 q  E5 q  E5 q | G5 h  E5 q | G5 q  F5 q  D5 q | E5 h. | C5 q  C5 q  C5 q | D5 h  F5 e  D5 e | C5 e  B4 e  A4 e  G4 e  A4 e  B4 e | C5 h. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "'4D{6DCDE}{8DD}/{D,A'DFEG}/4F{6FEFG}{8FF}/{FDFAGB}/",
    "notes": "| D4 q  D4 s  C#4 s  D4 s  E4 s  D4 e  D4 e | D4 e  A3 e  D4 e  F#4 e  E4 e  G4 e | F#4 q  F#4 s  E4 s  F#4 s  G4 s  F#4 e  F#4 e | F#4 e  D4 e  F#4 e  A4 e  G4 e  B4 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
