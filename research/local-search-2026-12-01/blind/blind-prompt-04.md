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
  "item": "HQXMW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "6-'A/''4D'A''DF/E'A-''E/E{8CE}{'6AB''CD}{EFGE}/",
   "notes": "| rest s  A4 s | D5 q  A4 q  D5 q  F#5 q | E5 q  A4 q  rest q  E5 q | E5 q  C#5 e  E5 e  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s  E5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S solo",
    "pae": "8'G/''C'G''CED'G-''D/{6D'B}{BA}{AG}{GF}8FE",
    "notes": "| G4 e | C5 e  G4 e  C5 e  E5 e  D5 e  G4 e  rest e  D5 e | D5 s  B4 s  B4 s  A4 s  A4 s  G4 s  G4 s  F4 s  F4 e  E4 e |",
    "text": "Io son quel gelsomino"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'6A/''4D'A''DF/E'A-''E/E{8CE}'{6AB''CD}{EFGE}/{8FD}4A-",
    "notes": "| A4 s | D5 q  A4 q  D5 q  F#5 q | E5 q  A4 q  rest q  E5 q | E5 q  C#5 e  E5 e  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s  E5 s | F#5 e  D5 e  A5 q  rest q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "S",
    "pae": "8-/=15/2-4-8-'A/4''D'A''DF/E'A-''E/EC'AG/",
    "notes": "| rest e | rest x15 bars | rest h  rest q  rest e  A4 e | D5 q  A4 q  D5 q  F#5 q | E5 q  A4 q  rest q  E5 q | E5 q  C#5 q  A4 q  G4 q |",
    "text": "Vos caeli lumen date"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "4'AD2-/4''D'A2-/4''D8-'A4.''D8F/4E'A''E-/",
    "notes": "| A4 q  D4 q  rest h | D5 q  A4 q  rest h | D5 q  rest e  A4 e  D5 q.  F#5 e | E5 q  A4 q  E5 q  rest q |",
    "text": "Taci no non è romano"
   }
  }
 },
 {
  "item": "ZQMSD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "2/4",
   "voice": "cl",
   "pae": "2-/4-8-{6'GA}/{BnA''C'A}{8Bq6D8E}/'B4''G{6FE}/{AGAG}{FnEFbE}/{EDGF}{EDC'B}/",
   "notes": "| rest h | rest q  rest e  G4 s  Ab4 s | Bb4 s  A4 s  C5 s  A4 s  Bb4 e  D4 s(g)  Eb4 e | Bb4 e  G5 q  F5 s  Eb5 s | Ab5 s  G5 s  Ab5 s  G5 s  F5 s  E5 s  F5 s  Eb5 s | Eb5 s  D5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''E{8.E6E}4G6{FEDC}/2'Bqq{6''DC}r{8'BB''EG}/4B{8.B6B}4GE/DE-{6'nB''CDC}/4F{8.F6F}4F{6'nB''CDC}/",
    "notes": "| Eb5 q  Eb5 e.  Eb5 s  G5 q  F5 s  Eb5 s  D5 s  C5 s | Bb4 h  D5 s(g)  C5 s(g)  Bb4 e  Bb4 e  Eb5 e  G5 e | Bb5 q  Bb5 e.  Bb5 s  G5 q  Eb5 q | D5 q  Eb5 q  rest q  B4 s  C5 s  D5 s  C5 s | F5 q  F5 e.  F5 s  F5 q  B4 s  C5 s  D5 s  C5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "F8FF4ED/2G4FG/AB4.B8B/4A''DC'B/4.A8A4xGnG/FEDF/FE-",
    "notes": "| F#4 q  F#4 e  F#4 e  E4 q  D4 q | G4 h  F#4 q  G4 q | A4 q  B4 q  B4 q.  B4 e | A4 q  D5 q  C#5 q  B4 q | A4 q.  A4 e  G#4 q  G4 q | F#4 q  E4 q  D4 q  F#4 q | F#4 q  E4 q  rest q |",
    "text": "Sanctificavit Moyses altare Domino"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "6''G/4.G3-{GFE4}D8{C6'BA}/{8BG}{''8.G6G}{8G6AB}4xF/",
    "notes": "| G5 s | G5 q.  rest 32nd  G5 32nd  F5 32nd  Eb5 32nd  D5 q  C5 e  Bb4 s  A4 s | Bb4 e  G4 e  G5 e.  G5 s  G5 e  A5 s  Bb5 s  Gb5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "''4G+{6GGFE}{8.D6C'8.B6A}/4G+{6GAB''C}4D+{3DDExFGAB'''C}/4D",
    "notes": "| G5 q~  G5 s  G5 s  F5 s  Eb5 s  D5 e.  C5 s  Bb4 e.  A4 s | G4 q~  G4 s  A4 s  Bb4 s  C5 s  D5 q~  D5 32nd  D5 32nd  Eb5 32nd  Gb5 32nd  G5 32nd  A5 32nd  Bb5 32nd  C6 32nd | D6 q |"
   }
  }
 },
 {
  "item": "XWCJP",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "2/4",
   "voice": "vl 2",
   "pae": "8-/'{FEFG}/4F8{EG}/{FEFG}/4F8{EF}/4FG/2A/",
   "notes": "| rest e | F#4 e  E4 e  F#4 e  G4 e | F#4 q  E4 e  G4 e | F#4 e  E4 e  F#4 e  G4 e | F#4 q  E4 e  F#4 e | F#4 q  G4 q | A4 h |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "org",
    "pae": "4-'CGG/2(F)4-''C/8'{BnA}8.{G6A}4BA/2(G)4-8{BnA}/{GnA}4BAG/2nA(G)/",
    "notes": "| rest q  C4 q  G4 q  G4 q | F4 h  rest q  C5 q | Bb4 e  A4 e  G4 e.  A4 s  Bb4 q  A4 q | G4 h  rest q  Bb4 e  A4 e | G4 e  A4 e  Bb4 q  A4 q  G4 q | A4 h  G4 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 2",
    "pae": "$xFC -/{8FEFG}/4F{8EG}/{8FEFG}/4F{8EG}/4FG/2A/{8AGGF}/4F8E-/",
    "notes": "| rest q | F#4 e  E4 e  F#4 e  G4 e | F#4 q  E4 e  G4 e | F#4 e  E4 e  F#4 e  G4 e | F#4 q  E4 e  G4 e | F#4 q  G4 q | A4 h | A4 e  G4 e  G4 e  F#4 e | F#4 q  E4 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "",
    "pae": "{8DE}/4.F{8EDF}/4E-{8DE}/4.F{8EDF}/4E-",
    "notes": "| D4 e  E4 e | F4 q.  E4 e  D4 e  F4 e | E4 q  rest q  D4 e  E4 e | F4 q.  E4 e  D4 e  F4 e | E4 q  rest q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org",
    "pae": "4-'DAA/2(G)4-''D/8{C'B}{8.A6B}4''C'B/2(A)4-8''{C'B}/8.{A6B}4''C'BA//2B(A)/",
    "notes": "| rest q  D4 q  A4 q  A4 q | G4 h  rest q  D5 q | C5 e  B4 e  A4 e.  B4 s  C5 q  B4 q | A4 h  rest q  C5 e  B4 e | A4 e.  B4 s  C5 q  B4 q  A4 q | B4 h  A4 h |"
   }
  }
 },
 {
  "item": "DSBMF",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "'''{8CC}/4''GE/FA/{8GFED}/4C{8DE}/",
   "notes": "| C6 e  C6 e | G5 q  E5 q | F5 q  A5 q | G5 e  F5 e  E5 e  D5 e | C5 q  D5 e  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "pf",
    "pae": "2-4-{''8FF}/4C'AB''D/{8C'BAG}4F{8GA}/4BAGF/",
    "notes": "| rest h  rest q  F5 e  F5 e | C5 q  A4 q  Bb4 q  D5 q | C5 e  Bb4 e  A4 e  G4 e  F4 q  G4 e  A4 e | Bb4 q  A4 q  G4 q  F4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "guit 1",
    "pae": "{6.''A3A}/{8EC}{DF}/{6EDC'B}8A",
    "notes": "| A5 s.  A5 32nd | E5 e  C#5 e  D5 e  F#5 e | E5 s  D5 s  C#5 s  B4 s  A4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'''C8C4C-/2-4-8-{''GEF}/{6AGFE}{8GF}4E-/",
    "notes": "| C6 q.  C6 e  C6 q  rest q | rest h  rest q  rest e  G5 e  E5 e  F5 e | A5 s  G5 s  F5 s  E5 s  G5 e  F5 e  E5 q  rest q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S solo",
    "pae": "=3/2-4-8''FF/4C'AB''D/{8C'BAG}4F8GA/",
    "notes": "| rest x3 bars | rest h  rest q  F5 e  F5 e | C5 q  A4 q  Bb4 q  D5 q | C5 e  Bb4 e  A4 e  G4 e  F4 q  G4 e  A4 e |",
    "text": "Stille sachte müsst ihr der Gefahr entgehen"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
