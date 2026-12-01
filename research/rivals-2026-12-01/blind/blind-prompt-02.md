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
  "item": "DBFVB",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "S",
   "pae": "=16/2-4-{''8.E6C}/'4A{''8.E6C}'4A{''8.F6xD}/4.E6{FD}4E",
   "notes": "| rest x16 bars | rest h  rest q  E5 e.  C#5 s | A4 q  E5 e.  C#5 s  A4 q  F#5 e.  D#5 s | E5 q.  F#5 s  D5 s  E5 q |",
   "text": "Se puntano le femmine"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "{''8D'B}{8G''D}{'8BG}/{''8GE}{8CG}{8EC}/{8AF}{8DA}{8F'B}/",
    "notes": "| D5 e  B4 e  G4 e  D5 e  B4 e  G4 e | G5 e  E5 e  C5 e  G5 e  E5 e  C5 e | A5 e  F#5 e  D5 e  A5 e  F#5 e  B4 e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "2/2",
    "voice": "S",
    "pae": "4-/=5/2-4-''C/'{68.AF}''4C{68.'AF}''4D/'{8.nB''33CD}4C-'bB/4A''C4.F'8A/4AG4-",
    "notes": "| rest q | rest x5 bars | rest h  rest q  C5 q | A4 s  F4 e.  C5 q  A4 s  F4 e.  D5 q | B4 e.  C5 32nd  D5 32nd  C5 q  rest q  Bb4 q | A4 q  C5 q  F5 q.  A4 e | A4 q  G4 q  rest q |",
    "text": "Per quel paterno amplesso"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4C/{68.'AF}''4C'{68.AF}''4D/'{8.nB''33CD}4C-C/{'6bB''B'''C''B}{6AABA}{GGAG}{FFGF}/{8.E33FG}4F-",
    "notes": "| C5 q | A4 s  F4 e.  C5 q  A4 s  F4 e.  D5 q | B4 e.  C5 32nd  D5 32nd  C5 q  rest q  C5 q | Bb4 s  Bb5 s  C6 s  Bb5 s  A5 s  A5 s  Bb5 s  A5 s  G5 s  G5 s  A5 s  G5 s  F5 s  F5 s  G5 s  F5 s | E5 e.  F5 32nd  G5 32nd  F5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3",
    "voice": "",
    "pae": "G/{''8C'AF''C'AF}{''D'BG''D'BG}{''EC'A''EC'A}",
    "notes": "| G4 q | C5 e  A4 e  F4 e  C5 e  A4 e  F4 e  D5 e  B4 e  G4 e  D5 e  B4 e  G4 e  E5 e  C5 e  A4 e  E5 e  C5 e  A4 e |"
   }
  }
 },
 {
  "item": "FWXNS",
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
    "key_signature": "n",
    "time_signature": "4/4",
    "voice": "vl 1",
    "pae": "''{8C6CC}{8CC}{6C'CDE}{FGAB}/''{C'EFG}{AB''CD}{E'GAB}''{CDEF}/{GCDE}{FGAB}'''{8C''C}",
    "notes": "| C5 e  C5 s  C5 s  C5 e  C5 e  C5 s  C4 s  D4 s  E4 s  F4 s  G4 s  A4 s  B4 s | C5 s  E4 s  F4 s  G4 s  A4 s  B4 s  C5 s  D5 s  E5 s  G4 s  A4 s  B4 s  C5 s  D5 s  E5 s  F5 s | G5 s  C5 s  D5 s  E5 s  F5 s  G5 s  A5 s  B5 s  C6 e  C5 e |"
   },
   "C": {
    "clef": "C+1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "2G4AAB''C2D'G4AAB''C2D'G",
    "notes": "| G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima  A4 semiminima  A4 semiminima  Bb4 semiminima  C5 semiminima  D5 minima  G4 minima |",
    "text": "Fecit potentiam, in brachio suo"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "4/4",
    "voice": "vl 1",
    "pae": "6''F^'A/4''F^'A8.-{3''FGAB}{8'''C''AFC}/4D^'D8.-{3''GAB'''C}{8D''BFD}/4C^'A8.-{3''FGAB}{8'''C''AFC}/!4-{8BG}!f/",
    "notes": "| [F5 A4] s | [F5 A4] q  rest e.  F5 32nd  G5 32nd  A5 32nd  Bb5 32nd  C6 e  A5 e  F5 e  C5 e | [D5 D4] q  rest e.  G5 32nd  A5 32nd  Bb5 32nd  C6 32nd  D6 e  Bb5 e  F5 e  D5 e | [C5 A4] q  rest e.  F5 32nd  G5 32nd  A5 32nd  Bb5 32nd  C6 e  A5 e  F5 e  C5 e | rest q  Bb5 e  G5 e  rest q  Bb5 e  G5 e |"
   }
  }
 },
 {
  "item": "WSBLM",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "'6D/4D8-6-F4F3-{DEFGAB''C}/{8D'FE''C}4D",
   "notes": "| D4 s | D4 q  rest e  rest s  F#4 s  F#4 q  rest 32nd  D4 32nd  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 e  F#4 e  E4 e  C#5 e  D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'2D+{8D6ExF}{GAB''xC}/8D4A'''D''A8xF/4G^'B^D''4.G{6xFG}{8AG}/xF4A'''D''A8F/4G^'B^D",
    "notes": "| D4 h~  D4 e  E4 s  F#4 s  G4 s  A4 s  B4 s  C#5 s | D5 e  A5 q  D6 q  A5 q  F#5 e | [G5 B4 D4] q  G5 q.  F#5 s  G5 s  A5 e  G5 e | F#5 e  A5 q  D6 q  A5 q  F#5 e | [G5 B4 D4] q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6'D/4D8-6-F4F6-{3DEFGAB''C}/8{D'FE''C}{D'D}4-/8{''FA}-F{EA}-",
    "notes": "| D4 s | D4 q  rest e  rest s  F#4 s  F#4 q  rest s  D4 32nd  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 e  F#4 e  E4 e  C#5 e  D5 e  D4 e  rest q | F#5 e  A5 e  rest e  F#5 e  E5 e  A5 e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C8-{3'CDEF}4G8.-3{GAB}/{''8CC'BA}4G4-/,4A8-{3AB'CD}'4E8.-3{EFG}/",
    "notes": "| C4 q  rest e  C4 32nd  D4 32nd  E4 32nd  F4 32nd  G4 q  rest e.  G4 32nd  A4 32nd  B4 32nd | C5 e  C5 e  B4 e  A4 e  G4 q  rest q | A3 q  rest e  A3 32nd  B3 32nd  C4 32nd  D4 32nd  E4 q  rest e.  E4 32nd  F4 32nd  G4 32nd |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6'D/4D8-6-F4F3-{DEFGAB''C}/{8D'FE''C}{D'D}4-/{6D''D'AF}{D''D'AF}4''FF/{6'A''AEC}",
    "notes": "| D4 s | D4 q  rest e  rest s  F#4 s  F#4 q  rest 32nd  D4 32nd  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 e  F#4 e  E4 e  C#5 e  D5 e  D4 e  rest q | D4 s  D5 s  A4 s  F#4 s  D4 s  D5 s  A4 s  F#4 s  F#5 q  F#5 q | A4 s  A5 s  E5 s  C#5 s |"
   }
  }
 },
 {
  "item": "XQKPH",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "''8{GGBB}/{A'''C}''4B/'''{8.D6C}''{8.B6A}/8{GA}q8G{8F6ED}/8{GGBB}/",
   "notes": "| G5 e  G5 e  B5 e  B5 e | A5 e  C6 e  B5 q | D6 e.  C6 s  B5 e.  A5 s | G5 e  A5 e  G5 e(g)  F#5 e  E5 s  D5 s | G5 e  G5 e  B5 e  B5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "8A/4.A''8D{'AG}/4F{8FDFA}/4B{6B''CDC}{EDC'B}/''8qC{8'B6AB}{8A''DDF}/{6FEGF}{AGFE}{GFED}/",
    "notes": "| A4 e | A4 q.  D5 e  A4 e  G4 e | F#4 q  F#4 e  D4 e  F#4 e  A4 e | B4 q  B4 s  C#5 s  D5 s  C#5 s  E5 s  D5 s  C#5 s  B4 s | C#5 e(g)  B4 e  A4 s  B4 s  A4 e  D5 e  D5 e  F#5 e | F#5 s  E5 s  G5 s  F#5 s  A5 s  G5 s  F#5 s  E5 s  G5 s  F#5 s  E5 s  D5 s |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFCGD",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "''{6EDDC}{C'B8B}/{''6C'BBA}{AG8G}/{6GAAG}{G''CC'B}/",
    "notes": "| E5 s  D#5 s  D#5 s  C#5 s  C#5 s  B4 s  B4 e | C#5 s  B4 s  B4 s  A4 s  A4 s  G#4 s  G#4 e | G#4 s  A4 s  A4 s  G#4 s  G#4 s  C#5 s  C#5 s  B4 s |"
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
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "b",
    "pae": "8-/{'CCCC}/{,BBBB}/{AAAA}/{G6.G3F}8{EC}/",
    "notes": "| rest e | C4 e  C4 e  C4 e  C4 e | B3 e  B3 e  B3 e  B3 e | A3 e  A3 e  A3 e  A3 e | G3 e  G3 s.  F3 32nd  E3 e  C3 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
