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
  "item": "CFFQG",
  "anonymous": {
   "clef": "C-4",
   "key_signature": "n",
   "time_signature": "6/8",
   "voice": "T",
   "pae": "=4/4'D8E/8.F6E8D/=2/8-DE8.F6E8D/GFEFE-/",
   "notes": "| rest x4 bars | D4 q  E4 e | F4 e.  E4 s  D4 e | rest x2 bars | rest e  D4 e  E4 e  F4 e.  E4 s  D4 e | G4 e  F4 e  E4 e  F4 e  E4 e  rest e |",
   "text": "Stelle rigide che in cielo ardete risolvete"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "ob 1",
    "pae": "4.''D{6EnF}4E/2D4-/4.D{6EnF}4E/2D4-/G4.E{6FG}/",
    "notes": "| D5 q.  E5 s  F5 s  E5 q | D5 h  rest q | D5 q.  E5 s  F5 s  E5 q | D5 h  rest q | G5 q  E5 q.  F#5 s  G5 s |"
   },
   "B": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "T",
    "pae": "=4/4'D8E8.F6E8D/2.-/2.-/8-DE8.F6E8D/GFEF",
    "notes": "| rest x4 bars | D4 q  E4 e  F4 e.  E4 s  D4 e | rest h. | rest h. | rest e  D4 e  E4 e  F4 e.  E4 s  D4 e | G4 e  F4 e  E4 e  F4 e |",
    "text": "Stelle rigide ch'in ciel ardete risolvete"
   },
   "C": {
    "clef": "C-3",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "A",
    "pae": "4-'8GA{BA}4G/2-4-8GA/{BA}4G''C'8AG/",
    "notes": "| rest q  G4 e  A4 e  Bb4 e  A4 e  G4 q | rest h  rest q  G4 e  A4 e | Bb4 e  A4 e  G4 q  C5 q  A4 e  G4 e |",
    "text": "Onde chiare onde spumanti"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "cor in Fa 1",
    "pae": "8-{AB''C}4'BA+/8A{AB''C}4'BA+/8A{''DEF}4ED+/8D",
    "notes": "| rest e  A4 e  B4 e  C5 e  B4 q  A4 q~ | A4 e  A4 e  B4 e  C5 e  B4 q  A4 q~ | A4 e  D5 e  E5 e  F5 e  E5 q  D5 q~ | D5 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
