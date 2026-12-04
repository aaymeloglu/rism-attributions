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
  "item": "KCXTJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCGD",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": "3{'GAGA}/{8BB}{''ED}/{C'B}",
   "notes": "| G#4 32nd  A4 32nd  G#4 32nd  A4 32nd | B4 e  B4 e  E5 e  D#5 e | C#5 e  B4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "''4E6CDCD8EE/4.A6GF8EE/E'B4B6B''DCE/",
    "notes": "| E5 q  C#5 s  D5 s  C#5 s  D5 s  E5 e  E5 e | A5 q.  G#5 s  F#5 s  E5 e  E5 e | E5 e  B4 e  B4 q  B4 s  D5 s  C#5 s  E5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "V",
    "pae": "4-/=1/2-4-//:8{AB}/''4C'A4.F8F/4G8{AB}4A8-B/4''CCF8ED/2C4-C/",
    "notes": "| rest q | rest | rest h  rest q | A4 e  Bb4 e | C5 q  A4 q  F4 q.  F4 e | G4 q  A4 e  Bb4 e  A4 q  rest e  Bb4 e | C5 q  C5 q  F5 q  E5 e  D5 e | C5 h  rest q  C5 q |",
    "text": "Mein Lieb ist eine rote Ros'"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "3{'GAGA}/8{BB}{''ED}/6qD8{C'B}B6.{F3G}/8{AA}",
    "notes": "| G#4 32nd  A4 32nd  G#4 32nd  A4 32nd | B4 e  B4 e  E5 e  D#5 e | D#5 s(g)  C#5 e  B4 e  B4 e  F#4 s.  G#4 32nd | A4 e  A4 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "V",
    "pae": "=19/4--''C/'F({8FGA})({GAB})/({AB''C})4.C8F/({EDC})G",
    "notes": "| rest x19 bars | rest q  rest q  C5 q | F4 q  F4 e(3:2)  G4 e(3:2)  A4 e(3:2)  G4 e(3:2)  A4 e(3:2)  Bb4 e(3:2) | A4 e(3:2)  Bb4 e(3:2)  C5 e(3:2)  C5 q.  F5 e | E5 e(3:2)  D5 e(3:2)  C5 e(3:2)  G5 e |",
    "text": "Sentir che mi scaccia"
   }
  }
 },
 {
  "item": "JCMNV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "fl",
   "pae": "'6{BABA}{B''CD'B}''{CDEC}/{xCDED}{DEFE}{EDnC'B}/{ABAG}{AB''C'A}{B''CD'B}/''{DC'nB''C}'4A-/",
   "notes": "| Bb4 s  A4 s  Bb4 s  A4 s  Bb4 s  C5 s  D5 s  Bb4 s  C5 s  D5 s  Eb5 s  C5 s | Db5 s  D5 s  Eb5 s  D5 s  D5 s  Eb5 s  F5 s  Eb5 s  Eb5 s  D5 s  C5 s  Bb4 s | A4 s  Bb4 s  A4 s  G4 s  A4 s  Bb4 s  C5 s  A4 s  Bb4 s  C5 s  D5 s  Bb4 s | D5 s  C5 s  B4 s  C5 s  A4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "6{,BABA}{B'CD,B}{'CDEC}/{xCDED}{DEFE}{EDnC,B}/",
    "notes": "| Bb3 s  A3 s  Bb3 s  A3 s  Bb3 s  C4 s  D4 s  Bb3 s  C4 s  D4 s  Eb4 s  C4 s | Db4 s  D4 s  Eb4 s  D4 s  D4 s  Eb4 s  F4 s  Eb4 s  Eb4 s  D4 s  C4 s  Bb3 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "4-'AB/qq6ABr4''C{8'BAGF}/4''DEF/qq6'ABr4''C{8'BAGF}/4GAB//",
    "notes": "| rest q  A4 q  Bb4 q | A4 s(g)  Bb4 s(g)  C5 q  Bb4 e  A4 e  G4 e  F4 e | D5 q  E5 q  F5 q | A4 s(g)  Bb4 s(g)  C5 q  Bb4 e  A4 e  G4 e  F4 e | G4 q  A4 q  Bb4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "''8qD{8.6C'B}2/''C8qD{8.6C'B}2/''C8qD{8.6C'B}8/''{CDEFGA}/8qG4F{8FE}{8.6DxC}2/D8qE{8.6DxC}2/D8qE{8.6DnC}/{8C'B}",
    "notes": "| D5 e(g)  C5 e.  B4 s | C5 h  D5 e(g)  C5 e.  B4 s | C5 h  D5 e(g)  C5 e.  B4 s | C5 e  D5 e  E5 e  F5 e  G5 e  A5 e | G5 e(g)  F5 q  F5 e  E5 e  D5 e.  C#5 s | D5 h  E5 e(g)  D5 e.  C#5 s | D5 h  E5 e(g)  D5 e.  C5 s | C5 e  B4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "gAr2''A8{GF}/{EFC'A}4F/''gE8'''{DC''BG}4E/i/'gA2''A8{GF}/",
    "notes": "| A4 e(g)  A5 h  G5 e  F5 e | E5 e  F5 e  C5 e  A4 e  F4 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | A4 e(g)  A5 h  G5 e  F5 e |"
   }
  }
 },
 {
  "item": "DJQNJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/8",
   "voice": "treble",
   "pae": "{'8B''6ExDEF}/4G8F/{6ExDEGFE}/",
   "notes": "| B4 e  E5 s  D#5 s  E5 s  F#5 s | G5 q  F#5 e | E5 s  D#5 s  E5 s  G5 s  F#5 s  E5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "{8G6''C'nB''CD}/{8ED}-/{FE}-/4Dqq6{EDCD}r{8EC}/{ED}-/",
    "notes": "| G4 e  C5 s  B4 s  C5 s  D5 s | Eb5 e  D5 e  rest e | F5 e  Eb5 e  rest e | D5 q  Eb5 s(g)  D5 s(g)  C5 s(g)  D5 s(g)  Eb5 e  C5 e | Eb5 e  D5 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "'4D{6DCDE}{8DD}/{D,A'DFEG}/4F{6FEFG}{8FF}/{FDFAGB}/",
    "notes": "| D4 q  D4 s  C#4 s  D4 s  E4 s  D4 e  D4 e | D4 e  A3 e  D4 e  F#4 e  E4 e  G4 e | F#4 q  F#4 s  E4 s  F#4 s  G4 s  F#4 e  F#4 e | F#4 e  D4 e  F#4 e  A4 e  G4 e  B4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "'8{G''6C'B''CD}/{8ED}-/{FE}-/4Dqq{3EDCD}r{6EC}/{8ED}6-",
    "notes": "| G4 e  C5 s  B4 s  C5 s  D5 s | E5 e  D5 e  rest e | F5 e  E5 e  rest e | D5 q  E5 32nd(g)  D5 32nd(g)  C5 32nd(g)  D5 32nd(g)  E5 s  C5 s | E5 e  D5 e  rest s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4A/{8.''D6xC}4.D6-E/{8.xC6'nB}4.A6-''D/{8.'B6A}4.B6-''C/{8.'A6''C8.F6E}4F/8-6-D4.'G6F/2F4-",
    "notes": "| A4 q | D5 e.  Db5 s  D5 q.  rest s  E5 s | Db5 e.  B4 s  A4 q.  rest s  D5 s | Bb4 e.  A4 s  Bb4 q.  rest s  C5 s | A4 e.  C5 s  F5 e.  E5 s  F5 q | rest e  rest s  D5 s  G4 q.  F4 s | F4 h  rest q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
