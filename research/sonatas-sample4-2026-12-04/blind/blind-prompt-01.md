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
  "item": "XMLHT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "12/8",
   "voice": "org",
   "pae": "4-8--{''DC}{'BAG}{''GAG}/{xFED}{GFG}{CDbE}",
   "notes": "| rest q  rest e  rest e  D5 e  C5 e  Bb4 e  A4 e  G4 e  G5 e  A5 e  G5 e | Gb5 e  E5 e  D5 e  G5 e  Gb5 e  G5 e  C5 e  D5 e  Eb5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "12/8",
    "voice": "vl 1",
    "pae": "8'G/''C'nB''CC'nB''CC'nB''CC'nB''C/DFbA+AGFEDC--'B/",
    "notes": "| G4 e | C5 e  B4 e  C5 e  C5 e  B4 e  C5 e  C5 e  B4 e  C5 e  C5 e  B4 e  C5 e | D5 e  F5 e  Ab5 e~  Ab5 e  G5 e  F5 e  Eb5 e  D5 e  C5 e  rest e  rest e  Bb4 e |"
   },
   "B": {
    "clef": "g-2",
    "key_signature": "bBEA",
    "time_signature": "12/8",
    "voice": "T",
    "pae": "=8/2.-4-8-4,G8A/{'C, nA'C}4,B8-4-8B{B'G}F/{EDF}4., A4-",
    "notes": "| rest x8 bars | rest h.  rest q  rest e  G3 q  Ab3 e | C4 e  A3 e  C4 e  Bb3 q  rest e  rest q  Bb3 e  Bb3 e  G4 e  F4 e | Eb4 e  D4 e  F4 e  Ab3 q.  rest q |",
    "text": "Geb der Himmel dass nie dein Leben"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "12/8",
    "voice": "cemb",
    "pae": "4-8--{''DC}{'BAG}''{GAG}/{xFnED}{GFG}{CDbE}{DED}/",
    "notes": "| rest q  rest e  rest e  D5 e  C5 e  Bb4 e  A4 e  G4 e  G5 e  A5 e  G5 e | Gb5 e  E5 e  D5 e  G5 e  Gb5 e  G5 e  C5 e  D5 e  Eb5 e  D5 e  Eb5 e  D5 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "12/8",
    "voice": "S solo",
    "pae": "8-/=8/4-8---''C{8.68'AGF}48''DD/DC8--C{8.68FED}48C'B/BA",
    "notes": "| rest e | rest x8 bars | rest q  rest e  rest e  rest e  C5 e  A4 e.  G4 s  F4 e  D5 q  D5 e | D5 q  C5 e  rest e  rest e  C5 e  F5 e.  E5 s  D5 e  C5 q  Bb4 e | Bb4 q  A4 e |",
    "text": "Vaneggia la speme delira l'affetto"
   }
  }
 },
 {
  "item": "KPHVN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "''{6EF}/{GE8C}{6CEFA}/{GE8C}{6CEFA}/{GEGE}",
   "notes": "| E5 s  F5 s | G5 s  E5 s  C5 e  C5 s  E5 s  F5 s  A5 s | G5 s  E5 s  C5 e  C5 s  E5 s  F5 s  A5 s | G5 s  E5 s  G5 s  E5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "g''F{6EDEF}/{8G6FG}{8AA}/{G'''C}{''6GFGA}/{GFGA}{FEFG}/{8EC}",
    "notes": "| F5 e(g)  E5 s  D5 s  E5 s  F5 s | G5 e  F5 s  G5 s  A5 e  A5 e | G5 e  C6 e  G5 s  F5 s  G5 s  A5 s | G5 s  F5 s  G5 s  A5 s  F5 s  E5 s  F5 s  G5 s | E5 e  C5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "4''CC/q6C{8.E6D}8C-/4EE/q6E{8.G6F}8E-/{G3EFEF}{6GE}{C'G}/",
    "notes": "| C5 q  C5 q | C5 s(g)  E5 e.  D5 s  C5 e  rest e | E5 q  E5 q | E5 s(g)  G5 e.  F5 s  E5 e  rest e | G5 e  E5 32nd  F5 32nd  E5 32nd  F5 32nd  G5 s  E5 s  C5 s  G4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''EF}/{GE8C}{6CEFA}/{GE8C}{6CEFA}/{GEGE}{FDFD}/",
    "notes": "| E5 s  F5 s | G5 s  E5 s  C5 e  C5 s  E5 s  F5 s  A5 s | G5 s  E5 s  C5 e  C5 s  E5 s  F5 s  A5 s | G5 s  E5 s  G5 s  E5 s  F5 s  D5 s  F5 s  D5 s |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "8.688'AB''CC/{'AB}''CC/{8'BAB''C}/'A-4-/",
    "notes": "| A4 e.  Bb4 s  C5 e  C5 e | A4 e.  Bb4 s  C5 e  C5 e | Bb4 e  A4 e  Bb4 e  C5 e | A4 e  rest e  rest q |",
    "text": "Kyrie eleison Christe eleison Kyrie eleison"
   }
  }
 },
 {
  "item": "KHHCR",
  "anonymous": {
   "clef": "C-4",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vlc",
   "pae": "'4.E8E{C,A'FF}/{FtE}(-E{A)(DDD})/{DC}(-C{F)(,BBB})/{BA}",
   "notes": "| E4 q.  E4 e  C#4 e  A3 e  F#4 e  F#4 e | F#4 e  E4 e  rest e  E4 e  A4 e  D4 e(3:2)  D4 e(3:2)  D4 e(3:2) | D4 e  C#4 e  rest e  C#4 e  F#4 e  B3 e(3:2)  B3 e(3:2)  B3 e(3:2) | B3 e  A3 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "vl",
    "pae": "4.''F8FD'B''GG/GtF-FBEEE/ED-DGCCC/C'B-",
    "notes": "| F#5 q.  F#5 e  D#5 e  B4 e  G#5 e  G#5 e | G#5 e  F#5 e  rest e  F#5 e  B5 e  E5 e  E5 e  E5 e | E5 e  D#5 e  rest e  D#5 e  G#5 e  C#5 e  C#5 e  C#5 e | C#5 e  B4 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4B{8BB}{BFD'B}/{''FD'BF}{''D'B}{FD}/{BFD,B}{6'GFED}{EFGA}/{8B,B}-'F4G''E/'A''F'B''G/CA{6BAGF}{8ED}/{DC}6-",
    "notes": "| Bb5 q  Bb5 e  Bb5 e  Bb5 e  F5 e  D5 e  Bb4 e | F5 e  D5 e  Bb4 e  F4 e  D5 e  Bb4 e  F4 e  D4 e | Bb4 e  F4 e  D4 e  Bb3 e  G4 s  F4 s  Eb4 s  D4 s  Eb4 s  F4 s  G4 s  A4 s | Bb4 e  Bb3 e  rest e  F4 e  G4 q  Eb5 q | A4 q  F5 q  Bb4 q  G5 q | C5 q  A5 q  Bb5 s  A5 s  G5 s  F5 s  Eb5 e  D5 e | D5 e  C5 e  rest s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''C/2E4CE/2G4E'''C/''AFDG/E--{6FEDC}/",
    "notes": "| C5 q | E5 h  C5 q  E5 q | G5 h  E5 q  C6 q | A5 q  F5 q  D5 q  G5 q | E5 q  rest q  rest q  F5 s  E5 s  D5 s  C5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "V",
    "pae": "4'C/4.8AA4FG/AB''C'F/2''D(4C'AF)/2''D(4C'AF)/4.8FG2A/2G4-",
    "notes": "| C4 q | A4 q.  A4 e  F4 q  G4 q | A4 q  Bb4 q  C5 q  F4 q | D5 h  C5 q(3:2)  A4 q(3:2)  F4 q(3:2) | D5 h  C5 q(3:2)  A4 q(3:2)  F4 q(3:2) | F4 q.  G4 e  A4 h | G4 h  rest q |",
    "text": "Ich steh an deiner Krippen hier o Jesulein mein Leben"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
