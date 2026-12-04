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

## Your batch file (batch_04.json)

```json
[
 {
  "item": "MHHJV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "{''6CgDC'3B''C}/4F6-CgD{C'3B''C}/4G6-CgD{C'3B''C}/",
   "notes": "| C5 s  D5 e(g)  C5 s  Bb4 32nd  C5 32nd | F5 q  rest s  C5 s  D5 e(g)  C5 s  Bb4 32nd  C5 32nd | G5 q  rest s  C5 s  D5 e(g)  C5 s  Bb4 32nd  C5 32nd |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8''C6{('B''CD)}8''C6{('B''CD)}/{8C'C}-''C/{C6'BA}{GFED}/{8EC}-",
    "notes": "| C5 e  B4 s(3:2)  C5 s(3:2)  D5 s(3:2)  C5 e  B4 s(3:2)  C5 s(3:2)  D5 s(3:2) | C5 e  C4 e  rest e  C5 e | C5 e  B4 s  A4 s  G4 s  F4 s  E4 s  D4 s | E4 e  C4 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "6-{''Fq8G6F3EF}8B-/6-{Fq8G6F3EF}'''8C-/-{''CDE}/{8F+3FnEFG}4F/",
    "notes": "| rest s  F5 s  G5 e(g)  F5 s  Eb5 32nd  F5 32nd  Bb5 e  rest e | rest s  F5 s  G5 e(g)  F5 s  Eb5 32nd  F5 32nd  C6 e  rest e | rest e  C5 e  D5 e  Eb5 e | F5 e~  F5 32nd  E5 32nd  F5 32nd  G5 32nd  F5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "=16/''4C8CC/{FC}4C+/8C'BAG/{FC}4C/",
    "notes": "| rest x16 bars | C5 q  C5 e  C5 e | F5 e  C5 e  C5 q~ | C5 e  Bb4 e  A4 e  G4 e | F4 e  C4 e  C4 q |",
    "text": "Dieux! quel martire"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''C'BAB}/{''CCCC}{DEFD}/i/{CCCC}",
    "notes": "| C5 s  Bb4 s  A4 s  Bb4 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s |"
   }
  }
 },
 {
  "item": "ZXDJJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "fl",
   "pae": "2-/=7/2-4-''C/8F-4FgAG{8.G6E}/4.F8A'''C-{8.C''6A}/8F-",
   "notes": "| rest h | rest x7 bars | rest h  rest q  C5 q | F5 e  rest e  F5 q  A5 e(g)  G5 q  G5 e.  E5 s | F5 q.  A5 e  C6 e  rest e  C6 e.  A5 s | F5 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "fl",
    "pae": "'''4.C''8B/{AAGtF}/4GC4.F8F/4.8B'''C''AtB/2Gt+{8GEAE}/",
    "notes": "| C6 q.  Bb5 e | A5 e  A5 e  G5 e  F5 e | G5 q  C5 q  F5 q.  F5 e | Bb5 q.  C6 e  A5 q.  Bb5 e | G5 h~  G5 e  E5 e  A5 e  E5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8.6''DF}4A8-6-{F8.6DC}/{'B''D}4F8-6-{D8.6'BA}/{GG}{8.Ft3EF}8E",
    "notes": "| D5 e.  F#5 s  A5 q  rest e  rest s  F#5 s  D5 e.  C#5 s | B4 e.  D5 s  F#5 q  rest e  rest s  D5 s  B4 e.  A4 s | G4 e.  G4 s  F#4 e.  E4 32nd  F#4 32nd  E4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "4''C/8F8-4FgA4G{8.G6E}/4.F8A'''C8-{8.C6''A}/8F8-8.{'''C6''A}8F8-{8.'''C6''A}/",
    "notes": "| C5 q | F5 e  rest e  F5 q  A5 e(g)  G5 q  G5 e.  E5 s | F5 q.  A5 e  C6 e  rest e  C6 e.  A5 s | F5 e  rest e  C6 e.  A5 s  F5 e  rest e  C6 e.  A5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8-'{6.3BB}{8''E6GG}{8F'6FF}{6E''E8E}/{8xD6B'''C}4D+{8D6C''B}{'''8C''B}/8{A'6AB}4''C'{8B''6EF}{8.6xDE}/4E",
    "notes": "| rest e  B4 s.  B4 32nd  E5 e  G5 s  G5 s  F#5 e  F#4 s  F#4 s  E4 s  E5 s  E5 e | D#5 e  B5 s  C6 s  D6 q~  D6 e  C6 s  B5 s  C6 e  B5 e | A5 e  A4 s  B4 s  C5 q  B4 e  E5 s  F#5 s  D#5 e.  E5 s | E5 q |"
   }
  }
 },
 {
  "item": "BLKTR",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl",
   "pae": "{'3AB''CD}{8EE}{6E'B3''CD}{CD6EEE}6{E'B3''CD}/",
   "notes": "| A4 32nd  B4 32nd  C#5 32nd  D5 32nd  E5 e  E5 e  E5 s  B4 s  C#5 32nd  D5 32nd  C#5 32nd  D5 32nd  E5 s  E5 s  E5 s  E5 s  B4 s  C#5 32nd  D5 32nd |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4F{6AGFE}4D'A/{'8F6DE}{8FG}{A,A}8-8A/",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "V",
    "pae": "2-/=3/4-8-''C4EE/2C4DD/2'G4GnA/nB8''CC4D'G/2''C4EE/4.C8C4DD/",
    "notes": "| rest h | rest x3 bars | rest q  rest e  C5 e  Eb5 q  Eb5 q | C5 h  D5 q  D5 q | G4 h  G4 q  A4 q | B4 q  C5 e  C5 e  D5 q  G4 q | C5 h  Eb5 q  Eb5 q | C5 q.  C5 e  D5 q  D5 q |",
    "text": "Je suis modeste et soumise"
   },
   "C": {
    "clef": "C-3",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "A solo",
    "pae": "8-6'DE8F6GA4AE/8-668EEE",
    "notes": "| rest e  D4 s  E4 s  F#4 e  G4 s  A4 s  A4 q  E4 q | rest e  E4 s  E4 s  E4 e |",
    "text": "In un mar tempestoso"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "'{3AB''CD6EE}{E'8B''3CD}{3CD6EEE}{E'8B''3CD}/",
    "notes": "| A4 32nd  B4 32nd  C#5 32nd  D5 32nd  E5 s  E5 s  E5 s  B4 e  C#5 32nd  D5 32nd  C#5 32nd  D5 32nd  E5 s  E5 s  E5 s  E5 s  B4 e  C#5 32nd  D5 32nd |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
