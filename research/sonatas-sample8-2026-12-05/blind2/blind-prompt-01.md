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
  "item": "KFCLN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "6/8",
   "voice": "",
   "pae": "4.A^''C^E'4.A^''D^F/'4.G^B4.A^''C/{8D8C'8B}{''8C'8B8A}/4.A^''C'4.G^B/",
   "notes": "| [A4 C#5 E5] q.  [A4 D5 F#5] q. | [G#4 B4] q.  [A4 C#5] q. | D5 e  C#5 e  B4 e  C#5 e  B4 e  A4 e | [A4 C#5] q.  [G#4 B4] q. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "4.''EF/'B''C/8{DC'B}{''C'BA}/",
    "notes": "| E5 q.  F#5 q. | B4 q.  C#5 q. | D5 e  C#5 e  B4 e  C#5 e  B4 e  A4 e |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "B",
    "pae": "4-8-,4A8G/4F8G4A8B/4.E4A8G/4F8G4A8B/4.E",
    "notes": "| rest q  rest e  A3 q  G#3 e | F#3 q  G#3 e  A3 q  B3 e | E3 q.  A3 q  G#3 e | F#3 q  G#3 e  A3 q  B3 e | E3 q. |",
    "text": "Singt und tanzt in bunten Reihn"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "org",
    "pae": "4.''EF/'B''C/8{DC'B}{''C'BA}/4.''C'B/''EF/'B''C/",
    "notes": "| E5 q.  F#5 q. | B4 q.  C#5 q. | D5 e  C#5 e  B4 e  C#5 e  B4 e  A4 e | C#5 q.  B4 q. | E5 q.  F#5 q. | B4 q.  C#5 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl",
    "pae": "8--''G4F8E/4D'8A''4D8E/4F8E{GFE}/{DCD}4G8F/4E",
    "notes": "| rest e  rest e  G5 e  F#5 q  E5 e | D5 q  A4 e  D5 q  E5 e | F#5 q  E5 e  G5 e  F#5 e  E5 e | D5 e  C#5 e  D5 e  G5 q  F#5 e | E5 q |"
   }
  }
 },
 {
  "item": "BPWVZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "6/8",
   "voice": "S",
   "pae": "'8GAB/''4C8C'BA/4G''8DEF/",
   "notes": "| G4 e  A4 e  B4 e | C5 q  C5 e  B4 e  A4 e | G4 q  D5 e  E5 e  F5 e |",
   "text": "Vous enflammez"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "=9/4-8-'GAB/48''CC'BA/4.G8''DEF/",
    "notes": "| rest x9 bars | rest q  rest e  G4 e  A4 e  B4 e | C5 q  C5 e  B4 q  A4 e | G4 q.  D5 e  E5 e  F5 e |",
    "text": "Vous enflammez et pour longtemps"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "8'GAB/4''C8C4'B8A/4.G8''DEF/{GA}F4E8D/C8-",
    "notes": "| G4 e  A4 e  B4 e | C5 q  C5 e  B4 q  A4 e | G4 q.  D5 e  E5 e  F5 e | G5 e  A5 e  F5 e  E5 q  D5 e | C5 e  rest e |",
    "text": "Vous enflammez et pour jamais tous les cœurs du village"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "=6/4.-8'GAB/4''C8C4'B8A/4.G8''DEF/{GA}F4E8D/4.C",
    "notes": "| rest x6 bars | rest q.  G4 e  A4 e  B4 e | C5 q  C5 e  B4 q  A4 e | G4 q.  D5 e  E5 e  F5 e | G5 e  A5 e  F5 e  E5 q  D5 e | C5 q. |",
    "text": "Vous enflammez et pour longtemps"
   },
   "D": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "T solo",
    "pae": "=12/4-,8G{3AB6'C}/{8C6,B}A8G'{3DE6F}/8ED{6GE}{C,bB}/8A'C",
    "notes": "| rest x12 bars | rest q  G3 e  A3 32nd  B3 32nd  C4 s | C4 e  B3 s  A3 s  G3 e  D4 32nd  E4 32nd  F4 s | E4 e  D4 e  G4 s  E4 s  C4 s  A#3 s | A3 e  C4 e |",
    "text": "Ist das Paradies nun offen"
   }
  }
 },
 {
  "item": "VNWJB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "6/8",
   "voice": "",
   "pae": "4.A^''C^E'4.A^''D^F/'4.G^B4.A^''C/{8D8C'8B}{''8C'8B8A}/4.A^''C'4.G^B/",
   "notes": "| [A4 C#5 E5] q.  [A4 D5 F#5] q. | [G#4 B4] q.  [A4 C#5] q. | D5 e  C#5 e  B4 e  C#5 e  B4 e  A4 e | [A4 C#5] q.  [G#4 B4] q. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "4.''EF/'B''C/8{DC'B}{''C'BA}/",
    "notes": "| E5 q.  F#5 q. | B4 q.  C#5 q. | D5 e  C#5 e  B4 e  C#5 e  B4 e  A4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl",
    "pae": "8--''G4F8E/4D'8A''4D8E/4F8E{GFE}/{DCD}4G8F/4E",
    "notes": "| rest e  rest e  G5 e  F#5 q  E5 e | D5 q  A4 e  D5 q  E5 e | F#5 q  E5 e  G5 e  F#5 e  E5 e | D5 e  C#5 e  D5 e  G5 q  F#5 e | E5 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "org",
    "pae": "4.''EF/'B''C/8{DC'B}{''C'BA}/4.''C'B/''EF/'B''C/",
    "notes": "| E5 q.  F#5 q. | B4 q.  C#5 q. | D5 e  C#5 e  B4 e  C#5 e  B4 e  A4 e | C#5 q.  B4 q. | E5 q.  F#5 q. | B4 q.  C#5 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "''4.DE/'AB/{''8C'BA}{BAG}/4.BA/''DE/'AB/",
    "notes": "| D5 q.  E5 q. | A4 q.  B4 q. | C5 e  B4 e  A4 e  B4 e  A4 e  G4 e | B4 q.  A4 q. | D5 q.  E5 q. | A4 q.  B4 q. |"
   }
  }
 },
 {
  "item": "SLKMQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "'2A/B/''{6xCDEF}{GEDC}/{8D'D}4B/{8A''6AF}{EGxCE}/{8D'D}4B/",
   "notes": "| A4 h | Bb4 h | Db5 s  D5 s  E5 s  F5 s  G5 s  E5 s  D5 s  Db5 s | D5 e  D4 e  Bb4 q | A4 e  A5 s  F5 s  E5 s  G5 s  Db5 s  E5 s | D5 e  D4 e  Bb4 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/2",
    "voice": "S",
    "pae": "2--'A/2.A4B''2xC/2.D4E2F/G2.E4D/2xC'A",
    "notes": "| rest h  rest h  A4 h | A4 h.  Bb4 q  Db5 h | D5 h.  E5 q  F5 h | G5 h  E5 h.  D5 q | Db5 h  A4 h |",
    "text": "Servire a più d'una"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''C'BAB}/{''CCCC}{DEFD}/i/{CCCC}",
    "notes": "| C5 s  Bb4 s  A4 s  Bb4 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "8.688'AB''CC/{'AB}''CC/{8'BAB''C}/'A-4-/",
    "notes": "| A4 e.  Bb4 s  C5 e  C5 e | A4 e.  Bb4 s  C5 e  C5 e | Bb4 e  A4 e  Bb4 e  C5 e | A4 e  rest e  rest q |",
    "text": "Kyrie eleison Christe eleison Kyrie eleison"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''EF}/{GE8C}{6CEFA}/{GE8C}{6CEFA}/{GEGE}{FDFD}/",
    "notes": "| E5 s  F5 s | G5 s  E5 s  C5 e  C5 s  E5 s  F5 s  A5 s | G5 s  E5 s  C5 e  C5 s  E5 s  F5 s  A5 s | G5 s  E5 s  G5 s  E5 s  F5 s  D5 s  F5 s  D5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
