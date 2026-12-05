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
  "item": "LDRRT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "tr 1",
   "pae": "=1/2-4-8.6{'BA}/4A8.6{EE}{EBAG}/{FGEF}4D-/",
   "notes": "| rest | rest h  rest q  B4 e.  A4 s | A4 q  E4 e.  E4 s  E4 e.  B4 s  A4 e.  G4 s | F#4 e.  G4 s  E4 e.  F#4 s  D4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "fl solo",
    "pae": "''4B8B{B8.'''E6D}/{8D''AA}{8.A'''6EDC}/{8.''B6A8G}{GAxA}/4B'8BB--/48'''CC{8.C6DxDE}/{8E''AA}",
    "notes": "| B5 q  B5 e  B5 e  E6 e.  D6 s | D6 e  A5 e  A5 e  A5 e.  E6 s  D6 s  C6 s | B5 e.  A5 s  G5 e  G5 e  A5 e  A#5 e | B5 q  B4 e  B4 e  rest e  rest e | C6 q  C6 e  C6 e.  D6 s  D#6 s  E6 s | E6 e  A5 e  A5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F4E8-D/{CCDD}{EFFF}/{FFFF}{FEBB}/",
    "notes": "| F#4 q  rest e  F#4 e  E4 q  rest e  D4 e | C#4 e  C#4 e  D4 e  D4 e  E4 e  F#4 e  F#4 e  F#4 e | F#4 e  F#4 e  F#4 e  F#4 e  F#4 e  E4 e  B4 e  B4 e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "8'A/4A{8''ED}4C'B/{8A''C}{'BA}qA4xG8-E/",
    "notes": "| A4 e | A4 q  E5 e  D5 e  C5 q  B4 q | A4 e  C5 e  B4 e  A4 e  A4 e(g)  G#4 q  rest e  E4 e |",
    "text": "Wir bringen weinend unsern Dank"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4F6-{FED}{8CD}{8.C6C}/'4B-{''6FC}{8D'B}-{''6FC}/8D4F8E4F-/",
    "notes": "| F#5 q  rest s  F#5 s  E5 s  D5 s  C#5 e  D5 e  C#5 e.  C#5 s | B4 q  rest q  F#5 s  C#5 s  D5 e  B4 e  rest e  F#5 s  C#5 s | D5 e  F#5 q  E5 e  F#5 q  rest q |"
   }
  }
 },
 {
  "item": "FWXRS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c/",
   "voice": "pf",
   "pae": "4''DGEA/{8GFEF}q8F4GD/{8GFED}4.D",
   "notes": "| D5 q  G5 q  E5 q  A5 q | G5 e  F#5 e  E5 e  F#5 e  F#5 e(g)  G5 q  D5 q | G5 e  F#5 e  E5 e  D5 e  D5 q. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "cemb (pf)",
    "pae": "4''DGEA/8{GFEF}8qF4GD/8{GFED}4.D8xD/8{EnDC'B}4B8A-/",
    "notes": "| D5 q  G5 q  E5 q  A5 q | G5 e  F#5 e  E5 e  F#5 e  F#5 e(g)  G5 q  D5 q | G5 e  F#5 e  E5 e  D5 e  D5 q.  D#5 e | E5 e  D5 e  C5 e  B4 e  B4 q  A4 e  rest e |"
   },
   "B": {
    "clef": "C-3",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "A",
    "pae": "=8/4-'GGG/G8FF{E6FG}{8AG}/{FD}2G4F/'4.E8E4D-/",
    "notes": "| rest x8 bars | rest q  G4 q  G4 q  G4 q | G4 q  F#4 e  F#4 e  E4 e  F#4 s  G4 s  A4 e  G4 e | F#4 e  D4 e  G4 h  F#4 q | E4 q.  E4 e  D4 q  rest q |",
    "text": "Christus kommt her aus den Vätern"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "V",
    "pae": "=34/!{(8'A''DC)}{('BAG)}!f/{(ABA)}{(EFE)}{(ABA)}{(B''C'B)}/",
    "notes": "| rest x34 bars | A4 e(3:2)  D5 e(3:2)  C#5 e(3:2)  B4 e(3:2)  A4 e(3:2)  G#4 e(3:2)  A4 e(3:2)  D5 e(3:2)  C#5 e(3:2)  B4 e(3:2)  A4 e(3:2)  G#4 e(3:2) | A4 e(3:2)  B4 e(3:2)  A4 e(3:2)  E4 e(3:2)  F#4 e(3:2)  E4 e(3:2)  A4 e(3:2)  B4 e(3:2)  A4 e(3:2)  B4 e(3:2)  C#5 e(3:2)  B4 e(3:2) |",
    "text": "Pour un coeur volage"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "pf",
    "pae": "''4DGEA/{8GFEF}gF4GD/{8GFED}4.D8xD/{EDC'B}4B8A-/",
    "notes": "| D5 q  G5 q  E5 q  A5 q | G5 e  F#5 e  E5 e  F#5 e  F#5 e(g)  G5 q  D5 q | G5 e  F#5 e  E5 e  D5 e  D5 q.  D#5 e | E5 e  D5 e  C5 e  B4 e  B4 q  A4 e  rest e |"
   }
  }
 },
 {
  "item": "HPTRL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "treble",
   "pae": "'4B''F'B/4B2A/(4{''8CDE};3)4DC/",
   "notes": "| Bb4 q  F5 q  Bb4 q | Bb4 q  A4 h | C5 e(3:2)  D5 e(3:2)  Eb5 e(3:2)  D5 q  C5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "{66''FC8.F}{6C8.F}{6CFC}/{6GC8.G}{6C8.G}{6CGC}/{6AGFE}{FC'A''C}{'F''AGF}/{ED8C}",
    "notes": "| F5 s  C5 s  F5 e.  C5 s  F5 e.  C5 s  F5 s  C5 s | G5 s  C5 s  G5 e.  C5 s  G5 e.  C5 s  G5 s  C5 s | A5 s  G5 s  F5 s  E5 s  F5 s  C5 s  A4 s  C5 s  F4 s  A5 s  G5 s  F5 s | E5 s  D5 s  C5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "8''G-4.'''C8''E/{8FG}2A/8D-4.A8D/{EA}2G/4'G''4.E8'G/{8xF''E}2D/4'G''4.E8D/C-'''C-",
    "notes": "| G5 e  rest e  C6 q.  E5 e | F5 e  G5 e  A5 h | D5 e  rest e  A5 q.  D5 e | E5 e  A5 e  G5 h | G4 q  E5 q.  G4 e | F#4 e  E5 e  D5 h | G4 q  E5 q.  D5 e | C5 e  rest e  C6 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "3/4",
    "voice": "cl 1",
    "pae": "8''E-4.A8C/{DE}2F/8'B-4.''F8'B/{''CF}4E+8E-/",
    "notes": "| Eb5 e  rest e  Ab5 q.  C5 e | Db5 e  Eb5 e  F5 h | Bb4 e  rest e  F5 q.  Bb4 e | C5 e  F5 e  Eb5 q~  Eb5 e  rest e |",
    "text": "[Salut à la France à mes beaux jours]"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4'B''F'B+/B2A/({8''CDE})4DC/DC'B/({8''DCD})4FD/C",
    "notes": "| Bb4 q  F5 q  Bb4 q~ | Bb4 q  A4 h | C5 e(3:2)  D5 e(3:2)  Eb5 e(3:2)  D5 q  C5 q | D5 q  C5 q  Bb4 q | D5 e(3:2)  C5 e(3:2)  D5 e(3:2)  F5 q  D5 q | C5 q |"
   }
  }
 },
 {
  "item": "XSMSP",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/8",
   "voice": "vl",
   "pae": "{6'D''D'A''D'FA}/{D''FDF'A''F}/",
   "notes": "| D4 s  D5 s  A4 s  D5 s  F#4 s  A4 s | D4 s  F#5 s  D5 s  F#5 s  A4 s  F#5 s |"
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
    "clef": "C-4",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "vlc",
    "pae": "{,,8G,GDG,,B,D}/{,,G,BGB}{DB}/{,,B'D,B'D,GB}/,D",
    "notes": "| G2 e  G3 e  D3 e  G3 e  B2 e  D3 e | G2 e  B3 e  G3 e  B3 e  D3 e  B3 e | B2 e  D4 e  B3 e  D4 e  G3 e  B3 e | D3 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "''{8A'''C''F}/4E8F/{GAB}/G--/{A'''C''F}/",
    "notes": "| A5 e  C6 e  F5 e | E5 q  F5 e | G5 e  A5 e  Bb5 e | G5 e  rest e  rest e | A5 e  C6 e  F5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "'8{B''DC}/'{BFD}/''{DFE}/{D'BF}/''6{FFFFFF}/{FFFFFF}/{FGABAB}/4F",
    "notes": "| Bb4 e  D5 e  C5 e | Bb4 e  F4 e  D4 e | D5 e  F5 e  Eb5 e | D5 e  Bb4 e  F4 e | F5 s  F5 s  F5 s  F5 s  F5 s  F5 s | F5 s  F5 s  F5 s  F5 s  F5 s  F5 s | F5 s  G5 s  A5 s  Bb5 s  A5 s  Bb5 s | F5 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
