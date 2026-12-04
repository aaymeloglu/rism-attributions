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
  "item": "KJRLW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl/fl/ob",
   "pae": "{8''GA}8-8''G{6''FE8D}8-8''G+/{6''GBAG}4''A+{6''A'''C''BA}4''B",
   "notes": "| G5 e  A5 e  rest e  G5 e  F#5 s  E5 s  D5 e  rest e  G5 e~ | G5 s  B5 s  A5 s  G5 s  A5 q~  A5 s  C6 s  B5 s  A5 s  B5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "A",
    "pae": "=11/'4E8EE4EE/4.B8A2B/4bA8GA4BbA/{8GF}4E-B/",
    "notes": "| rest x11 bars | Eb4 q  Eb4 e  Eb4 e  Eb4 q  Eb4 q | Bb4 q.  A4 e  Bb4 h | Ab4 q  G4 e  Ab4 e  Bb4 q  Ab4 q | G4 e  F4 e  Eb4 q  rest q  Bb4 q |",
    "text": "Nella sventura estrema"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/q6F{8E6DC}qC{'8B6AG}{6.G3A}8A-{''6FA}/{GE}{DF}{EC}{'B''D}q8D4C8-",
    "notes": "| C#5 s.  D5 32nd | F#5 s(g)  E5 e  D5 s  C#5 s  C#5 s(g)  B4 e  A4 s  G#4 s  G#4 s.  A4 32nd  A4 e  rest e  F#5 s  A5 s | G#5 s  E5 s  D5 s  F#5 s  E5 s  C#5 s  B4 s  D5 s  D5 e(g)  C#5 q  rest e |"
   },
   "C": {
    "clef": "C-3",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vla 1",
    "pae": "''{8CD}8-C{'6BtA8G}8-''C+/{6CEDC}4D+{6DFED}4E/",
    "notes": "| C5 e  D5 e  rest e  C5 e  B4 s  A4 s  G4 e  rest e  C5 e~ | C5 s  E5 s  D5 s  C5 s  D5 q~  D5 s  F5 s  E5 s  D5 s  E5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/{8.E6D}q8E{D6C'B}{8A,A}{'6.A3B6''CC}/",
    "notes": "| C#5 s.  D5 32nd | E5 e.  D5 s  E5 e(g)  D5 e  C#5 s  B4 s  A4 e  A3 e  A4 s.  B4 32nd  C#5 s  C#5 s |"
   }
  }
 },
 {
  "item": "WHRCR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "'{6BAB''B}{'BAB''B}'4B4-/'{6BAB''B}{'BAB''B}'4B4-/{6B''B'B''B}{CBCB}{DBDB}{CBCB}/",
   "notes": "| Bb4 s  A4 s  Bb4 s  Bb5 s  Bb4 s  A4 s  Bb4 s  Bb5 s  Bb4 q  rest q | Bb4 s  A4 s  Bb4 s  Bb5 s  Bb4 s  A4 s  Bb4 s  Bb5 s  Bb4 q  rest q | Bb4 s  Bb5 s  Bb4 s  Bb5 s  C5 s  Bb5 s  C5 s  Bb5 s  D5 s  Bb5 s  D5 s  Bb5 s  C5 s  Bb5 s  C5 s  Bb5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "!{3'''D''D'''D''D}!fff8'''D6-''D{8.D6E}/4..F6'F2(F)/",
    "notes": "| D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 32nd  D5 32nd  D6 e  rest s  D5 s  D5 e.  E5 s | F#5 q..  F#4 s  F#4 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8.6''{A'A''A'A}''{A'A''A'A}/8''A6-A{xGAExC}8'A6-A{xGAEC}/8{,ABA'xC}",
    "notes": "| A5 e.  A4 s  A5 e.  A4 s  A5 e.  A4 s  A5 e.  A4 s | A5 e  rest s  A5 s  Ab5 s  A5 s  E5 s  Db5 s  A4 e  rest s  A4 s  Ab4 s  A4 s  E4 s  C4 s | A3 e  Bb3 e  A3 e  Db4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'6{B''B'B''B}'{B''B'B''B}'{B''B'B''B}'{B''B'B''B}/4B-8-{FFF}/{xFG}4G8-{EEE}/{nEF}4F8-",
    "notes": "| Bb4 s  Bb5 s  Bb4 s  Bb5 s  Bb4 s  Bb5 s  Bb4 s  Bb5 s  Bb4 s  Bb5 s  Bb4 s  Bb5 s  Bb4 s  Bb5 s  Bb4 s  Bb5 s | Bb5 q  rest q  rest e  F5 e  F5 e  F5 e | Gb5 e  G5 e  G5 q  rest e  Eb5 e  Eb5 e  Eb5 e | E5 e  F5 e  F5 q  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "3{'BAB''B}{'BAB''B}{'BAB''B}{'BAB''B}/6{BBAG}{FEDC}{D'BFD}4,B/",
    "notes": "| Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd  Bb4 32nd  A4 32nd  Bb4 32nd  Bb5 32nd | Bb5 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  D5 s  Bb4 s  F4 s  D4 s  Bb3 q |"
   }
  }
 },
 {
  "item": "WNBPD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "vl 1",
   "pae": "4''G{8.6DtC}{'BA}/4G{''6BGD'B}{GD,BG}/4'E",
   "notes": "| G5 q  D5 e.  C5 s  B4 e.  A4 s | G4 q  B5 s  G5 s  D5 s  B4 s  G4 s  D4 s  B3 s  G3 s | E4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "24''BG/E{8'(BGE)}4/AFD/4.B{8BGE}/4AFD/24E-/4BBB/B,B-/-'BB/B",
    "notes": "| Bb5 h  G5 q | Eb5 h  Bb4 e(3:2)  G4 e(3:2)  Eb4 e(3:2) | Ab4 q  F4 q  D4 q | Bb4 q.  Bb4 e  G4 e  Eb4 e | Ab4 q  F4 q  D4 q | Eb4 h  rest q | Bb4 q  Bb4 q  Bb4 q | Bb4 q  Bb3 q  rest q | rest q  Bb4 q  Bb4 q | Bb4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4''G{8.D6C}{8.'B6A}/4G{6''BGD'B}{GD,BG}/4'E{6'''C''GEC}{'GEC,G}/4'D",
    "notes": "| G5 q  D5 e.  C5 s  B4 e.  A4 s | G4 q  B5 s  G5 s  D5 s  B4 s  G4 s  D4 s  B3 s  G3 s | E4 q  C6 s  G5 s  E5 s  C5 s  G4 s  E4 s  C4 s  G3 s | D4 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "''2C{'6BAGF}/''4DCE/FG{8.6AC}/q4C'2B4A/",
    "notes": "| C5 h  Bb4 s  A4 s  G4 s  F4 s | D5 q  C5 q  E5 q | F5 q  G5 q  A5 e.  C5 s | C5 q(g)  Bb4 h  A4 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "4-'AB/qq6ABr4''C{8'BAGF}/4''DEF/qq6'ABr4''C{8'BAGF}/4GAB//",
    "notes": "| rest q  A4 q  Bb4 q | A4 s(g)  Bb4 s(g)  C5 q  Bb4 e  A4 e  G4 e  F4 e | D5 q  E5 q  F5 q | A4 s(g)  Bb4 s(g)  C5 q  Bb4 e  A4 e  G4 e  F4 e | G4 q  A4 q  Bb4 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
