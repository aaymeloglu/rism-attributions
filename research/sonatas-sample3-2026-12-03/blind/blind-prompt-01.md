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
  "item": "QDXCQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c/",
   "voice": "pf",
   "pae": "''1C/'''2C''E/2.G4C/'A''2F'4B/''CE2G/'4A",
   "notes": "| C5 w | C6 h  E5 h | G5 h.  C5 q | A4 q  F5 h  B4 q | C5 q  E5 q  G5 h | A4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "2''C'''C/8''E-G-2C/8'''C-''G-A-E-/",
    "notes": "| C5 h  C6 h | E5 e  rest e  G5 e  rest e  C5 h | C6 e  rest e  G5 e  rest e  A5 e  rest e  E5 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "pf",
    "pae": "1''C/2'''C''E/2.G4C/'A2''F4'B/''CE2G/4'A2''F4'B/",
    "notes": "| C5 w | C6 h  E5 h | G5 h.  C5 q | A4 q  F5 h  B4 q | C5 q  E5 q  G5 h | A4 q  F5 h  B4 q |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "org",
    "pae": "4,,F-2-/8-{,F,,A,C}4,,F-/2-8-{,F,,A,C}/4,,F-",
    "notes": "| F2 q  rest q  rest h | rest e  F3 e  A2 e  C3 e  F2 q  rest q | rest h  rest e  F3 e  A2 e  C3 e | F2 q  rest q |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "xFCG",
    "time_signature": "3/8",
    "voice": "org",
    "pae": "{8,ACE}/4,,A8-/{,ACE}/4,,A8-/i/",
    "notes": "| A3 e  C#3 e  E3 e | A2 q  rest e | A3 e  C#3 e  E3 e | A2 q  rest e | A2 q  rest e |"
   }
  }
 },
 {
  "item": "BMBCQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "''4E{8GB}'''4E6-{'EFG}/{8AgB3AGAB}{6AA}",
   "notes": "| Eb5 q  G5 e  Bb5 e  Eb6 q  rest s  Eb4 s  F4 s  G4 s | Ab4 e  Bb4 e(g)  Ab4 32nd  G4 32nd  Ab4 32nd  Bb4 32nd  Ab4 s  Ab4 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl princ",
    "pae": "4'AB/q8''D4C{8'B''C}/{'A''AxGA}/4.Eq8G8F/{EDC'B}/4A-/",
    "notes": "| A4 q  B4 q | D5 e(g)  C5 q  B4 e  C5 e | A4 e  A5 e  G#5 e  A5 e | E5 q.  G5 e(g)  F5 e | E5 e  D5 e  C5 e  B4 e | A4 q  rest q |"
   },
   "B": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "T solo",
    "pae": "=12/4-,8G{3AB6'C}/{8C6,B}A8G'{3DE6F}/8ED{6GE}{C,bB}/8A'C",
    "notes": "| rest x12 bars | rest q  G3 e  A3 32nd  B3 32nd  C4 s | C4 e  B3 s  A3 s  G3 e  D4 32nd  E4 32nd  F4 s | E4 e  D4 e  G4 s  E4 s  C4 s  A#3 s | A3 e  C4 e |",
    "text": "Ist das Paradies nun offen"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8''C6{('B''CD)}8''C6{('B''CD)}/{8C'C}-''C/{C6'BA}{GFED}/{8EC}-",
    "notes": "| C5 e  B4 s(3:2)  C5 s(3:2)  D5 s(3:2)  C5 e  B4 s(3:2)  C5 s(3:2)  D5 s(3:2) | C5 e  C4 e  rest e  C5 e | C5 e  B4 s  A4 s  G4 s  F4 s  E4 s  D4 s | E4 e  C4 e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "arp",
    "pae": "''4E{8.6GB}/'''4E4-'{6EFG}/{A3BAGA6B}{AA''C'A}/",
    "notes": "| Eb5 q  G5 e.  Bb5 s | Eb6 q  rest q  Eb4 s  F4 s  G4 s | Ab4 s  Bb4 32nd  Ab4 32nd  G4 32nd  Ab4 32nd  Bb4 s  Ab4 s  Ab4 s  C5 s  Ab4 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
