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
  "item": "LXHZM",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "tr",
   "pae": "866{''CGF}{EDC}8{D'G}866{''GGF}/{EDE}{CDE}{FEF}{DEF}/{GFG}{EFG}{6AGFE}{8DG}/E",
   "notes": "| C5 e  G5 s  F5 s  E5 e  D5 s  C5 s  D5 e  G4 e  G5 e  G5 s  F5 s | E5 e  D5 s  E5 s  C5 e  D5 s  E5 s  F5 e  E5 s  F5 s  D5 e  E5 s  F5 s | G5 e  F5 s  G5 s  E5 e  F5 s  G5 s  A5 s  G5 s  F5 s  E5 s  D5 e  G5 e | E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'E{6FG}{8FEDC}/2C4,nB8-'D/2C,4nB-/",
    "notes": "| Eb4 q.  F4 s  G4 s  F4 e  Eb4 e  D4 e  C4 e | C4 h  B3 q  rest e  D4 e | C4 h  B3 q  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4C^'F''C^'F''8C^'F6-{''DC'BAG}/i/!{F3AB''6C'A}!f!{G3B''C6D'B}!f/{F3AB''6C'A}",
    "notes": "| [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "=1/1''D/2D8D6DD8DD/1E/F/{8.E6D}4C8'BBBB/{8.''C6D}4E8-{6'AxG}{A''C'B''D}/",
    "notes": "| rest | D5 w | D5 h  D5 e  D5 s  D5 s  D5 e  D5 e | E5 w | F#5 w | E5 e.  D5 s  C#5 q  B4 e  B4 e  B4 e  B4 e | C#5 e.  D5 s  E5 q  rest e  A4 s  G#4 s  A4 s  C#5 s  B4 s  D5 s |",
    "text": "Gloria, in excelsis Deo et in terra pax"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "=3/{''8C6GF}{8E6DC}{8D'G}{''G6GF}/{8E6DE}{8C6DE}{8F6EF}{8D6EF}/",
    "notes": "| rest x3 bars | C5 e  G5 s  F5 s  E5 e  D5 s  C5 s  D5 e  G4 e  G5 e  G5 s  F5 s | E5 e  D5 s  E5 s  C5 e  D5 s  E5 s  F5 e  E5 s  F5 s  D5 e  E5 s  F5 s |"
   }
  }
 },
 {
  "item": "RZLBN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/4",
   "voice": "keyb",
   "pae": "''4.D6FEGFED/q8xG4.A6BAGFED/q8D4.E6GFAGFE/EDCD'4A-/",
   "notes": "| D5 q.  F#5 s  E5 s  G5 s  F#5 s  E5 s  D5 s | G#5 e(g)  A5 q.  B5 s  A5 s  G#5 s  F#5 s  E5 s  D5 s | D5 e(g)  E5 q.  G5 s  F#5 s  A5 s  G5 s  F#5 s  E5 s | E5 s  D5 s  C#5 s  D5 s  A4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "",
    "pae": "''4.D6FEGFED/q8xG4.A6BANGFED/q8xD4.E",
    "notes": "| D5 q.  F#5 s  E5 s  G5 s  F#5 s  E5 s  D5 s | G#5 e(g)  A5 q.  B5 s  A5 s  G#5 s  F#5 s  E5 s  D5 s | D#5 e(g)  E5 q. |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "gAr2''A8{GF}/{EFC'A}4F/''gE8'''{DC''BG}4E/i/'gA2''A8{GF}/",
    "notes": "| A4 e(g)  A5 h  G5 e  F5 e | E5 e  F5 e  C5 e  A4 e  F4 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | A4 e(g)  A5 h  G5 e  F5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "''4C/4.F{8AGB}/{AGFAGB}/{AGFAGB}/{8.A6G}4F",
    "notes": "| C5 q | F5 q.  A5 e  G5 e  Bb5 e | A5 e  G5 e  F5 e  A5 e  G5 e  Bb5 e | A5 e  G5 e  F5 e  A5 e  G5 e  Bb5 e | A5 e.  G5 s  F5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "3/4",
    "voice": "S coro",
    "pae": "4''C8{ED}{C'B}/2A4A/B8{''DC}{'BA}/4GAB/",
    "notes": "| C5 q  Eb5 e  Db5 e  C5 e  Bb4 e | Ab4 h  Ab4 q | Bb4 q  Db5 e  C5 e  Bb4 e  Ab4 e | G4 q  Ab4 q  Bb4 q |",
    "text": "Zu seiner Ehre zu seinem Ruhme"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
