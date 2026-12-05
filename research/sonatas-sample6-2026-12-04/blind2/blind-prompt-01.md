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
  "item": "MGGMV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "2''D4'DD/EFG8FE/2''D4'FF/",
   "notes": "| D5 h  D4 q  D4 q | E4 q  F#4 q  G4 q  F#4 e  E4 e | D5 h  F#4 q  F#4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "3-{'AB''C}/6.3{DDCC}{'BBAA}{BBAA}{GGFF}/{GGFF}{EEDD}{8A,A}4-/",
    "notes": "| rest 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 s.  D5 32nd  C#5 s.  C#5 32nd  B4 s.  B4 32nd  A4 s.  A4 32nd  B4 s.  B4 32nd  A4 s.  A4 32nd  G4 s.  G4 32nd  F#4 s.  F#4 32nd | G4 s.  G4 32nd  F#4 s.  F#4 32nd  E4 s.  E4 32nd  D4 s.  D4 32nd  A4 e  A3 e  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org (clav)",
    "pae": "''C-8-{CDE}/4F-8-{FED}/4C-8-{EFG}/4A-8-{AGF}/4E-2-/",
    "notes": "| C5 q  rest q  rest e  C5 e  D5 e  E5 e | F5 q  rest q  rest e  F5 e  E5 e  D5 e | C5 q  rest q  rest e  E5 e  F5 e  G5 e | A5 q  rest q  rest e  A5 e  G5 e  F5 e | E5 q  rest q  rest h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''{6E'E8E+}4({6EFGAGF};6)/''{6E'G8G+}4({6GAB''C'BA};6)/''{6E'B8B}",
    "notes": "| Eb5 s  Eb4 s  Eb4 e~  Eb4 s(6:2)  F4 s(6:2)  G4 s(6:2)  Ab4 s(6:2)  G4 s(6:2)  F4 s(6:2) | Eb5 s  G4 s  G4 e~  G4 s(6:2)  Ab4 s(6:2)  Bb4 s(6:2)  C5 s(6:2)  Bb4 s(6:2)  Ab4 s(6:2) | Eb5 s  Bb4 s  Bb4 e |"
   },
   "D": {
    "clef": "C-4",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "T solo",
    "pae": "4-8-,A'E,E{E6FG}/{AG8A+}{6A'C,BA}{BA8B+}{6B'DC,B}/",
    "notes": "| rest q  rest e  A3 e  E4 e  E3 e  E3 e  F#3 s  G#3 s | A3 s  G#3 s  A3 e~  A3 s  C#4 s  B3 s  A3 s  B3 s  A3 s  B3 e~  B3 s  D4 s  C#4 s  B3 s |",
    "text": "Alleluia"
   }
  }
 },
 {
  "item": "ZRMFS",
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
    "clef": "C-4",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "T",
    "pae": "4-8-,F8.F6F4F/8-A'D,A8.F6F4F/",
    "notes": "| rest q  rest e  F#3 e  F#3 e.  F#3 s  F#3 q | rest e  A3 e  D4 e  A3 e  F#3 e.  F#3 s  F#3 q |",
    "text": "From harmony from heavenly harmony"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "{8BB}/{8.B''6D8GD}/'4B-/=1/4-{8BB}/{8.B''6D8GD}/'4B",
    "notes": "| B4 e  B4 e | B4 e.  D5 s  G5 e  D5 e | B4 q  rest q | rest | rest q  B4 e  B4 e | B4 e.  D5 s  G5 e  D5 e | B4 q |"
   }
  }
 },
 {
  "item": "NLHNX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "vl",
   "pae": "8''G/qG4.Ft6-{E8.D6C}/q8C4'Bt{8.6GAB''C}/",
   "notes": "| G5 e | G5 e(g)  F#5 q.  rest s  E5 s  D5 e.  C5 s | C5 e(g)  B4 q  G4 e.  A4 s  B4 e.  C5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "2''G4Ft/4E2({8'''C''BAGFE};6)/({8AGF})4ED/",
    "notes": "| G5 h  F5 q | E5 q  C6 e(6:2)  B5 e(6:2)  A5 e(6:2)  G5 e(6:2)  F5 e(6:2)  E5 e(6:2) | A5 e(6:2)  G5 e(6:2)  F5 e(6:2)  E5 q  D5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "{6''FGFE}/{8DFDB}4F/{8FBF'''D}4''B/{6AB'''C''B}{AGFE}{DC'BA}/",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 e  F5 e  D5 e  Bb5 e  F5 q | F5 e  Bb5 e  F5 e  D6 e  Bb5 q | A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "V",
    "pae": "4-8-8,F{'CCCF}/{6.Et3D8C}8-8F{8F6ED}{8C,B}/{BtA}4F+{8F6GA}{8BB}/",
    "notes": "| rest q  rest e  F3 e  C4 e  C4 e  C4 e  F4 e | E4 s.  D4 32nd  C4 e  rest e  F4 e  F4 e  E4 s  D4 s  C4 e  Bb3 e | Bb3 e  A3 e  F3 q~  F3 e  G3 s  A3 s  Bb3 e  Bb3 e |",
    "text": "Di questo cor fedele"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "bc",
    "pae": "{8,D'6DC}{8D,AFA}{,D'6DC}{8D,AFA}/{,D'6DC}{8,BAGF}{ED}4A,,A/,D",
    "notes": "| D3 e  D4 s  C#4 s  D4 e  A3 e  F#3 e  A3 e  D3 e  D4 s  C#4 s  D4 e  A3 e  F#3 e  A3 e | D3 e  D4 s  C#4 s  B3 e  A3 e  G3 e  F#3 e  E3 e  D3 e  A3 q  A2 q | D3 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
