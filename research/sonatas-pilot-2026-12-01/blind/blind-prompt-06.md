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

## Your batch file (batch_06.json)

```json
[
 {
  "item": "VPSBC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "org",
   "pae": "6{qq''CEGr}'''2C{8C''BAG}/4.G8E{AGFE}/qGF",
   "notes": "| C5 s(g)  E5 s(g)  G5 s(g)  C6 h  C6 e  B5 e  A5 e  G5 e | G5 q.  E5 e  A5 e  G5 e  F5 e  E5 e | G5 e(g)  F5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''6qq{EG}r'''2C{8C''BAG}/4.G8E{AGFE}/6qG{8F6EF}{8EE}4E-/",
    "notes": "| E5 s(g)  G5 s(g)  C6 h  C6 e  B5 e  A5 e  G5 e | G5 q.  E5 e  A5 e  G5 e  F5 e  E5 e | G5 s(g)  F5 e  E5 s  F5 s  E5 e  E5 e  E5 q  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "arp (cemb, pf)",
    "pae": "{''8BBBB}4.B{6AG}/{8FFFF}4F{6FEDC}/{'8BBBB}4.B{6AG}/{8FD}",
    "notes": "| Bb5 e  Bb5 e  Bb5 e  Bb5 e  Bb5 q.  A5 s  G5 s | F5 e  F5 e  F5 e  F5 e  F5 q  F5 s  Eb5 s  D5 s  C5 s | Bb4 e  Bb4 e  Bb4 e  Bb4 e  Bb4 q.  A4 s  G4 s | F4 e  D4 e |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "T",
    "pae": "'4.D,8A4A-/1-/'4.D,8A4A-/1-/'4-DDD/1G/4FDC,B/2AF/1G/2F-/",
    "notes": "| D4 q.  A3 e  A3 q  rest q | rest w | D4 q.  A3 e  A3 q  rest q | rest w | rest q  D4 q  D4 q  D4 q | G#4 w | F#4 q  D4 q  C#4 q  B3 q | A3 h  F#3 h | G#3 w | F#3 h  rest h |",
    "text": "Perfidi! già che vita v'accompagnò la sorte"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F4E8-D/{CCDD}{EFFF}/{FFFF}{FEBB}/",
    "notes": "| F#4 q  rest e  F#4 e  E4 q  rest e  D4 e | C#4 e  C#4 e  D4 e  D4 e  E4 e  F#4 e  F#4 e  F#4 e | F#4 e  F#4 e  F#4 e  F#4 e  F#4 e  E4 e  B4 e  B4 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
