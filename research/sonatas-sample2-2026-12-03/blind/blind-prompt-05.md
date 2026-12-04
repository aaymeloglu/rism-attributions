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

## Your batch file (batch_05.json)

```json
[
 {
  "item": "LTRKW",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "b",
   "pae": "8,{BAB'CD,B}/{'ECDCD,B}/{'C,BAGAF}/",
   "notes": "| Bb3 e  A3 e  Bb3 e  C4 e  D4 e  Bb3 e | Eb4 e  C4 e  D4 e  C4 e  D4 e  Bb3 e | C4 e  Bb3 e  A3 e  G3 e  A3 e  F3 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4-8{'AB''C'A}/{B''D'B''CD'B}/4''C2A+/4A2G/4AEF/",
    "notes": "| rest q  A4 e  B4 e  C#5 e  A4 e | B4 e  D5 e  B4 e  C#5 e  D5 e  B4 e | C#5 q  A5 h~ | A5 q  G#5 h | A5 q  E5 q  F#5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "{6''DGFE}{8D'BAG}/{6FGAB}''4.C'8B/{A''6ED}{DCC'B}{BABG}/",
    "notes": "| D5 s  G5 s  F#5 s  E5 s  D5 e  B4 e  A4 e  G4 e | F#4 s  G4 s  A4 s  B4 s  C5 q.  B4 e | A4 e  E5 s  D5 s  D5 s  C5 s  C5 s  B4 s  B4 s  A4 s  B4 s  G4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "6{,BABA}{B'CD,B}{'CDEC}/{xCDED}{DEFE}{EDnC,B}/",
    "notes": "| Bb3 s  A3 s  Bb3 s  A3 s  Bb3 s  C4 s  D4 s  Bb3 s  C4 s  D4 s  Eb4 s  C4 s | Db4 s  D4 s  Eb4 s  D4 s  D4 s  Eb4 s  F4 s  Eb4 s  Eb4 s  D4 s  C4 s  Bb3 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "qq''6CDr4E{8DC'BA}/''4F^'A^D{''8EDC'B}/{''6GtFGA}{8BGED}/{CD}2E/4.F^'A",
    "notes": "| C#5 s(g)  D5 s(g)  E5 q  D5 e  C#5 e  B4 e  A4 e | [F#5 A4 D4] q  E5 e  D5 e  C#5 e  B4 e | G#5 s  F#5 s  G#5 s  A5 s  B5 e  G#5 e  E5 e  D5 e | C#5 e  D5 e  E5 h | [F#5 A4] q. |"
   }
  }
 },
 {
  "item": "RRWQN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl",
   "pae": "D-{''8D'A''C'A/{''8.D6'A}{6B''CDE}{8FGEF}/6-{DCD}{EDCD}4DC/",
   "notes": "| D4 q  rest q  D5 e  A4 e  C#5 e  A4 e | D5 e.  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 e  G5 e  E5 e  F#5 e | rest s  D5 s  C#5 s  D5 s  E5 s  D5 s  C#5 s  D5 s  D5 q  C#5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{8'Bq6''D6.C3'B}{8AB}/{''CD}{6C'BAG}/",
    "notes": "| B4 e  D5 s(g)  C5 s.  B4 32nd  A4 e  B4 e | C5 e  D5 e  C5 s  B4 s  A4 s  G4 s |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "''{8DDDD}{6D'AB''C}{DEFG}/{FDDD}{D'AB''C}{DEFG}",
    "notes": "| D5 e  D5 e  D5 e  D5 e  D5 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s | F#5 s  D5 s  D5 s  D5 s  D5 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'E,B'CD}{EFGA}{BAGF}{GFED}/{E,B'CD}{EFGA}{BAGF}{GFED}/",
    "notes": "| Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s | Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "6.3''{EE}/8.6{EC}6{FEDC}/8.6{C'A}6{''DC'BA}/''8qqCr848'BAG/",
    "notes": "| E5 s.  E5 32nd | E5 e.  C#5 s  F#5 s  E5 s  D5 s  C#5 s | C#5 e.  A4 s  D5 s  C#5 s  B4 s  A4 s | C#5 e(g)  B4 e  A4 q  G#4 e |"
   }
  }
 },
 {
  "item": "DZLSW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "6-'A/4A{6A''E}gD{6C'3BA}{3''F'A8D6A}{FA}{A3GF}/",
   "notes": "| rest s  A4 s | A4 q  A4 s  E5 s  D5 e(g)  C#5 s  B4 32nd  A4 32nd  F#5 32nd  A4 32nd  D4 e  A4 s  F#4 s  A4 s  A4 s  G#4 32nd  F#4 32nd |"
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
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6-'A/4A+{6A''E}gD{C'3BA}{''F'A8D6A}{''FA}qqGABr{A3GF}/({E'AE}){,8A'6E}",
    "notes": "| rest s  A4 s | A4 q~  A4 s  E5 s  D5 e(g)  C#5 s  B4 32nd  A4 32nd  F#5 32nd  A4 32nd  D4 e  A4 s  F#5 s  A5 s  G#5 s(g)  A5 s(g)  B5 s(g)  A5 s  G#5 32nd  F#5 32nd | E5 32nd(3:2)  A4 32nd(3:2)  E4 32nd(3:2)  A3 e  E4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "pf",
    "pae": "4.'B8''C{D'BAB}/{8.''F6D8C'B}{BAGF}/{GBA''C}{'B''DCE}/{8.E6D8C'B}{BAGF}",
    "notes": "| Bb4 q.  C5 e  D5 e  Bb4 e  A4 e  Bb4 e | F5 e.  D5 s  C5 e  Bb4 e  Bb4 e  A4 e  G4 e  F4 e | G4 e  Bb4 e  A4 e  C5 e  Bb4 e  D5 e  C5 e  Eb5 e | Eb5 e.  D5 s  C5 e  Bb4 e  Bb4 e  A4 e  G4 e  F4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "V",
    "pae": "8-''E6{GF}{ED}/{C'B}{AG}8.A6B8Gq8F8E8G6FE/4B",
    "notes": "| rest e  E5 e  G5 s  F#5 s  E5 s  D5 s | C5 s  B4 s  A4 s  G4 s  A4 e.  B4 s  G4 e  F#4 e(g)  E4 e  G4 e  F#4 s  E4 s | B4 q |",
    "text": "Amour dans ce séjour aimable"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
