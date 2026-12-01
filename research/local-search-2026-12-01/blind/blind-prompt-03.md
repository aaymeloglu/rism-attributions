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
  "item": "VCJNM",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "S",
   "pae": "=2/''2.E'8B''E/2.Gq6F{8E6DC}/{'8BA}4A2-/",
   "notes": "| rest x2 bars | Eb5 h.  Bb4 e  Eb5 e | G5 h.  F5 s(g)  Eb5 e  D5 s  C5 s | Bb4 e  Ab4 e  Ab4 q  rest h |",
   "text": "Rache o welche Freuden"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "=12/''2E+/6{E'B}''EGq8F8.E6D/8CC",
    "notes": "| rest x12 bars | Eb5 h~ | Eb5 s  Bb4 s  Eb5 s  G5 s  F5 e(g)  Eb5 e.  D5 s | C5 e  C5 e |",
    "text": "Mentre ti lascio o figlia"
   },
   "B": {
    "clef": "C-4",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "T",
    "pae": "=12/2'E+/6{E,B}'EG8qF8.6ED/8CC",
    "notes": "| rest x12 bars | Eb4 h~ | Eb4 s  Bb3 s  Eb4 s  G4 s  F4 e(g)  Eb4 e.  D4 s | C4 e  C4 e |",
    "text": "Mentre ti lascio o figlia"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "S",
    "pae": "=2/2.''E8'B''E/2.Gqq6Fr8E6{DC}/8'{BA}4A2-/1-/2''F4.8DF/2A8{AF}{D'A}/{AG}4G-",
    "notes": "| rest x2 bars | Eb5 h.  Bb4 e  Eb5 e | G5 h.  F5 s(g)  Eb5 e  D5 s  C5 s | Bb4 e  Ab4 e  Ab4 q  rest h | rest w | F5 h  D5 q.  F5 e | Ab5 h  Ab5 e  F5 e  D5 e  Ab4 e | Ab4 e  G4 e  G4 q  rest q |",
    "text": "Salve Salve Regina mater misericordie"
   },
   "D": {
    "clef": "C-4",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "T",
    "pae": "=12/2'E+/{6E,B}'EGq6F8.E6D/8CC",
    "notes": "| rest x12 bars | Eb4 h~ | Eb4 s  Bb3 s  Eb4 s  G4 s  F4 s(g)  Eb4 e.  D4 s | C4 e  C4 e |",
    "text": "Mentre ti lascio o figlia"
   }
  }
 },
 {
  "item": "KFZRG",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "8-/{6EGEG}{EGEG}/{DFDF}{DFDF}/{DFDF}{DFDF}/{EGEG}{EGEG}/{FAFA}4F/",
   "notes": "| rest e | Eb4 s  G4 s  Eb4 s  G4 s  Eb4 s  G4 s  Eb4 s  G4 s | D4 s  F4 s  D4 s  F4 s  D4 s  F4 s  D4 s  F4 s | D4 s  F4 s  D4 s  F4 s  D4 s  F4 s  D4 s  F4 s | Eb4 s  G4 s  Eb4 s  G4 s  Eb4 s  G4 s  Eb4 s  G4 s | F4 s  Ab4 s  F4 s  Ab4 s  F4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''8(-{CE})(-{CE})(-{CE})(-{CE})/(-{'B''D})(-{'B''D})(-{'B''D})(-{'B''D})/",
    "notes": "| rest e(3:2)  C5 e(3:2)  E5 e(3:2)  rest e(3:2)  C5 e(3:2)  E5 e(3:2)  rest e(3:2)  C5 e(3:2)  E5 e(3:2)  rest e(3:2)  C5 e(3:2)  E5 e(3:2) | rest e(3:2)  B4 e(3:2)  D5 e(3:2)  rest e(3:2)  B4 e(3:2)  D5 e(3:2)  rest e(3:2)  B4 e(3:2)  D5 e(3:2)  rest e(3:2)  B4 e(3:2)  D5 e(3:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl",
    "pae": "!''8{GBGB}!f/i/!{FAFA}!f/i/",
    "notes": "| G5 e  B5 e  G5 e  B5 e  G5 e  B5 e  G5 e  B5 e | G5 e  B5 e  G5 e  B5 e  G5 e  B5 e  G5 e  B5 e | F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e | F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "!8''{GBGB}!f/i/!{FAFA}!f/i/",
    "notes": "| G5 e  B5 e  G5 e  B5 e  G5 e  B5 e  G5 e  B5 e | G5 e  B5 e  G5 e  B5 e  G5 e  B5 e  G5 e  B5 e | F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e | F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "b",
    "pae": "442,,G--/G--/!{6,GBGB}!f!{FAFA}!f/",
    "notes": "| G2 q  rest q  rest h | G2 q  rest q  rest h | G3 s  B3 s  G3 s  B3 s  G3 s  B3 s  G3 s  B3 s  F#3 s  A3 s  F#3 s  A3 s  F#3 s  A3 s  F#3 s  A3 s |"
   }
  }
 },
 {
  "item": "CZWBJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "{(8'DFE)}{(DFE)}{(DFA)}{(''DDD)}/{('DFE)}{(DFE)}{(DFA)}{(''DDD)}/",
   "notes": "| D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  A4 e(3:2)  D5 e(3:2)  D5 e(3:2)  D5 e(3:2) | D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  A4 e(3:2)  D5 e(3:2)  D5 e(3:2)  D5 e(3:2) |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "(8'DFE)(8DFE)(8DFA)(8''DDD)/(8'DFE)(8DFE)",
    "notes": "| D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  A4 e(3:2)  D5 e(3:2)  D5 e(3:2)  D5 e(3:2) | D4 e(3:2)  F4 e(3:2)  E4 e(3:2)  D4 e(3:2)  F4 e(3:2)  E4 e(3:2) |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'GG/''2C{'8B''C'B''C}/2G{8GFDF}/{FEDC}{'BA''FD}/",
    "notes": "| G4 q  G4 q | C5 h  B4 e  C5 e  B4 e  C5 e | G5 h  G5 e  F5 e  D5 e  F5 e | F5 e  E5 e  D5 e  C5 e  B4 e  A4 e  F5 e  D5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "4''GD4.G8B/{6AGFE}{8DC}{C'B}-B/{6A''C8'B}{6A''C8'B}A4''F8G/",
    "notes": "| G5 q  D5 q  G5 q.  B5 e | A5 s  G5 s  F#5 s  E5 s  D5 e  C5 e  C5 e  B4 e  rest e  B4 e | A4 s  C5 s  B4 e  A4 s  C5 s  B4 e  A4 e  F#5 q  G5 e |"
   },
   "D": {
    "clef": "G+2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "1.''D2EDC'B''DC'BA1''C2'B1A",
    "notes": "| D5 semibrevis  E5 minima  D5 minima  C5 minima  B4 minima  D5 minima  C5 minima  B4 minima  A4 minima  C5 semibrevis  B4 minima  A4 semibrevis |",
    "text": "Vidit Dominus Petrum et Andream"
   }
  }
 },
 {
  "item": "KBSGG",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "S",
   "pae": "=15/2-4-8-'A//''4D'A''DF/E'A-''E/EC'AG/",
   "notes": "| rest x15 bars | rest h  rest q  rest e  A4 e | D5 q  A4 q  D5 q  F#5 q | E5 q  A4 q  rest q  E5 q | E5 q  C#5 q  A4 q  G4 q |",
   "text": "Vedrai con tuo periglio"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCGDA",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "=2//'4F8B4F8B/''4D8C4.'G/",
    "notes": "| rest x2 bars | F#4 q  B4 e  F#4 q  B4 e | D#5 q  C#5 e  G#4 q. |",
    "text": "Komm o komm Geselle mein"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "'6-/=15/2-4-8-'A/''4D'A''DF/E'A-''E/EC'AG/FA-''F/GE'AG/FD2-/",
    "notes": "| rest s | rest x15 bars | rest h  rest q  rest e  A4 e | D5 q  A4 q  D5 q  F#5 q | E5 q  A4 q  rest q  E5 q | E5 q  C#5 q  A4 q  G4 q | F#4 q  A4 q  rest q  F#5 q | G5 q  E5 q  A4 q  G4 q | F#4 q  D4 q  rest h |",
    "text": "Vedrai con tuo periglio"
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
    "pae": "=6/2-'4.A8A/''4D'A''4.D8F/4E'A",
    "notes": "| rest x6 bars | rest h  A4 q.  A4 e | D5 q  A4 q  D5 q.  F#5 e | E5 q  A4 q |",
    "text": "Sei willkommen teurer Friede"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
