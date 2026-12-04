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
  "item": "NMMSZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "q8''D6338{C'B''C'A}6-{''FCxC}q8E6338{DCD'B}8-''D/3{EFGA8B}",
   "notes": "| D5 e(g)  C5 s  Bb4 32nd  C5 32nd  A4 e  rest s  F5 s  C5 s  Db5 s  E5 e(g)  D5 s  Db5 32nd  D5 32nd  Bb4 e  rest e  D5 e | E5 32nd  F5 32nd  G5 32nd  A5 32nd  Bb5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.''D3{DEFG}4.A3{AnB'''xC''A}/8'''DDq6C8''{Bq6A8xG}q8G4.A3{ABAB}/8'''{CCq''6B8Aq6G8xF}8.G",
    "notes": "| D5 q.  D5 32nd  E5 32nd  F5 32nd  G5 32nd  A5 q.  A5 32nd  B5 32nd  Db6 32nd  A5 32nd | D6 e  D6 e  C6 s(g)  Bb5 e  A5 s(g)  Ab5 e  Ab5 e(g)  A5 q.  A5 32nd  Bb5 32nd  A5 32nd  Bb5 32nd | C6 e  C6 e  Bb5 s(g)  A5 e  G5 s(g)  Gb5 e  G5 e. |"
   },
   "B": {
    "clef": "C+1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "2G4AAB''C2D'G4AAB''C2D'G",
    "notes": "| G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima |",
    "text": "Fecit potentiam, in brachio suo"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vlc",
    "pae": "8-{,,xGAnB}{,xCDEC}/-{,,xGA,xC}{DEFD}/-{,,xGA,xD}{EFGE}/",
    "notes": "| rest e  Ab2 e  A2 e  B2 e  Db3 e  D3 e  E3 e  Db3 e | rest e  Ab2 e  A2 e  Db3 e  D3 e  E3 e  F3 e  D3 e | rest e  Ab2 e  A2 e  Eb3 e  E3 e  F3 e  G3 e  E3 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "q''6D{C'3B''C'8A}6-{''FCxC}qE{D3CD'8B}-''D/{3EFGA8B+}{3BABABGFE}q6G{3FEFG8F}4-/",
    "notes": "| D5 s(g)  C5 s  Bb4 32nd  C5 32nd  A4 e  rest s  F5 s  C5 s  Db5 s  E5 s(g)  D5 s  Db5 32nd  D5 32nd  Bb4 e  rest e  D5 e | E5 32nd  F5 32nd  G5 32nd  A5 32nd  Bb5 e~  Bb5 32nd  A5 32nd  Bb5 32nd  A5 32nd  Bb5 32nd  G5 32nd  F5 32nd  E5 32nd  G5 s(g)  F5 32nd  E5 32nd  F5 32nd  G5 32nd  F5 e  rest q |"
   }
  }
 },
 {
  "item": "KKTLZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "i",
   "pae": "6'B/2.B+/{8B''FDE}4F/G4.F8E/2.D/",
   "notes": "| Bb4 s | Bb4 h.~ | Bb4 e  F5 e  D5 e  Eb5 e  F5 q | G5 q  F5 q.  Eb5 e | D5 h. |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "C1",
    "pae": "'1.F2F''1.C'2AB''C1DC9-1-4-'B2B4A/",
    "notes": "| F4 w.  F4 h  C5 w.  A4 h  Bb4 h  C5 h  D5 w  C5 w  rest breve  rest w  rest q  Bb4 q  Bb4 h  A4 q |",
    "text": "Tamquam aurum"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=2/'4BB-/''F8DEFG/{F6ED}4D-/",
    "notes": "| rest x2 bars | Bb4 q  Bb4 q  rest q | F5 q  D5 e  Eb5 e  F5 e  G5 e | F5 e  Eb5 s  D5 s  D5 q  rest q |",
    "text": "Senti se mai per sorte"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "C1",
    "pae": "'1.F2F''1.C'2AB''C1DC9-1-4-'B2B4A/",
    "notes": "| F4 w.  F4 h  C5 w.  A4 h  Bb4 h  C5 h  D5 w  C5 w  rest breve  rest w  rest q  Bb4 q  Bb4 h  A4 q |",
    "text": "Tanquam aurum in fornace probavi"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{''8.D6bE8FD}{8.G6G8.F6bE}/4D{8.C6D}4bE{8.D6bE}/",
    "notes": "| D5 e.  Eb5 s  F5 e  D5 e  G5 e.  G5 s  F5 e.  Eb5 s | D5 q  C5 e.  D5 s  Eb5 q  D5 e.  Eb5 s |"
   }
  }
 },
 {
  "item": "ZWKGB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "i",
   "pae": "6'B/4B6-{''FDE}{8FD}4G/{8FD}{6'GAB''C}{DEFG}{8.C6'B}/",
   "notes": "| Bb4 s | Bb4 q  rest s  F5 s  D5 s  Eb5 s  F5 e  D5 e  G5 q | F5 e  D5 e  G4 s  A4 s  Bb4 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  C5 e.  Bb4 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4'GA8B6''CD8EC/8D'G-{6AB}8''CCCC/866C{'BA}B{''CD}",
    "notes": "| G4 q  A4 q  B4 e  C5 s  D5 s  E5 e  C5 e | D5 e  G4 e  rest e  A4 s  B4 s  C5 e  C5 e  C5 e  C5 e | C5 e  B4 s  A4 s  B4 e  C5 s  D5 s |",
    "text": "Sento che nel mio petto"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{''8.D6bE8FD}{8.G6G8.F6bE}/4D{8.C6D}4bE{8.D6bE}/",
    "notes": "| D5 e.  Eb5 s  F5 e  D5 e  G5 e.  G5 s  F5 e.  Eb5 s | D5 q  C5 e.  D5 s  Eb5 q  D5 e.  Eb5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C8-{3'CDEF}4G8.-3{GAB}/{''8CC'BA}4G4-/,4A8-{3AB'CD}'4E8.-3{EFG}/",
    "notes": "| C4 q  rest e  C4 32nd  D4 32nd  E4 32nd  F4 32nd  G4 q  rest e.  G4 32nd  A4 32nd  B4 32nd | C5 e  C5 e  B4 e  A4 e  G4 q  rest q | A3 q  rest e  A3 32nd  B3 32nd  C4 32nd  D4 32nd  E4 q  rest e.  E4 32nd  F4 32nd  G4 32nd |"
   },
   "D": {
    "clef": "C+1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "2G4AAB''C2D'G4AAB''C2D'G",
    "notes": "| G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima |",
    "text": "Fecit potentiam, in brachio suo"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
