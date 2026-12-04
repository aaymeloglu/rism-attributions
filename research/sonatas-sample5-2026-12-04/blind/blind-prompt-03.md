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
  "item": "HBTBH",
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
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''{6.A3B}/{8.'''C6C}{8.C6D}{8C''B}-{6.G3A}/{8.B6B}{8.B6'''C}4''A8-",
    "notes": "| A5 s.  Bb5 32nd | C6 e.  C6 s  C6 e.  D6 s  C6 e  Bb5 e  rest e  G5 s.  A5 32nd | Bb5 e.  Bb5 s  Bb5 e.  C6 s  A5 q  rest e |"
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
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "8-/=3/4-8-'D/AAAA/AA-D/AAAA/GGFF/DDDD/4D8-",
    "notes": "| rest e | rest x3 bars | rest q  rest e  D4 e | A4 e  A4 e  A4 e  A4 e | A4 e  A4 e  rest e  D4 e | A4 e  A4 e  A4 e  A4 e | G4 e  G4 e  F#4 e  F#4 e | D4 e  D4 e  D4 e  D4 e | D4 q  rest e |",
    "text": "Kwa schule nina kuenda kusoma"
   }
  }
 },
 {
  "item": "DVRQS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/8",
   "voice": "pf",
   "pae": "''8{GFE}/{D'B''C}/{6'B''CD}'4G+/{8GFE}/",
   "notes": "| G5 e  F5 e  E5 e | D5 e  B4 e  C5 e | B4 s  C5 s  D5 s  G4 q~ | G4 e  F4 e  E4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/8",
    "voice": "ob",
    "pae": "{6.''C3D8C'B}/q8B4A8G/{F''DC}/qC4'B8A/",
    "notes": "| C5 s.  D5 32nd  C5 e  Bb4 e | Bb4 e(g)  A4 q  G4 e | F4 e  D5 e  C5 e | C5 e(g)  Bb4 q  A4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "org",
    "pae": "{''8GFE}/{D'B''C}/{'6B''CD}'4G+/{8GFE}/",
    "notes": "| G5 e  F5 e  E5 e | D5 e  B4 e  C5 e | B4 s  C5 s  D5 s  G4 q~ | G4 e  F4 e  E4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "''4G8F/4A8G/4F8E/4'''C8''B/4A8G/4F8E/",
    "notes": "| G5 q  F5 e | Ab5 q  G5 e | F5 q  Eb5 e | C6 q  Bb5 e | Ab5 q  G5 e | F5 q  Eb5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/8",
    "voice": "V",
    "pae": "''8E'B''C/'4B8A/4G8F/EEF/6GF{EFGA}/{BAB''xCxD'B}/''4.E/4.xD/",
    "notes": "| E5 e  B4 e  C5 e | B4 q  A4 e | G4 q  F#4 e | E4 e  E4 e  F#4 e | G4 s  F#4 s  E4 s  F#4 s  G4 s  A4 s | B4 s  A4 s  B4 s  C#5 s  D#5 s  B4 s | E5 q. | D#5 q. |",
    "text": "Le rossignol qui fait l'amour"
   }
  }
 },
 {
  "item": "WDBPB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "pf",
   "pae": "4.D8E{8.F6G8.E6F}/{8D6EF}{GAB''C}{DEFG}{AFED}/",
   "notes": "| D4 q.  E4 e  F#4 e.  G4 s  E4 e.  F#4 s | D4 e  E4 s  F#4 s  G4 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s  A5 s  F#5 s  E5 s  D5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "q6''D4.8'DE{8.6FGEF}/{8D6EF}{GAB''C}{DEFG}{AFED}/",
    "notes": "| D5 s(g)  D4 q.  E4 e  F#4 e.  G4 s  E4 e.  F#4 s | D4 e  E4 s  F#4 s  G4 s  A4 s  B4 s  C#5 s  D5 s  E5 s  F#5 s  G5 s  A5 s  F#5 s  E5 s  D5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'{8C6DE}{FGAB}''{8C6DE}{6FGAB}/'''{8CCCC}2C/",
    "notes": "| C4 e  D4 s  E4 s  F4 s  G4 s  A4 s  B4 s  C5 e  D5 s  E5 s  F5 s  G5 s  A5 s  B5 s | C6 e  C6 e  C6 e  C6 e  C6 h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "=2/4.'A+3{A5B''CDEFG}4AA+/8{AGxFG}4G-/=1/4.'E+3{E5FGAB''CD}8{E6DC}{C'BAG}/8{GFnEF}",
    "notes": "| rest x2 bars | Ab4 q.~  Ab4 32nd  Bb4 64th  C5 64th  D5 64th  Eb5 64th  F5 64th  G5 64th  Ab5 q  Ab5 q~ | Ab5 e  G5 e  Gb5 e  G5 e  G5 q  rest q | rest | Eb4 q.~  Eb4 32nd  F4 64th  G4 64th  Ab4 64th  Bb4 64th  C5 64th  D5 64th  Eb5 e  D5 s  C5 s  C5 s  Bb4 s  Ab4 s  G4 s | G4 e  F4 e  E4 e  F4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C8-{3'CDEF}4G8.-3{GAB}/{''8CC'BA}4G4-/,4A8-{3AB'CD}'4E8.-3{EFG}/",
    "notes": "| C4 q  rest e  C4 32nd  D4 32nd  E4 32nd  F4 32nd  G4 q  rest e.  G4 32nd  A4 32nd  B4 32nd | C5 e  C5 e  B4 e  A4 e  G4 q  rest q | A3 q  rest e  A3 32nd  B3 32nd  C4 32nd  D4 32nd  E4 q  rest e.  E4 32nd  F4 32nd  G4 32nd |"
   }
  }
 },
 {
  "item": "BSDZM",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "pf primo",
   "pae": "''4FFG/FE-/AAB/AG-/'''C''BA/BAG/AB'''C/",
   "notes": "| F5 q  F5 q  G5 q | F5 q  E5 q  rest q | A5 q  A5 q  Bb5 q | A5 q  G5 q  rest q | C6 q  Bb5 q  A5 q | Bb5 q  A5 q  G5 q | A5 q  Bb5 q  C6 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "ob 1",
    "pae": "''4.D8D{E6DC}/4.F8F{8G6FE}/{8A6BG}{8F6GE}",
    "notes": "| D5 q.  D5 e  E5 e  D5 s  C#5 s | F#5 q.  F#5 e  G5 e  F#5 s  E5 s | A5 e  B5 s  G5 s  F#5 e  G5 s  E5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "'4AAB/AG-/''CCD/C'B-/''4E+{6EDC'B}",
    "notes": "| A4 q  A4 q  B4 q | A4 q  G#4 q  rest q | C#5 q  C#5 q  D5 q | C#5 q  B4 q  rest q | E5 q~  E5 s  D5 s  C#5 s  B4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf primo",
    "pae": "4''FFG/FE-/AAB/AG-/",
    "notes": "| F5 q  F5 q  G5 q | F5 q  E5 q  rest q | A5 q  A5 q  Bb5 q | A5 q  G5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "ob 1",
    "pae": "''4.D8D{E6DC}/4.F8F{8G6FE}/{8A6BG}{8F6GE}",
    "notes": "| D5 q.  D5 e  E5 e  D5 s  C#5 s | F#5 q.  F#5 e  G5 e  F#5 s  E5 s | A5 e  B5 s  G5 s  F#5 e  G5 s  E5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
