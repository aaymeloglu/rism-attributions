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

## Your batch file (batch_06.json)

```json
[
 {
  "item": "GHCLN",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bBEA",
   "time_signature": "3/4",
   "voice": "S",
   "pae": "=/4--'B/BGA/B''4.E8D/qD4CC8-E/4E'B{8.G6B}/q''8C{'BA}qA{AG}qAGF/4AG-/",
   "notes": "| rest | rest q  rest q  Bb4 q | Bb4 q  G4 q  Ab4 q | Bb4 q  Eb5 q.  D5 e | D5 e(g)  C5 q  C5 q  rest e  Eb5 e | Eb5 q  Bb4 q  G4 e.  Bb4 s | C5 e(g)  Bb4 e  Ab4 e  Ab4 e(g)  Ab4 e  G4 e  Ab4 e(g)  G4 e  F4 e | Ab4 q  G4 q  rest q |",
   "text": "Per quel paterno amplesso"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "V 1 coro",
    "pae": "''8C/2C'4.A8B/''2CF/",
    "notes": "| C5 e | C5 h  A4 q.  Bb4 e | C5 h  F5 h |",
    "text": "Es ist dir gesagt Mensch"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "3/4",
    "voice": "S solo",
    "pae": "=3/4--//'B/BGA/B--/=/",
    "notes": "| rest x3 bars | rest q  rest q | B4 q | B4 q  G#4 q  A4 q | B4 q  rest q  rest q | rest |",
    "text": "Des Morgens ruf ich"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "T",
    "pae": "1-/-/-/-/'1D/2D,B/'CD/",
    "notes": "| rest w | rest w | rest w | rest w | D4 w | D4 h  B3 h | C4 h  D4 h |",
    "text": "Ego rogabo patrem, et alium Paraclitum"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=1/4--'B/BGA/B''4.E8D/q8D4CC8-E/4E'B{8GB}/''q8C'{BA}{AG}q8AGF/4AG",
    "notes": "| rest | rest q  rest q  Bb4 q | Bb4 q  G4 q  Ab4 q | Bb4 q  Eb5 q.  D5 e | D5 e(g)  C5 q  C5 q  rest e  Eb5 e | Eb5 q  Bb4 q  G4 e  Bb4 e | C5 e(g)  Bb4 e  Ab4 e  Ab4 e  G4 e  Ab4 e(g)  G4 e  F4 e | Ab4 q  G4 q |",
    "text": "Per quel paterno amplesso"
   }
  }
 },
 {
  "item": "WXZGT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "cemb",
   "pae": "''8D/4.D'4B''8C/i/4D8D{GFE}/4.E4D8D/4D8C'4B",
   "notes": "| D5 e | D5 q.  B4 q  C5 e | D5 q.  B4 q  C5 e | D5 q  D5 e  G5 e  F#5 e  E5 e | E5 q.  D5 q  D5 e | D5 q  C5 e  B4 q |",
   "text": "[Fillettes folettes n'allez jamais seulettes]"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "=3/4-8-'A/4A{8FG}/4A{8FG}/4A''D/'A8-",
    "notes": "| rest x3 bars | rest q  rest e  A4 e | A4 q  F#4 e  G4 e | A4 q  F#4 e  G4 e | A4 q  D5 q | A4 q  rest e |",
    "text": "Zu hellem Biere hellen Sang"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "B solo",
    "pae": "=11/4(-)8-4-//8,G/4G{6EF}4G{6EF}/4G8'C4E",
    "notes": "| rest x11 bars | rest q  rest e  rest q | G3 e | G3 q  E3 s  F3 s  G3 q  E3 s  F3 s | G3 q  C4 e  E4 q |",
    "text": "Das schönste Weib im ganzen Land"
   },
   "C": {
    "clef": "G-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "hurdy-gurdy 1",
    "pae": "''8G/4.G4E8F/4.G4E8F/4G8G{'''C''BA}/4A8G4-8G/4G8F4E8F/4G",
    "notes": "| G5 e | G5 q.  E5 q  F5 e | G5 q.  E5 q  F5 e | G5 q  G5 e  C6 e  B5 e  A5 e | A5 q  G5 e  rest q  G5 e | G5 q  F5 e  E5 q  F5 e | G5 q |",
    "text": "[Fillettes jeunette]"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "=3/4-8-'A/4A{8FG}/4A{8FG}/4A''D/'A8-",
    "notes": "| rest x3 bars | rest q  rest e  A4 e | A4 q  F#4 e  G4 e | A4 q  F#4 e  G4 e | A4 q  D5 q | A4 q  rest e |",
    "text": "Zu hellem Biere hellen Sang"
   }
  }
 },
 {
  "item": "JCRFB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''4GFG4-/{8GD}{6GAFG}{8ADAD}/{6BAGA}{BGAB}{8ADDD}/",
   "notes": "| G5 q  F#5 q  G5 q  rest q | G5 e  D5 e  G5 s  A5 s  F#5 s  G5 s  A5 e  D5 e  A5 e  D5 e | B5 s  A5 s  G5 s  A5 s  B5 s  G5 s  A5 s  B5 s  A5 e  D5 e  D5 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "bc",
    "pae": "1,DxCD,,AA,D,,A,D2,,A,E4DE2F",
    "notes": "| D3 w  C#3 w  D3 w  A2 w  A2 w  D3 w  A2 w  D3 w  A2 h  E3 h  D3 q  E3 q  F3 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''{D6E'G}8{FG}{B6''C'B}8{AtG}/8''{D6E'G}8{FG}6''{DEDE}8.{D6E}/",
    "notes": "| D5 e  E5 s  G4 s  F#4 e  G4 e  B4 e  C5 s  B4 s  A4 e  G4 e | D5 e  E5 s  G4 s  F#4 e  G4 e  D5 s  E5 s  D5 s  E5 s  D5 e.  E5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "V",
    "pae": "4.'G8F{EEFG}/gG{F6EF}2E4-/4.B8A{GGAB}/gB{A6GA}2G4''E/",
    "notes": "| G4 q.  F4 e  Eb4 e  Eb4 e  F4 e  G4 e | G4 e(g)  F4 e  Eb4 s  F4 s  Eb4 h  rest q | Bb4 q.  Ab4 e  G4 e  G4 e  Ab4 e  Bb4 e | Bb4 e(g)  Ab4 e  G4 s  Ab4 s  G4 h  Eb5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4D8-{6DC}{8D,A'DF}/4D8-{6DC}{8D,A'DF}/4E8-{6ED}{8E,A'EG}/4E8-",
    "notes": "| D4 q  rest e  D4 s  C#4 s  D4 e  A3 e  D4 e  F#4 e | D4 q  rest e  D4 s  C#4 s  D4 e  A3 e  D4 e  F#4 e | E4 q  rest e  E4 s  D4 s  E4 e  A3 e  E4 e  G4 e | E4 q  rest e |"
   }
  }
 },
 {
  "item": "HTMDK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "{'6DCDE}{8DE}4F/8-{''6DC}{8D6CD}{8FD}4D/",
   "notes": "| D4 s  C#4 s  D4 s  E4 s  D4 e  E4 e  F#4 q | rest e  D5 s  C#5 s  D5 e  C#5 s  D5 s  F#5 e  D5 e  D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4A'''6qC6''{8B6AG}8{GA}-E/({6FGF})({6ABA})'''{8D6-''6F}({EFE})({ABA})'''{8C6-''6E}/({DC'B})({AGF}){8.E''6D}({6CEC})'8A-A/({6GAB})8A({6B''CD})8C{C'B}-A/",
    "notes": "| A5 q  C#6 s(g)  B5 e  A5 s  G#5 s  G#5 e  A5 e  rest e  E5 e | F#5 s(3:2)  G#5 s(3:2)  F#5 s(3:2)  A5 s(3:2)  B5 s(3:2)  A5 s(3:2)  D6 e  rest s  F#5 s  E5 s(3:2)  F#5 s(3:2)  E5 s(3:2)  A5 s(3:2)  B5 s(3:2)  A5 s(3:2)  C#6 e  rest s  E5 s | D5 s(3:2)  C#5 s(3:2)  B4 s(3:2)  A4 s(3:2)  G#4 s(3:2)  F#4 s(3:2)  E4 e.  D5 s  C#5 s(3:2)  E5 s(3:2)  C#5 s(3:2)  A4 e  rest e  A4 e | G#4 s(3:2)  A4 s(3:2)  B4 s(3:2)  A4 e  B4 s(3:2)  C#5 s(3:2)  D5 s(3:2)  C#5 e  C#5 e  B4 e  rest e  A4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "''6DCDC8D-4F8.F6F/i/",
    "notes": "| D5 s  C#5 s  D5 s  C#5 s  D5 e  rest e  F#5 q  F#5 e.  F#5 s | D5 s  C#5 s  D5 s  C#5 s  D5 e  rest e  F#5 q  F#5 e.  F#5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4-'gE{6DCDE}{8DE}4F/8-{''6DC}q8E{D6CD}{8FD}q8E4D/",
    "notes": "| rest q  E4 e(g)  D4 s  C#4 s  D4 s  E4 s  D4 e  E4 e  F#4 q | rest e  D5 s  C#5 s  E5 e(g)  D5 e  C#5 s  D5 s  F#5 e  D5 e  E5 e(g)  D5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "2'E{8FGAG}/4G+{8G''C}{8'B''FD'B}/2'C{8DEFE}/2EF/2''G{8xFGAG}/4.G8A4.F8G",
    "notes": "| E4 h  F4 e  G4 e  A4 e  G4 e | G4 q~  G4 e  C5 e  B4 e  F5 e  D5 e  B4 e | C4 h  D4 e  E4 e  F4 e  E4 e | E4 h  F4 h | G5 h  F#5 e  G5 e  A5 e  G5 e | G5 q.  A5 e  F5 q.  G5 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
