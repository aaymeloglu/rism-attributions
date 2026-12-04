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
  "item": "QTZGL",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": "6-{'FAF}{''C'FAF}/4''DC/{'''6C''AFC}{BEGC}/{AFED}{C'BAG}/",
   "notes": "| rest s  F4 s  A4 s  F4 s  C5 s  F4 s  A4 s  F4 s | D5 q  C5 q | C6 s  A5 s  F5 s  C5 s  Bb5 s  E5 s  G5 s  C5 s | A5 s  F5 s  E5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "b",
    "pae": "8-/{'CCCC}/{,BBBB}/{AAAA}/{G6.G3F}8{EC}/",
    "notes": "| rest e | C4 e  C4 e  C4 e  C4 e | B3 e  B3 e  B3 e  B3 e | A3 e  A3 e  A3 e  A3 e | G3 e  G3 s.  F3 32nd  E3 e  C3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "'4D8-{6DC}/{8DDFD}/4A8-{6DE}/{8DDFD}/,4A",
    "notes": "| D4 q  rest e  D4 s  C#4 s | D4 e  D4 e  F#4 e  D4 e | A4 q  rest e  D4 s  E4 s | D4 e  D4 e  F#4 e  D4 e | A3 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "=15/4-8-''F/({6FED})8D({6DC'B})8B/g''F({6EDC})8C-C/({6DFE})({EGF})({FGF})",
    "notes": "| rest x15 bars | rest q  rest e  F5 e | F5 s(3:2)  Eb5 s(3:2)  D5 s(3:2)  D5 e  D5 s(3:2)  C5 s(3:2)  Bb4 s(3:2)  Bb4 e | F5 e(g)  Eb5 s(3:2)  D5 s(3:2)  C5 s(3:2)  C5 e  rest e  C5 e | D5 s(3:2)  F5 s(3:2)  Eb5 s(3:2)  Eb5 s(3:2)  G5 s(3:2)  F5 s(3:2)  F5 s(3:2)  G5 s(3:2)  F5 s(3:2) |",
    "text": "Sospiri del cor mio"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "'6-{FAF}{''C'FAF}/4''DC/{6'''C''AFC}{BGEC}/{AFED}{C'BAG}/",
    "notes": "| rest s  F4 s  A4 s  F4 s  C5 s  F4 s  A4 s  F4 s | D5 q  C5 q | C6 s  A5 s  F5 s  C5 s  Bb5 s  G5 s  E5 s  C5 s | A5 s  F5 s  E5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s |"
   }
  }
 },
 {
  "item": "BPRFC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/8",
   "voice": "org",
   "pae": "{''8B'6B''DCE}/{DFBFDB}/{GFEDCD}/{'BFDF,B'B}/",
   "notes": "| B5 e  B4 s  D5 s  C#5 s  E5 s | D5 s  F#5 s  B5 s  F#5 s  D5 s  B5 s | G5 s  F#5 s  E5 s  D5 s  C#5 s  D5 s | B4 s  F#4 s  D4 s  F#4 s  B3 s  B4 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "3/8",
    "voice": "keyb",
    "pae": "4.''G/4.F/A/G/B/A/'''C/''B/8'''D{6''BAB'''C}/",
    "notes": "| G5 q. | F#5 q. | A5 q. | G5 q. | B5 q. | A5 q. | C6 q. | B5 q. | D6 e  B5 s  A5 s  B5 s  C6 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "",
    "pae": "{8''A6'A''C'B''D}/{CEAECA}/{FEDC'B''C}/",
    "notes": "| A5 e  A4 s  C5 s  B4 s  D5 s | C5 s  E5 s  A5 s  E5 s  C5 s  A5 s | F5 s  E5 s  D5 s  C5 s  B4 s  C5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "8''E4E/{3ED}gD4C6C/{3DE6F}{8C'B}/8''Cq8'B4A/",
    "notes": "| E5 e  E5 q | E5 32nd  D5 32nd  D5 e(g)  C#5 q  C#5 s | D5 32nd  E5 32nd  F#5 s  C#5 e  B4 e | C#5 e  B4 e(g)  A4 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/8",
    "voice": "cemb",
    "pae": "{''8B'6B''DCE}/{DFBFDB}/{GFEDCD}/{'BFDF,B'B}/",
    "notes": "| B5 e  B4 s  D5 s  C#5 s  E5 s | D5 s  F#5 s  B5 s  F#5 s  D5 s  B5 s | G5 s  F#5 s  E5 s  D5 s  C#5 s  D5 s | B4 s  F#4 s  D4 s  F#4 s  B3 s  B4 s |"
   }
  }
 },
 {
  "item": "JPDLX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "4.'A{6BA}/4.''C{6DC}/{8.E3FG}{8AE}/",
   "notes": "| A4 q.  B4 s  A4 s | C#5 q.  D5 s  C#5 s | E5 e.  F#5 32nd  G#5 32nd  A5 e  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "4A{8.B6''C}/4DF/ED/4.'A8B/4''DC/'B''C/DF/2'A/",
    "notes": "| A4 q  B4 e.  C#5 s | D5 q  F#5 q | E5 q  D5 q | A4 q.  B4 e | D5 q  C#5 q | B4 q  C#5 q | D5 q  F#5 q | A4 h |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''Ct4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}6-'{G''CE}/8{D'D}{EF}/",
    "notes": "| C5 q  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s  G4 s  C5 s  E5 s | D5 e  D4 e  E4 e  F4 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "'4.A{6BA}/''4.C{6DC}/{8.E3FG}{8.A6E}/{8.F3EF}4E/'4.A{6BA}/''4.C{6DC}/8.E",
    "notes": "| A4 q.  B4 s  A4 s | C#5 q.  D5 s  C#5 s | E5 e.  F#5 32nd  G#5 32nd  A5 e.  E5 s | F#5 e.  E5 32nd  F#5 32nd  E5 q | A4 q.  B4 s  A4 s | C#5 q.  D5 s  C#5 s | E5 e. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "=4/4BB/''C'B/''D8{E'B}/{8.B6A}8G-/",
    "notes": "| rest x4 bars | Bb4 q  Bb4 q | C5 q  Bb4 q | D5 q  Eb5 e  Bb4 e | Bb4 e.  Ab4 s  G4 e  rest e |",
    "text": "Trostlos fließen meine Tränen"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
