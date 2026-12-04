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
  "item": "JXHTJ",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "b",
   "pae": "6,,F/4F2,F/4F2E/F4E/4.D{8D8.G6F}/",
   "notes": "| F2 s | F2 q  F3 h | F3 q  E3 h | F3 h  E3 q | D3 q.  D3 e  G3 e.  F3 s |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "bc",
    "pae": "1,,GG/2,G4GxF/GC2D/",
    "notes": "| G2 w  G2 w | G3 h  G3 q  F#3 q | G3 q  C3 q  D3 h |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "bc",
    "pae": "2.,,B/B/,B/2B4A/B2A/4G2xF/",
    "notes": "| Bb2 h. | Bb2 h. | Bb3 h. | Bb3 h  A3 q | Bb3 q  A3 h | G3 q  Gb3 h |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "org",
    "pae": "1,,B/2B,B/BA/BA/G4E",
    "notes": "| Bb2 w | Bb2 h  Bb3 h | Bb3 h  A3 h | Bb3 h  A3 h | G3 h  Eb3 q |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "b",
    "pae": ",,6F/4F,2F+/4F2E/F4E/4.D{8D8.G6F}/{8.E6C},4F,,F/",
    "notes": "| F2 s | F2 q  F3 h~ | F3 q  E3 h | F3 h  E3 q | D3 q.  D3 e  G3 e.  F3 s | E3 e.  C3 s  F3 q  F2 q |"
   }
  }
 },
 {
  "item": "BSPNL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "",
   "pae": "4''F8{G6FE}/4F-/'A8{B6AG}/{8A''C}",
   "notes": "| F5 q  G5 e  F5 s  E5 s | F5 q  rest q | A4 q  Bb4 e  A4 s  G4 s | A4 e  C5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "S",
    "pae": "4-/=17/2-4-''D/2D{6GAGF}{8.G'6B}/''gC{8'BA}2A4B/''2C{6CDEC}{FEDC}/gD{8C'B}4B-/",
    "notes": "| rest q | rest x17 bars | rest h  rest q  D5 q | D5 h  G5 s  A5 s  G5 s  F#5 s  G5 e.  B4 s | C5 e(g)  B4 e  A4 e  A4 h  B4 q | C5 h  C5 s  D5 s  E5 s  C5 s  F#5 s  E5 s  D5 s  C5 s | D5 e(g)  C5 e  B4 e  B4 q  rest q |",
    "text": "Esurientes implevit bonis"
   },
   "B": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vlc",
    "pae": "8-,G'4C8-C{D6C,B}/'4C8-,E{FEDG}/4C8-",
    "notes": "| rest e  G3 e  C4 q  rest e  C4 e  D4 e  C4 s  B3 s | C4 q  rest e  E3 e  F3 e  E3 e  D3 e  G3 e | C3 q  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "ob",
    "pae": "4''F8{G6FE}/4F-/",
    "notes": "| F5 q  G5 e  F5 s  E5 s | F5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/4",
    "voice": "vl 1",
    "pae": "4'CEG''C8-C{D6C'B}/4''C8-C{D6C'B}4''C8-'E{F6ED}/4E8-C{D6C,B}4'C8-{GAF}/",
    "notes": "| C4 q  E4 q  G4 q  C5 q  rest e  C5 e  D5 e  C5 s  B4 s | C5 q  rest e  C5 e  D5 e  C5 s  B4 s  C5 q  rest e  E4 e  F4 e  E4 s  D4 s | E4 q  rest e  C4 e  D4 e  C4 s  B3 s  C4 q  rest e  G4 e  A4 e  F4 e |"
   }
  }
 },
 {
  "item": "PXKXS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "vl",
   "pae": "4''FE/FC/D{8C'B}/{AB}4''C/C'B/",
   "notes": "| F5 q  E5 q | F5 q  C5 q | D5 q  C5 e  Bb4 e | A4 e  Bb4 e  C5 q | C5 q  Bb4 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "T",
    "pae": "=5/4-8-'6FE8F6CD8.C6,B/{6AB}'8C-2-/=/",
    "notes": "| rest x5 bars | rest q  rest e  F4 s  E4 s  F4 e  C4 s  D4 s  C4 e.  Bb3 s | A3 s  Bb3 s  C4 e  rest e  rest h | rest |",
    "text": "Chi piacere altrui desia già desia esser amato"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "''FE/FC/D{8C'B}/{AB}''4C+/C'B+/{8.B''6C'8.A6B}/4.G8F/2F/",
    "notes": "| F5 q  E5 q | F5 q  C5 q | D5 q  C5 e  Bb4 e | A4 e  Bb4 e  C5 q~ | C5 q  Bb4 q~ | Bb4 e.  C5 s  A4 e.  Bb4 s | G4 q.  F4 e | F4 h |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org",
    "pae": "''C'B''C'G/A{8GF}2(E)/",
    "notes": "| C5 q  B4 q  C5 q  G4 q | A4 q  G4 e  F4 e  E4 h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "treble 1",
    "pae": "{8.6''BA}4BF/24GF/{8.6ED}4EF/",
    "notes": "| Bb5 e.  A5 s  Bb5 q  F5 q | G5 h  F5 q | Eb5 e.  D5 s  Eb5 q  F5 q |"
   }
  }
 },
 {
  "item": "WRHMZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/4",
   "voice": "fl 1",
   "pae": "{8''D6C'B}{8AGFE}/D4FA{6B''C}/",
   "notes": "| D5 e  C#5 s  B4 s  A4 e  G4 e  F#4 e  E4 e | D4 e  F#4 q  A4 q  B4 s  C#5 s |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "bc",
    "pae": "{8,D'6DC}{8D,AFA}{,D'6DC}{8D,AFA}/{,D'6DC}{8,BAGF}{ED}4A,,A/,D",
    "notes": "| D3 e  D4 s  C#4 s  D4 e  A3 e  F#3 e  A3 e  D3 e  D4 s  C#4 s  D4 e  A3 e  F#3 e  A3 e | D3 e  D4 s  C#4 s  B3 e  A3 e  G3 e  F#3 e  E3 e  D3 e  A3 q  A2 q | D3 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "keyb",
    "pae": "'8A''4CE{6FG}/{8A6GF}{8ED}{C'B}/A''4CE{6FG}/",
    "notes": "| A4 e  C#5 q  E5 q  F#5 s  G#5 s | A5 e  G#5 s  F#5 s  E5 e  D5 e  C#5 e  B4 e | A4 e  C#5 q  E5 q  F#5 s  G#5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "{6''FGFE}/{8DFDB}4F/{8FBF'''D}4''B/{6AB'''C''B}{AGFE}{DC'BA}/",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 e  F5 e  D5 e  Bb5 e  F5 q | F5 e  Bb5 e  F5 e  D6 e  Bb5 q | A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "'4F+8{F6GA}{B''CDE}/4F{8F6GA}{B'''CDE}/{FEDC}{''BAGF}{EFGF}/",
    "notes": "| F4 q~  F4 e  G4 s  A4 s  Bb4 s  C5 s  D5 s  E5 s | F5 q  F5 e  G5 s  A5 s  Bb5 s  C6 s  D6 s  E6 s | F6 s  E6 s  D6 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  E5 s  F5 s  G5 s  F5 s |"
   }
  }
 },
 {
  "item": "NDNPJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "",
   "pae": "''2EqE4DgCD/4CgG8FE4E",
   "notes": "| E5 h  E5 h(g)  D5 q  C5 e(g)  D5 q | C5 q  G5 e(g)  F5 e  E5 e  E5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "2''A^'A{''3AB8.'''C}/{6''BAGF}{8EFED}/{6CDC'B}4A-/2''A^'A{''3AB8.'''C}/{6''BAGF}4EA^C^'E/''G^'B^E''G^'B^E-/",
    "notes": "| [A5 A4] h  A5 32nd  B5 32nd  C#6 e. | B5 s  A5 s  G#5 s  F#5 s  E5 e  F#5 e  E5 e  D5 e | C#5 s  D5 s  C#5 s  B4 s  A4 q  rest q | [A5 A4] h  A5 32nd  B5 32nd  C#6 e. | B5 s  A5 s  G#5 s  F#5 s  E5 q  [A5 C#5 E4] q | [G#5 B4 E4] q  [G#5 B4 E4] q  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "'6A/4.A{8B''CD}/4C^'EB^E8.-6B/4.B^D{8''CDE}/4DC8.-6A/4A^'A!{6''AGFE}!f/",
    "notes": "| A4 s | A4 q.  B4 e  C#5 e  D5 e | [C#5 E4] q  [B4 E4] q  rest e.  B4 s | [B4 D4] q.  C#5 e  D5 e  E5 e | D5 q  C#5 q  rest e.  A5 s | [A5 A4] q  A5 s  G#5 s  F#5 s  E5 s  A5 s  G#5 s  F#5 s  E5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4A/{8.''D6xC}4.D6-E/{8.xC6'nB}4.A6-''D/{8.'B6A}4.B6-''C/{8.'A6''C8.F6E}4F/8-6-D4.'G6F/2F4-",
    "notes": "| A4 q | D5 e.  Db5 s  D5 q.  rest s  E5 s | Db5 e.  B4 s  A4 q.  rest s  D5 s | Bb4 e.  A4 s  Bb4 q.  rest s  C5 s | A4 e.  C5 s  F5 e.  E5 s  F5 q | rest e  rest s  D5 s  G4 q.  F4 s | F4 h  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "V",
    "pae": "4.'G8F{EEFG}/gG{F6EF}2E4-/4.B8A{GGAB}/gB{A6GA}2G4''E/",
    "notes": "| G4 q.  F4 e  Eb4 e  Eb4 e  F4 e  G4 e | G4 e(g)  F4 e  Eb4 s  F4 s  Eb4 h  rest q | Bb4 q.  Ab4 e  G4 e  G4 e  Ab4 e  Bb4 e | Bb4 e(g)  Ab4 e  G4 s  Ab4 s  G4 h  Eb5 q |"
   }
  }
 }
]
```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
