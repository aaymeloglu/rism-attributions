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

## Your batch file (batch_01.json)

```json
[
 {
  "item": "GWTJF",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "pf",
   "pae": "{''8.E6C}/'4GGG{''8.F6D}/4'GGG{''8.C'6B}/4A{''8.D6C}'4B",
   "notes": "| E5 e.  C5 s | G4 q  G4 q  G4 q  F5 e.  D5 s | G4 q  G4 q  G4 q  C5 e.  B4 s | A4 q  D5 e.  C5 s  B4 q |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "b",
    "pae": ",8{G'C}/,6{BAGF}{EFGA}{GFED}{CDEC}/8{FAFD}{GBGE}/{A'C,A,,A}{B,CFG}/4C",
    "notes": "| G3 e  C4 e | B3 s  A3 s  G3 s  F3 s  E3 s  F3 s  G3 s  A3 s  G3 s  F3 s  E3 s  D3 s  C3 s  D3 s  E3 s  C3 s | F3 e  A3 e  F3 e  D3 e  G3 e  B3 e  G3 e  E3 e | A3 e  C4 e  A3 e  A2 e  B2 e  C3 e  F3 e  G3 e | C3 q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "S",
    "pae": "'4B/''E2E{8DC}/'4B2B{8AG}/''4C2C{'8BA}/4AG+{6GABA}{GAFG}/2.E",
    "notes": "| Bb4 q | Eb5 q  Eb5 h  D5 e  C5 e | Bb4 q  Bb4 h  Ab4 e  G4 e | C5 q  C5 h  Bb4 e  Ab4 e | Ab4 q  G4 q~  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  Ab4 s  F4 s  G4 s | Eb4 h. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "{8.''E6C}/4'GGG{8.''F6D}/4'GGG{8.''C'6B}/4A{8.''D6C}4'B{8.A6B}/4''CDE-",
    "notes": "| E5 e.  C5 s | G4 q  G4 q  G4 q  F5 e.  D5 s | G4 q  G4 q  G4 q  C5 e.  B4 s | A4 q  D5 e.  C5 s  B4 q  A4 e.  B4 s | C5 q  D5 q  E5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''C/4FF6{FEDC}{'BAGF}/8{''EFGF}4E-/",
    "notes": "| C5 e | F5 q  F5 q  F5 s  E5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  F4 s | E5 e  F5 e  G5 e  F5 e  E5 q  rest q |"
   }
  }
 },
 {
  "item": "FXSZC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl",
   "pae": "''8.6{EG}{FA}{GB}{xDF}/{EG}{FE}4xD",
   "notes": "| E5 e.  G5 s  F#5 e.  A5 s  G5 e.  B5 s  D#5 e.  F#5 s | E5 e.  G5 s  F#5 e.  E5 s  D#5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "4.'B8''C{D'BAB}/{8.''F6D8C'B}{BAGF}/{GBA''C}{'B''DCE}/{8.E6D8C'B}{BAGF}",
    "notes": "| Bb4 q.  C5 e  D5 e  Bb4 e  A4 e  Bb4 e | F5 e.  D5 s  C5 e  Bb4 e  Bb4 e  A4 e  G4 e  F4 e | G4 e  Bb4 e  A4 e  C5 e  Bb4 e  D5 e  C5 e  Eb5 e | Eb5 e.  D5 s  C5 e  Bb4 e  Bb4 e  A4 e  G4 e  F4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''8-F{CF}{DFCF}/{DFCF}{'B''FG'B}/{'xAF}2B4xA/{8B''DCE}{DFEG}/4FxGC-/",
    "notes": "| rest e  F#5 e  C#5 e  F#5 e  D5 e  F#5 e  C#5 e  F#5 e | D5 e  F#5 e  C#5 e  F#5 e  B4 e  F#5 e  G5 e  B4 e | A#4 e  F#4 e  B4 h  A#4 q | B4 e  D5 e  C#5 e  E5 e  D5 e  F#5 e  E5 e  G5 e | F#5 q  G#5 q  C#5 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "pf",
    "pae": "4.''E8D8{FEGE}/'4.B8nA{''C'B''E'B}/4G{8.G6G}4GA/8{''C'BnAB}4B4-/",
    "notes": "| Eb5 q.  D5 e  F5 e  Eb5 e  G5 e  Eb5 e | Bb4 q.  A4 e  C5 e  Bb4 e  Eb5 e  Bb4 e | G4 q  G4 e.  G4 s  G4 q  Ab4 q | C5 e  Bb4 e  A4 e  Bb4 e  Bb4 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6E'B''xCxD}{EGFA}{GBDF}{EGFE}/{xDF'xA''C}{'B''AGF}4G-/",
    "notes": "| E5 s  B4 s  C#5 s  D#5 s  E5 s  G5 s  F#5 s  A5 s  G5 s  B5 s  D#5 s  F#5 s  E5 s  G5 s  F#5 s  E5 s | D#5 s  F#5 s  A#4 s  C5 s  B4 s  A5 s  G5 s  F#5 s  G5 q  rest q |"
   }
  }
 },
 {
  "item": "VSCZW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/8",
   "voice": "vl 1",
   "pae": "''3{CD6E}{EDC'B}/8''C4'G/8{AG}-/",
   "notes": "| C5 32nd  D5 32nd  E5 s  E5 s  D5 s  C5 s  B4 s | C5 e  G4 q | A4 e  G4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "{8.''F6E}{8.F6G}/4A{8.A6G}/{8.F6E8.F6C}/4DC",
    "notes": "| F5 e.  E5 s  F5 e.  G5 s | A5 q  A5 e.  G5 s | F5 e.  E5 s  F5 e.  C5 s | D5 q  C5 q |"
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
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "T 1",
    "pae": "4'B/2''E4E{8FG}/{GF}ED4E8-'B/''C'B4--",
    "notes": "| Bb4 q | Eb5 h  Eb5 q  F5 e  G5 e | G5 e  F5 e  Eb5 e  D5 e  Eb5 q  rest e  Bb4 e | C5 e  Bb4 e  rest q  rest q |",
    "text": "Die Welt scheint zur Freude gemacht"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3",
    "voice": "lute",
    "pae": "8{FG}4AA/4G8{FE}4F/4CD8{C,B}/",
    "notes": "| F4 e  G4 e  A4 q  A4 q | G4 q  F4 e  E4 e  F4 q | C4 q  D4 q  C4 e  Bb3 e |"
   }
  }
 },
 {
  "item": "NKNFC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "",
   "pae": "''8E/8qD{8C'6B6A}''{8E'8G}4.A8B/{''6C'6E''6D'6E}{''8E6D6C}{8C'8B}8-",
   "notes": "| E5 e | D5 e(g)  C#5 e  B4 s  A4 s  E5 e  G#4 e  A4 q.  B4 e | C#5 s  E4 s  D5 s  E4 s  E5 e  D5 s  C#5 s  C#5 e  B4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "org",
    "pae": "8''E/{C6'BA}4''E4.'A8B/6{''C'E''D'E}8{''E6DC}8{C'B}-''E/",
    "notes": "| E5 e | C#5 e  B4 s  A4 s  E5 q  A4 q.  B4 e | C#5 s  E4 s  D5 s  E4 s  E5 e  D5 s  C#5 s  C#5 e  B4 e  rest e  E5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "''8D/q8C{'8B6AG}''4D'4.G8A/{6BD''C'D}{''8D6C'B}{8BA}-",
    "notes": "| D5 e | C5 e(g)  B4 e  A4 s  G4 s  D5 q  G4 q.  A4 e | B4 s  D4 s  C5 s  D4 s  D5 e  C5 s  B4 s  B4 e  A4 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "ob",
    "pae": "8''C/q8'B{A6GF}{8''CF}q8F4.E8C/D4E{6FD}8C",
    "notes": "| C5 e | Bb4 e(g)  A4 e  G4 s  F4 s  C5 e  F5 e  F5 e(g)  E5 q.  C5 e | D5 e  E5 q  F5 s  D5 s  C5 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "B",
    "pae": "2.,F4F/FFD8C,,B/4,F-2-/4-FED/C2C4C/C'C,A8GF/",
    "notes": "| F3 h.  F3 q | F3 q  F3 q  D3 q  C3 e  Bb2 e | F3 q  rest q  rest h | rest q  F3 q  E3 q  D3 q | C3 q  C3 h  C3 q | C3 q  C4 q  A3 q  G3 e  F3 e |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   }
  }
 },
 {
  "item": "SPFXK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "pf",
   "pae": "'2B''q8D{C'6B''C}/{8ED}4.D{6C'B}/8{A''AGFED}/qC'2B4A/q8A4GGG/",
   "notes": "| B4 h  D5 e(g)  C5 e  B4 s  C5 s | E5 e  D5 e  D5 q.  C5 s  B4 s | A4 e  A5 e  G5 e  F#5 e  E5 e  D5 e | C5 e(g)  B4 h  A4 q | A4 e(g)  G4 q  G4 q  G4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl1 conc",
    "pae": "{8''G6FbE}{DC'BA}{GAB''C}{DExFG}/{8xFD}6-{GnFG}{bEDC'B}{8A''F}/{D,B}",
    "notes": "| G5 e  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  A4 s  Bb4 s  C5 s  D5 s  Eb5 s  Gb5 s  G5 s | Gb5 e  D5 e  rest s  G5 s  F5 s  G5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 e  F5 e | D5 e  Bb3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "3/4",
    "voice": "cl 1",
    "pae": "8{''EGFEDC}/4'BBB/24BB/B''E/8{EGFEDC}/4'BBB/",
    "notes": "| Eb5 e  G5 e  F5 e  Eb5 e  D5 e  C5 e | Bb4 q  Bb4 q  Bb4 q | Bb4 h  Bb4 q | Bb4 h  Eb5 q | Eb5 e  G5 e  F5 e  Eb5 e  D5 e  C5 e | Bb4 q  Bb4 q  Bb4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "2B8q''D{C6'B''C}/8{ED}4.D6{C'B}/8{A''AGFED}/q4C2'B4A/gAGGG/8{FGAB''xCD}/",
    "notes": "| B4 h  D5 e(g)  C5 e  B4 s  C5 s | E5 e  D5 e  D5 q.  C5 s  B4 s | A4 e  A5 e  G5 e  F#5 e  E5 e  D5 e | C5 q(g)  B4 h  A4 q | A4 e(g)  G4 q  G4 q  G4 q | F#4 e  G4 e  A4 e  B4 e  C#5 e  D5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "''2C{'6BAGF}/''4DCE/FG{8.6AC}/q4C'2B4A/",
    "notes": "| C5 h  Bb4 s  A4 s  G4 s  F4 s | D5 q  C5 q  E5 q | F5 q  G5 q  A5 e.  C5 s | C5 q(g)  Bb4 h  A4 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
