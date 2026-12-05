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
  "item": "NFTZH",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "vl",
   "pae": "'8{BB}/{8.B''6D8GD}/'4B-/1-/4-8{BB}",
   "notes": "| B4 e  B4 e | B4 e.  D5 s  G5 e  D5 e | B4 q  rest q | rest w | rest q  B4 e  B4 e |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "xFCGD",
    "time_signature": "3/8",
    "voice": "pf",
    "pae": "8,G/4G8G/4G8G/{8.B6'E8,B}/4G8-/4.B^E//",
    "notes": "| G#3 e | G#3 q  G#3 e | G#3 q  G#3 e | B3 e.  E4 s  B3 e | G#3 q  rest e | [B3 E3] q. |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=37/$bBEA 2'E4F/2G4G/=2/8-{GB''E}{'BG}/4.A",
    "notes": "| rest x37 bars | Eb4 h  F4 q | G4 h  G4 q | rest x2 bars | rest e  G4 e  Bb4 e  Eb5 e  Bb4 e  G4 e | Ab4 q. |",
    "text": "Fracto demum sacramento, ne vacilles sed memento"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "fl 1",
    "pae": "''{8GG}/{8.G6A8BA}/4G8{DD}/{EE}{6EFGE}/4D8{'BB}/{8.B6''D8GD}/4'B6{BGBG}/8{''C'A''DD}/4'B://",
    "notes": "| G5 e  G5 e | G5 e.  A5 s  B5 e  A5 e | G5 q  D5 e  D5 e | E5 e  E5 e  E5 s  F#5 s  G5 s  E5 s | D5 q  B4 e  B4 e | B4 e.  D5 s  G5 e  D5 e | B4 q  B4 s  G4 s  B4 s  G4 s | C5 e  A4 e  D5 e  D5 e | B4 q |"
   },
   "D": {
    "clef": "C-4",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "T",
    "pae": "4-8-,F8.F6F4F/8-A'D,A8.F6F4F/",
    "notes": "| rest q  rest e  F#3 e  F#3 e.  F#3 s  F#3 q | rest e  A3 e  D4 e  A3 e  F#3 e.  F#3 s  F#3 q |",
    "text": "From harmony from heavenly harmony"
   }
  }
 },
 {
  "item": "QVMFQ",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "S",
   "pae": "=3/4''F8FF4F'B/8-''FFF{FbE}4E/8-DDD{DC}C6DbE/8F6GF4bED-",
   "notes": "| rest x3 bars | F5 q  F5 e  F5 e  F5 q  Bb4 q | rest e  F5 e  F5 e  F5 e  F5 e  Eb5 e  Eb5 q | rest e  D5 e  D5 e  D5 e  D5 e  C5 e  C5 e  D5 s  Eb5 s | F5 e  G5 s  F5 s  Eb5 q  D5 q  rest q |",
   "text": "Astri vagante che sempre erranti"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "=1/1''D/2D8D6DD8DD/1E/F/{8.E6D}4C8'BBBB/{8.''C6D}4E8-{6'AxG}{A''C'B''D}/",
    "notes": "| rest | D5 w | D5 h  D5 e  D5 s  D5 s  D5 e  D5 e | E5 w | F#5 w | E5 e.  D5 s  C#5 q  B4 e  B4 e  B4 e  B4 e | C#5 e.  D5 s  E5 q  rest e  A4 s  G#4 s  A4 s  C#5 s  B4 s  D5 s |",
    "text": "Gloria, in excelsis Deo et in terra pax"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "8-/=3/4-8-'D/AAAA/AA-D/AAAA/GGFF/DDDD/4D8-",
    "notes": "| rest e | rest x3 bars | rest q  rest e  D4 e | A4 e  A4 e  A4 e  A4 e | A4 e  A4 e  rest e  D4 e | A4 e  A4 e  A4 e  A4 e | G4 e  G4 e  F#4 e  F#4 e | D4 e  D4 e  D4 e  D4 e | D4 q  rest e |",
    "text": "Kwa schule nina kuenda kusoma"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'E{6FG}{8FEDC}/2C4,nB8-'D/2C,4nB-/",
    "notes": "| Eb4 q.  F4 s  G4 s  F4 e  Eb4 e  D4 e  C4 e | C4 h  B3 q  rest e  D4 e | C4 h  B3 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''{6.A3B}/{8.'''C6C}{8.C6D}{8C''B}-{6.G3A}/{8.B6B}{8.B6'''C}4''A8-",
    "notes": "| A5 s.  Bb5 32nd | C6 e.  C6 s  C6 e.  D6 s  C6 e  Bb5 e  rest e  G5 s.  A5 32nd | Bb5 e.  Bb5 s  Bb5 e.  C6 s  A5 q  rest e |"
   }
  }
 },
 {
  "item": "QBJSB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "12/8",
   "voice": "cemb",
   "pae": "4-8---'A{FED}4A''8D/4.xC4A8D{GAF}4.E/D",
   "notes": "| rest q  rest e  rest e  rest e  A4 e  F4 e  E4 e  D4 e  A4 q  D5 e | Db5 q.  A5 q  D5 e  G5 e  A5 e  F5 e  E5 q. | D5 q. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "12/8",
    "voice": "vl 1 conc",
    "pae": "=1/6-{6''FEFCF}{AFEFCF}{AFEFCF}{AFEFAF}/",
    "notes": "| rest | rest s  F5 s  E5 s  F5 s  C5 s  F5 s  A5 s  F5 s  E5 s  F5 s  C5 s  F5 s  A5 s  F5 s  E5 s  F5 s  C5 s  F5 s  A5 s  F5 s  E5 s  F5 s  A5 s  F5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "12/8",
    "voice": "vl 1",
    "pae": "8''D/{GFG}{GFG}{GFG}{GFG}/{AGA}{AGA}{BAB}4G8D/",
    "notes": "| D5 e | G5 e  F#5 e  G5 e  G5 e  F#5 e  G5 e  G5 e  F#5 e  G5 e  G5 e  F#5 e  G5 e | A5 e  G5 e  A5 e  A5 e  G5 e  A5 e  B5 e  A5 e  B5 e  G5 q  D5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "12/8",
    "voice": "vl 1",
    "pae": "'4-8---A{FED}4A''8D/4.xC4A8D{GAF}4.E/4.D+4D'''8D{C''bBA}4B'''8C/''4.A8--",
    "notes": "| rest q  rest e  rest e  rest e  A4 e  F4 e  E4 e  D4 e  A4 q  D5 e | C#5 q.  A5 q  D5 e  G5 e  A5 e  F5 e  E5 q. | D5 q.~  D5 q  D6 e  C6 e  A#5 e  A5 e  A#5 q  C6 e | A5 q.  rest e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "12/8",
    "voice": "keyb",
    "pae": "8''D/4G8G{GAB}4A8A{ABA}/{GAB}{ABG}4.xF8-3{DnExF}/",
    "notes": "| D5 e | G5 q  G5 e  G5 e  A5 e  Bb5 e  A5 q  A5 e  A5 e  Bb5 e  A5 e | G5 e  A5 e  Bb5 e  A5 e  Bb5 e  G5 e  Gb5 q.  rest e  D5 32nd  E5 32nd  Gb5 32nd |"
   }
  }
 },
 {
  "item": "JXHTJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "4-{''8CC}{'BG''DD}/4ED{8C'6BA}{8BG}/",
   "notes": "| rest q  C5 e  C5 e  B4 e  G4 e  D5 e  D5 e | E5 q  D5 q  C5 e  B4 s  A4 s  B4 e  G4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4C^'F''C^'F''8C^'F6-{''DC'BAG}/i/!{F3AB''6C'A}!f!{G3B''C6D'B}!f/{F3AB''6C'A}",
    "notes": "| [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "8'A/{8.''E6F}{8EDCE}-'A/{6GBA''C}{'B''DCE}8qE{DC}-'A/",
    "notes": "| A4 e | E5 e.  F#5 s  E5 e  D5 e  C#5 e  E5 e  rest e  A4 e | G#4 s  B4 s  A4 s  C#5 s  B4 s  D5 s  C#5 s  E5 s  E5 e(g)  D5 e  C#5 e  rest e  A4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl princ 1",
    "pae": "2.''Cq8E{8D6C'B}/8A-G-A-B-/2.''Cq8E{8D6C'B}/8A-G-F-4-/",
    "notes": "| C5 h.  E5 e(g)  D5 e  C5 s  Bb4 s | A4 e  rest e  G4 e  rest e  A4 e  rest e  Bb4 e  rest e | C5 h.  E5 e(g)  D5 e  C5 s  Bb4 s | A4 e  rest e  G4 e  rest e  F4 e  rest e  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4-8{''CC}{'BG''DD}/4ED{8C'6BA}{8BG}/{AB''CE}4.D8D4/C",
    "notes": "| rest q  C5 e  C5 e  B4 e  G4 e  D5 e  D5 e | E5 q  D5 q  C5 e  B4 s  A4 s  B4 e  G4 e | A4 e  B4 e  C5 e  E5 e  D5 q.  D5 e | C5 q |"
   }
  }
 },
 {
  "item": "GWGMB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "'{8B''CDG}/{FG}4A/{8B6AG}{FEDxC}/{8DDD}-://:8{'''C''B}4A/8{BA}4G/{8EEFF}4/G-://",
   "notes": "| B4 e  C5 e  D5 e  G5 e | F#5 e  G5 e  A5 q | B5 e  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s | D5 e  D5 e  D5 e  rest e | C6 e  B5 e  A5 q | B5 e  A5 e  G5 q | E5 e  E5 e  F#5 e  F#5 e | G5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "V",
    "pae": "/=1/4-{8FG}4A''D/2C4-{8DE}/4F{8ED}{C'B}{AxG}/2A",
    "notes": "| rest | rest | rest q  F#4 e  G4 e  A4 q  D5 q | C#5 h  rest q  D5 e  E5 e | F#5 q  E5 e  D5 e  C#5 e  B4 e  A4 e  G#4 e | A4 h |",
    "text": "O schönes Land"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "6''G/4.G3-{GFE4}D8{C6'BA}/{8BG}{''8.G6G}{8G6AB}4xF/",
    "notes": "| G5 s | G5 q.  rest 32nd  G5 32nd  F5 32nd  Eb5 32nd  D5 q  C5 e  Bb4 s  A4 s | Bb4 e  G4 e  G5 e.  G5 s  G5 e  A5 s  Bb5 s  Gb5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'E{6FG}{8FEDC}/2C4,nB8-'D/2C,4nB-/",
    "notes": "| Eb4 q.  F4 s  G4 s  F4 e  Eb4 e  D4 e  C4 e | C4 h  B3 q  rest e  D4 e | C4 h  B3 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "2''FtCt/(6{'AB''C})4C8F{6(EFG)8G}6{CEGB}/(6{AGF})4F8F{6(EFG)8G}6{CEGB}/",
    "notes": "| F5 h  C5 h | A4 s(3:2)  Bb4 s(3:2)  C5 s(3:2)  C5 q  F5 e  E5 s(3:2)  F5 s(3:2)  G5 s(3:2)  G5 e  C5 s  E5 s  G5 s  Bb5 s | A5 s(3:2)  G5 s(3:2)  F5 s(3:2)  F5 q  F5 e  E5 s(3:2)  F5 s(3:2)  G5 s(3:2)  G5 e  C5 s  E5 s  G5 s  Bb5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
