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

## Your batch file (batch_08.json)

```json
[
 {
  "item": "QFSZJ",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "cemb",
   "pae": "2''D6{C'B}{AG}/8q''D4C2'A/8448B''DG'B/8qB4A8{GFED}//",
   "notes": "| D5 h  C5 s  B4 s  A4 s  G4 s | D5 e(g)  C5 q  A4 h | B4 e  D5 q  G5 q  B4 e | B4 e(g)  A4 q  G4 e  F#4 e  E4 e  D4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "''gFgGA2G{6nFEDC}/{8GF}2D/8E4G'''C8''E/{ED}{C'B}{AG}",
    "notes": "| F5 e(g)  G5 e(g)  A5 q  G5 h  F5 s  E5 s  D5 s  C5 s | G5 e  F5 e  D5 h | E5 e  G5 q  C6 q  E5 e | E5 e  D5 e  C5 e  B4 e  A4 e  G4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "''2G{6FEDC}/{8.G6F}2D/8E4G'''C''8E/",
    "notes": "| G5 h  F5 s  E5 s  D5 s  C5 s | G5 e.  F5 s  D5 h | E5 e  G5 q  C6 q  E5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "i",
    "pae": "2''D{6C'BAG}/q8''D4C2'A/{8B''DDGG'B}/{BAGFED}",
    "notes": "| D5 h  C5 s  B4 s  A4 s  G4 s | D5 e(g)  C5 q  A4 h | B4 e  D5 e  D5 e  G5 e  G5 e  B4 e | B4 e  A4 e  G4 e  F#4 e  E4 e  D4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "''2G{6FEDC}/{8.G6F}2D/8E4G'''C''8E/",
    "notes": "| G5 h  F5 s  E5 s  D5 s  C5 s | G5 e.  F5 s  D5 h | E5 e  G5 q  C6 q  E5 e |"
   }
  }
 },
 {
  "item": "FLZXR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "S",
   "pae": "=24/2-4-8-'A/4''DDDD/D+{6DEFG}{AGFE}{DC'BA}/4''D6{DEFG}{AGFE}{DC'BA}/4GF2-/",
   "notes": "| rest x24 bars | rest h  rest q  rest e  A4 e | D5 q  D5 q  D5 q  D5 q | D5 q~  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | D5 q  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | G4 q  F#4 q  rest h |",
   "text": "Exsultet dies clara"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "T 1 coro",
    "pae": "=15/4-8-4-8''C/2.F+/F/4F8-4-8F/4F8-",
    "notes": "| rest x15 bars | rest q  rest e  rest q  C5 e | F5 h.~ | F5 h. | F5 q  rest e  rest q  F5 e | F5 q  rest e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "8-/=24/2-4-8-'A/4''DDDD/D+{6DEFG}{AGFE}{DC'BA}/i/4GF2-/",
    "notes": "| rest e | rest x24 bars | rest h  rest q  rest e  A4 e | D5 q  D5 q  D5 q  D5 q | D5 q~  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | D5 q~  D5 s  E5 s  F#5 s  G5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s  B4 s  A4 s | G4 q  F#4 q  rest h |",
    "text": "Tempeste il mar minaccia"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "T 1",
    "pae": "'4B/''2EE/E4-E/4.F",
    "notes": "| Bb4 q | Eb5 h  Eb5 h | Eb5 h  rest q  Eb5 q | F5 q. |",
    "text": "Sag an mein Lied sag an"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "V 5 solo",
    "pae": "2-'A+/A''D/DD+/DD/",
    "notes": "| rest h  A4 h~ | A4 h  D5 h | D5 h  D5 h~ | D5 h  D5 h |",
    "text": "Su l'ampia fronte"
   }
  }
 },
 {
  "item": "VVHRD",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "S",
   "pae": "=1/2-4-'8G''C/'BG4--''8DG/EC4--'8G''C/{6'AB''C'B}{A''C'BA}{B''CD'B}{''CDC'B}/",
   "notes": "| rest | rest h  rest q  G4 e  C5 e | B4 e  G4 e  rest q  rest q  D5 e  G5 e | E5 e  C5 e  rest q  rest q  G4 e  C5 e | A4 s  B4 s  C5 s  B4 s  A4 s  C5 s  B4 s  A4 s  B4 s  C5 s  D5 s  B4 s  C5 s  D5 s  C5 s  B4 s |",
   "text": "Fuggir voglio il dio d'amor"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "4-'EA/xGE-/-B''E4.8/C'B4A/",
    "notes": "| rest q  E4 q  A4 q | G#4 q  E4 q  rest q | rest q  B4 q  E5 q | C5 q.  B4 e  A4 q |",
    "text": "Vorrei dire un non so che"
   },
   "B": {
    "clef": "C-3",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "A",
    "pae": "4-'8CF/EC4--8G''C/'AF4--{8CF}/{6DEFE}{DFED}{EFGF}{EGFE}/8F",
    "notes": "| rest q  C4 e  F4 e | E4 e  C4 e  rest q  rest q  G4 e  C5 e | A4 e  F4 e  rest q  rest q  C4 e  F4 e | D4 s  E4 s  F4 s  E4 s  D4 s  F4 s  E4 s  D4 s  E4 s  F4 s  G4 s  F4 s  E4 s  G4 s  F4 s  E4 s | F4 e |",
    "text": "Fuggir voglio il dio d'amor"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "V",
    "pae": "4-'EA/xGE-/-B''E/4.C'8B4A/",
    "notes": "| rest q  E4 q  A4 q | G#4 q  E4 q  rest q | rest q  B4 q  E5 q | C5 q.  B4 e  A4 q |",
    "text": "Vorrei dire un non so che"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "4-'8A''DC'A''EA/F6GF8.E6D8E'6A''F8.D6D/8E'A",
    "notes": "| rest q  A4 e  D5 e  C#5 e  A4 e  E5 e  A5 e | F#5 e  G5 s  F#5 s  E5 e.  D5 s  E5 e  A4 s  F#5 s  D5 e.  D5 s | E5 e  A4 e |",
    "text": "E pur giunto il dì"
   }
  }
 },
 {
  "item": "VLPHT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''{8EEEE}{EEEE}/{EExDD}4E4-/'{8BB''CC}{'BB''CC}/",
   "notes": "| E5 e  E5 e  E5 e  E5 e  E5 e  E5 e  E5 e  E5 e | E5 e  E5 e  D#5 e  D#5 e  E5 q  rest q | B4 e  B4 e  C5 e  C5 e  B4 e  B4 e  C5 e  C5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''{D6E'G}8{FG}{B6''C'B}8{AtG}/8''{D6E'G}8{FG}6''{DEDE}8.{D6E}/",
    "notes": "| D5 e  E5 s  G4 s  F#4 e  G4 e  B4 e  C5 s  B4 s  A4 e  G4 e | D5 e  E5 s  G4 s  F#4 e  G4 e  D5 s  E5 s  D5 s  E5 s  D5 e.  E5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "T 1",
    "pae": "4'B/2''E4E{8FG}/{GF}ED4E8-'B/''C'B4--",
    "notes": "| Bb4 q | Eb5 h  Eb5 q  F5 e  G5 e | G5 e  F5 e  Eb5 e  D5 e  Eb5 q  rest e  Bb4 e | C5 e  Bb4 e  rest q  rest q |",
    "text": "Die Welt scheint zur Freude gemacht"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "6{''EFEF}{EFEF}{EDED}{EDED}/{FGFG}{FGFG}{FEFE}{FEFE}/{GAGA}{GAGA}{GAGA}{GAGA}/",
    "notes": "| E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s | F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s | G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "A",
    "pae": "1'A/A/B/2AB/2A4GF/1G/A/",
    "notes": "| A4 w | A4 w | Bb4 w | A4 h  Bb4 h | A4 h  G4 q  F4 q | G4 w | A4 w |",
    "text": "Ojos claros y serenos"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
