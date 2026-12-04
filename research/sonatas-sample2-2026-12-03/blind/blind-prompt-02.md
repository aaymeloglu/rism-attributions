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
  "item": "PNSKM",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "n",
   "time_signature": "4/4",
   "voice": "S",
   "pae": "4-8A6bB''C'4F-/=/''4C8-'GE6EF4G/8-CCDEFGG/6-GG8GA6bBBB-B''C'G/4A",
   "notes": "| rest q  A4 e  A#4 s  C5 s  F4 q  rest q | rest | C5 q  rest e  G4 e  E4 e  E4 s  F4 s  G4 q | rest e  C4 e  C4 e  D4 e  E4 e  F4 e  G4 e  G4 e | rest s  G4 s  G4 s  G4 e  A4 e  A#4 s  A#4 s  A#4 s  rest s  A#4 s  C5 s  G4 s | A4 q |",
   "text": "Raich mir die Handt"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "4/4",
    "voice": "clav",
    "pae": "'8C/4.C6DE8FFFF/EFGF4A8-D/4.D6ExF",
    "notes": "| C4 e | C4 q.  D4 s  E4 s  F4 e  F4 e  F4 e  F4 e | E4 e  F4 e  G4 e  F4 e  A4 q  rest e  D4 e | D4 q.  E4 s  Gb4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "4/4",
    "voice": "vl 1",
    "pae": "6''F^'A/4''F^'A8.-{3''FGAB}{8'''C''AFC}/4D^'D8.-{3''GAB'''C}{8D''BFD}/4C^'A8.-{3''FGAB}{8'''C''AFC}/!4-{8BG}!f/",
    "notes": "| [F5 A4] s | [F5 A4] q  rest e.  F5 32nd  G5 32nd  A5 32nd  Bb5 32nd  C6 e  A5 e  F5 e  C5 e | [D5 D4] q  rest e.  G5 32nd  A5 32nd  Bb5 32nd  C6 32nd  D6 e  Bb5 e  F5 e  D5 e | [C5 A4] q  rest e.  F5 32nd  G5 32nd  A5 32nd  Bb5 32nd  C6 e  A5 e  F5 e  C5 e | rest q  Bb5 e  G5 e  rest q  Bb5 e  G5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "4/4",
    "voice": "vl 1",
    "pae": "''{8C6CC}{8CC}{6C'CDE}{FGAB}/''{C'EFG}{AB''CD}{E'GAB}''{CDEF}/{GCDE}{FGAB}'''{8C''C}",
    "notes": "| C5 e  C5 s  C5 s  C5 e  C5 e  C5 s  C4 s  D4 s  E4 s  F4 s  G4 s  A4 s  B4 s | C5 s  E4 s  F4 s  G4 s  A4 s  B4 s  C5 s  D5 s  E5 s  G4 s  A4 s  B4 s  C5 s  D5 s  E5 s  F5 s | G5 s  C5 s  D5 s  E5 s  F5 s  G5 s  A5 s  B5 s  C6 e  C5 e |"
   },
   "D": {
    "clef": "C+1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "2G4AAB''C2D'G4AAB''C2D'G",
    "notes": "| G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima |",
    "text": "Fecit potentiam, in brachio suo"
   }
  }
 },
 {
  "item": "TZLRV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "vl",
   "pae": "{''6GFED}{EDC'B}/''8C4G8F/{E'C}{6CDEF}/{8G,G}'4G/",
   "notes": "| G5 s  F5 s  E5 s  D5 s  E5 s  D5 s  C5 s  B4 s | C5 e  G5 q  F5 e | E5 e  C4 e  C4 s  D4 s  E4 s  F4 s | G4 e  G3 e  G4 q |"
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
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "{''6.C3C}{DC'B''C}{6.D3D}{EDCD}/{6FE}4E{6DC}/{'6.B3B}{''C'BAB}",
    "notes": "| C#5 s.  C#5 32nd  D5 32nd  C#5 32nd  B4 32nd  C#5 32nd  D5 s.  D5 32nd  E5 32nd  D5 32nd  C#5 32nd  D5 32nd | F#5 s  E5 s  E5 q  D5 s  C#5 s | B4 s.  B4 32nd  C#5 32nd  B4 32nd  A4 32nd  B4 32nd |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "C1",
    "pae": "''4D6DC'BABAGxF4G''6DC'BA8G/",
    "notes": "| D5 q  D5 s  C5 s  B4 s  A4 s  B4 s  A4 s  G4 s  F#4 s  G4 q  D5 s  C5 s  B4 s  A4 s  G4 e |",
    "text": "Deus"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''Ct4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}6-'{G''CE}/8{D'D}{EF}/",
    "notes": "| C5 q  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s  G4 s  C5 s  E5 s | D5 e  D4 e  E4 e  F4 e |"
   }
  }
 },
 {
  "item": "BRHXN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "fl",
   "pae": "4'DBA/2.''D+/4D4.xCt8D/2D4'A/",
   "notes": "| D4 q  Bb4 q  A4 q | D5 h.~ | D5 q  Db5 q.  D5 e | D5 h  A4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4-8{'AB''C'A}/{B''D'B''CD'B}/4''C2A+/4A2G/4AEF/",
    "notes": "| rest q  A4 e  B4 e  C#5 e  A4 e | B4 e  D5 e  B4 e  C#5 e  D5 e  B4 e | C#5 q  A5 h~ | A5 q  G#5 h | A5 q  E5 q  F#5 q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "V",
    "pae": "2'B4GE/2''C4'B''E+/ExDE'B+/B2A",
    "notes": "| B4 h  G4 q  E4 q | C5 h  B4 q  E5 q~ | E5 q  D#5 q  E5 q  B4 q~ | B4 q  A4 h |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "S",
    "pae": "2'B4GE/2''C4'B''E+/ExDE'B+/B2A4G/2F8E",
    "notes": "| B4 h  G4 q  E4 q | C5 h  B4 q  E5 q~ | E5 q  D#5 q  E5 q  B4 q~ | B4 q  A4 h  G4 q | F#4 h  E4 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "bc",
    "pae": ",1A/2FD/1B/2A'D+/DxC/1D/,A/D/",
    "notes": "| A3 w | F3 h  D3 h | Bb3 w | A3 h  D4 h~ | D4 h  Db4 h | D4 w | A3 w | D3 w |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
