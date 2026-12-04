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
  "item": "KRNKL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "pf",
   "pae": "{''8B6-B}4({6BAGGFE};6){8E6D3-G}6G",
   "notes": "| Bb5 e  rest s  Bb5 s  Bb5 s(6:2)  A5 s(6:2)  G5 s(6:2)  G5 s(6:2)  F5 s(6:2)  Eb5 s(6:2)  Eb5 e  D5 s  rest 32nd  G5 32nd  G5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "S solo",
    "pae": "'6.3GA/8BB6.3''{CD6E}C8C'B''8.E6E/86.3EDC{C'B}AAG''C{C'B}A/3{GF}6E",
    "notes": "| G#4 s.  A4 32nd | B4 e  B4 e  C#5 s.  D#5 32nd  E5 s  C#5 s  C#5 e  B4 e  E5 e.  E5 s | E5 e  D#5 s.  C#5 32nd  C#5 e  B4 s.  A4 32nd  A4 e  G#4 s.  C#5 32nd  C#5 e  B4 s.  A4 32nd | G#4 32nd  F#4 32nd  E4 s |",
    "text": "Sommi dei se giusti siete"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "3{'BAB''B}{'BAB''B}{'BAB''B}{'BAB''B}/6{BBAG}{FEDC}{D'BFD}4,B/",
    "notes": "| Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd | Bb5 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  D5 s  Bb4 s  F4 s  D4 s  Bb3 q |"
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
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "S",
    "pae": "=10/8'A4A({6''C'BA})8''E4E8E/4({6AGFEDC};6)({6FED})",
    "notes": "| rest x10 bars | A4 e  A4 q  C#5 s(3:2)  B4 s(3:2)  A4 s(3:2)  E5 e  E5 q  E5 e | A5 s(6:2)  G#5 s(6:2)  F#5 s(6:2)  E5 s(6:2)  D5 s(6:2)  C#5 s(6:2)  F#5 s(6:2)  E5 s(6:2)  D5 s(6:2) |",
    "text": "Da quel ciglio"
   }
  }
 },
 {
  "item": "FXXGD",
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
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4A/{8.''D6xC}4.D6-E/{8.xC6'nB}4.A6-''D/{8.'B6A}4.B6-''C/{8.'A6''C8.F6E}4F/8-6-D4.'G6F/2F4-",
    "notes": "| A4 q | D5 e.  Db5 s  D5 q.  rest s  E5 s | Db5 e.  B4 s  A4 q.  rest s  D5 s | Bb4 e.  A4 s  Bb4 q.  rest s  C5 s | A4 e.  C5 s  F5 e.  E5 s  F5 q | rest e  rest s  D5 s  G4 q.  F4 s | F4 h  rest q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "V",
    "pae": "4.'G8F{EEFG}/gG{F6EF}2E4-/4.B8A{GGAB}/gB{A6GA}2G4''E/",
    "notes": "| G4 q.  F4 e  Eb4 e  Eb4 e  F4 e  G4 e | G4 e(g)  F4 e  Eb4 s  F4 s  Eb4 h  rest q | Bb4 q.  Ab4 e  G4 e  G4 e  Ab4 e  Bb4 e | Bb4 e(g)  Ab4 e  G4 s  Ab4 s  G4 h  Eb5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "2''A^'A{''3AB8.'''C}/{6''BAGF}{8EFED}/{6CDC'B}4A-/2''A^'A{''3AB8.'''C}/{6''BAGF}4EA^C^'E/''G^'B^E''G^'B^E-/",
    "notes": "| [A5 A4] h  A5 32nd  B5 32nd  C#6 e. | B5 s  A5 s  G#5 s  F#5 s  E5 e  F#5 e  E5 e  D5 e | C#5 s  D5 s  C#5 s  B4 s  A4 q  rest q | [A5 A4] h  A5 32nd  B5 32nd  C#6 e. | B5 s  A5 s  G#5 s  F#5 s  E5 q  [A5 C#5 E4] q | [G#5 B4 E4] q  [G#5 B4 E4] q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "'6A/4.A{8B''CD}/4C^'EB^E8.-6B/4.B^D{8''CDE}/4DC8.-6A/4A^'A!{6''AGFE}!f/",
    "notes": "| A4 s | A4 q.  B4 e  C#5 e  D5 e | [C#5 E4] q  [B4 E4] q  rest e.  B4 s | [B4 D4] q.  C#5 e  D5 e  E5 e | D5 q  C#5 q  rest e.  A5 s | [A5 A4] q  A5 s  G#5 s  F#5 s  E5 s  A5 s  G#5 s  F#5 s  E5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
