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

## Your batch file (batch_02.json)

```json
[
 {
  "item": "DXJFK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "8-{''8E'B''E}{8CE'B''E}/{8CE}{'8B''E}{'8A''EF'B}/{'8xGE}2A4xG/",
   "notes": "| rest e  E5 e  B4 e  E5 e  C5 e  E5 e  B4 e  E5 e | C5 e  E5 e  B4 e  E5 e  A4 e  E5 e  F5 e  B4 e | G#4 e  E4 e  A4 h  G#4 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "cemb with text",
    "pae": "4.''D3qq{EDCD}r8'B4.''E3qq{FEDE}r8C/4F3qq{GA}Br8.{B8qA6G}8.{F6FGFED}/8GG6{FE}{DC}8C4'B8'A/",
    "notes": "| D5 q.  Eb5 32nd(g)  D5 32nd(g)  C5 32nd(g)  D5 32nd(g)  Bb4 e  Eb5 q.  F5 32nd(g)  Eb5 32nd(g)  D5 32nd(g)  Eb5 32nd(g)  C5 e | F5 q  G5 32nd(g)  A5 32nd(g)  Bb5 32nd(g)  Bb5 e.  A5 e(g)  G5 s  F5 e.  F5 s  G5 s  F5 s  Eb5 s  D5 s | G5 e  G5 e  F5 s  Eb5 s  D5 s  C5 s  C5 e  Bb4 q  A4 e |",
    "text": "Sieh' da träum' ich wieder lächle lieber Mond"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''C/4FF6{FEDC}{'BAGF}/8{''EFGF}4E-/",
    "notes": "| C5 e | F5 q  F5 q  F5 s  E5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  F4 s | E5 e  F5 e  G5 e  F5 e  E5 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'GG/''2C{'8B''C'B''C}/2G{8GFDF}/{FEDC}{'BA''FD}/",
    "notes": "| G4 q  G4 q | C5 h  B4 e  C5 e  B4 e  C5 e | G5 h  G5 e  F5 e  D5 e  F5 e | F5 e  E5 e  D5 e  C5 e  B4 e  A4 e  F5 e  D5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''8-F{CF}{DFCF}/{DFCF}{'B''FG'B}/{'xAF}2B4xA/{8B''DCE}{DFEG}/4FxGC-/",
    "notes": "| rest e  F#5 e  C#5 e  F#5 e  D5 e  F#5 e  C#5 e  F#5 e | D5 e  F#5 e  C#5 e  F#5 e  B4 e  F#5 e  G5 e  B4 e | A#4 e  F#4 e  B4 h  A#4 q | B4 e  D5 e  C#5 e  E5 e  D5 e  F#5 e  E5 e  G5 e | F#5 q  G#5 q  C#5 q  rest q |"
   }
  }
 },
 {
  "item": "XXFRL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c/",
   "voice": "vl 1 conc",
   "pae": "''2G4.F8E/2D+{8.D6D8.C'6B}/''4.E8E4.D8C/'2B+4B",
   "notes": "| G5 h  F#5 q.  E5 e | D5 h~  D5 e.  D5 s  C5 e.  B4 s | E5 q.  E5 e  D5 q.  C5 e | B4 h~  B4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''C/2'GF/4E''C'BA/2GF/4E''C'BA/G''C'GA/2G4FE/",
    "notes": "| C5 q | G4 h  F4 h | E4 q  C5 q  B4 q  A4 q | G4 h  F4 h | E4 q  C5 q  B4 q  A4 q | G4 q  C5 q  G4 q  A4 q | G4 h  F4 q  E4 q |"
   },
   "B": {
    "clef": "C-3",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "A",
    "pae": "=15/4.-8'F/B{BA}G/F{FE}D/G{GF}E/{6DC}8,B",
    "notes": "| rest x15 bars | rest q.  F4 e | Bb4 e  Bb4 e  A4 e  G4 e | F4 e  F4 e  Eb4 e  D4 e | G4 e  G4 e  F4 e  Eb4 e | D4 s  C4 s  Bb3 e |",
    "text": "L'odiato rivale s'abbatta s'uccida"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "S",
    "pae": "'4B/''E2E{8DC}/'4B2B{8AG}/''4C2C{'8BA}/4AG+{6GABA}{GAFG}/2.E",
    "notes": "| Bb4 q | Eb5 q  Eb5 h  D5 e  C5 e | Bb4 q  Bb4 h  Ab4 e  G4 e | C5 q  C5 h  Bb4 e  Ab4 e | Ab4 q  G4 q~  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  Ab4 s  F4 s  G4 s | Eb4 h. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "4''G/{6EGFA}4G+{8GB'''C''G}/q8G4AG-'''C/8C4''B8Aq6A{8G6FE}{8FF}/",
    "notes": "| G5 q | E5 s  G5 s  F5 s  A5 s  G5 q~  G5 e  B5 e  C6 e  G5 e | G5 e(g)  A5 q  G5 q  rest q  C6 q | C6 e  B5 q  A5 e  A5 s(g)  G5 e  F5 s  E5 s  F5 e  F5 e |"
   }
  }
 },
 {
  "item": "RMSPZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "vl",
   "pae": "8''F/4.F{8'FGA}/4GC{8.''C6'B}/4AF''C/{8.C6D}4.'B8B/",
   "notes": "| F5 e | F5 q.  F4 e  G4 e  A4 e | G4 q  C4 q  C5 e.  Bb4 s | A4 q  F4 q  C5 q | C5 e.  D5 s  Bb4 q.  Bb4 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-4",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "T",
    "pae": "=32/,2.B/'C/4DC,B/AGF/2F4E/2D4-/",
    "notes": "| rest x32 bars | Bb3 h. | C4 h. | D4 q  C4 q  Bb3 q | A3 q  G3 q  F3 q | F3 h  Eb3 q | D3 h  rest q |",
    "text": "E soccorso d’incognita mano"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "488888.3344''A-{'AB''C}/{'B''CD}C-/A-{CDE}/{DEF}E-/",
    "notes": "| A5 q  rest e  A4 e  B4 e  C#5 e | B4 e.  C#5 32nd  D5 32nd  C#5 q  rest q | A5 q  rest e  C#5 e  D5 e  E5 e | D5 e.  E5 32nd  F#5 32nd  E5 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=17/''4D4.D8C/gD4C'B-/G4.G8A/{8.A6B}4B-/2.-/4--8-''E/gE4.D{'6B''D}",
    "notes": "| rest x17 bars | D5 q  D5 q.  C5 e | D5 e(g)  C5 q  B4 q  rest q | G4 q  G4 q.  A4 e | A4 e.  B4 s  B4 q  rest q | rest h. | rest q  rest q  rest e  E5 e | E5 e(g)  D5 q.  B4 s  D5 s |",
    "text": "D'un cor che teme vicino danno"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "''6F/4.F{8'FGA}/4GC{8.''C6'B}/4AF''4C+/{8.C6D}4.'B''8C/4'B4.A",
    "notes": "| F5 s | F5 q.  F4 e  G4 e  A4 e | G4 q  C4 q  C5 e.  Bb4 s | A4 q  F4 q  C5 q~ | C5 e.  D5 s  Bb4 q.  C5 e | Bb4 q  A4 q. |"
   }
  }
 },
 {
  "item": "HLCDV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "vl",
   "pae": "''E-G-/6-{'ExFxG}{AB''CD}2E+/E4EE/EbB+6{BGExC}'{bBGExC}/",
   "notes": "| E5 q  rest q  G5 q  rest q | rest s  E4 s  F#4 s  G#4 s  A4 s  B4 s  C5 s  D5 s  E5 h~ | E5 h  E5 q  E5 q | E5 q  A#5 q~  A#5 s  G5 s  E5 s  C#5 s  A#4 s  G4 s  E4 s  C#4 s |"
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
    "clef": "C+1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "2G4AAB''C2D'G4AAB''C2D'G",
    "notes": "| G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima |",
    "text": "Fecit potentiam, in brachio suo"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl",
    "pae": "4''E-G-/6-{'ExFxG}{AB''CD}2E+/E4EE/",
    "notes": "| E5 q  rest q  G5 q  rest q | rest s  E4 s  F#4 s  G#4 s  A4 s  B4 s  C5 s  D5 s  E5 h~ | E5 h  E5 q  E5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'G{6AB}{8''CD8.6'B''C}/{8C6GFEDC'B}{8A6''AGFEDC}/'{8B6''C'B}4AG-/",
    "notes": "| G4 q.  A4 s  B4 s  C5 e  D5 e  B4 e.  C5 s | C5 e  G5 s  F5 s  E5 s  D5 s  C5 s  B4 s  A4 e  A5 s  G5 s  F5 s  E5 s  D5 s  C5 s | B4 e  C5 s  B4 s  A4 q  G4 q  rest q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
