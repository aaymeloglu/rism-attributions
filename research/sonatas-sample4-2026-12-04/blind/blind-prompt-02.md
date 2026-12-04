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
  "item": "BDHHF",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "Bass",
   "pae": ",4D'D2xC/4D,D2E/xF4G,,G/,DC,,2B/",
   "notes": "| D3 q  D4 q  Db4 h | D4 q  D3 q  E3 h | Gb3 h  G3 q  G2 q | D3 q  C3 q  Bb2 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{8''B8.'B}{6''CDE}{8F8.F}{6AGF}/{8B8.'B}{6''CDE}{8F8.F}{6AGF}/8B4B8B",
    "notes": "| Bb5 e  Bb4 e.  C5 s  D5 s  Eb5 s  F5 e  F5 e.  A5 s  G5 s  F5 s | Bb5 e  Bb4 e.  C5 s  D5 s  Eb5 s  F5 e  F5 e.  A5 s  G5 s  F5 s | Bb5 e  Bb5 q  Bb5 e |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "org",
    "pae": "{6(,GnAnB)}/'4C,C8-{C,,nB,C}/4D{8.,,G6G}4G8-{(6,GnB'C)}/'4D,G8-{8GFD}/",
    "notes": "| G3 s(3:2)  A3 s(3:2)  B3 s(3:2) | C4 q  C3 q  rest e  C3 e  B2 e  C3 e | D3 q  G2 e.  G2 s  G2 q  rest e  G3 s(3:2)  B3 s(3:2)  C4 s(3:2) | D4 q  G3 q  rest e  G3 e  F3 e  D3 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl princ",
    "pae": "'4B{6,B'CDE}4.F8E/{DF}{B''D}'4.F8E/{DF}{B''D}2F/gF{8E6DC}'2G4A/''gC{'8B6AG}4.F{8B''DF}/",
    "notes": "| Bb4 q  Bb3 s  C4 s  D4 s  Eb4 s  F4 q.  Eb4 e | D4 e  F4 e  Bb4 e  D5 e  F4 q.  Eb4 e | D4 e  F4 e  Bb4 e  D5 e  F5 h | F5 e(g)  Eb5 e  D5 s  C5 s  G4 h  A4 q | C5 e(g)  Bb4 e  A4 s  G4 s  F4 q.  Bb4 e  D5 e  F5 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org (=bc)",
    "pae": "8,C4'C8,B4'C{,C6DE}/{8,F,,F}{6,FGAnB}{8'C,CDB}/",
    "notes": "| C3 e  C4 q  B3 e  C4 q  C3 q  D3 s  E3 s | F3 e  F2 e  F3 s  G3 s  A3 s  B3 s  C4 e  C3 e  D3 e  B3 e |"
   }
  }
 },
 {
  "item": "CXFPZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "g''A{8GFG}/4A8AgG{8FED}/4G8G4A8A/{BGB}{'''DC''B}/4B8AgG{8GFG}/4A8A",
   "notes": "| A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e  G5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "fl 1",
    "pae": "q''6A{8GFG}/4A8Aq6G{8FED}/4G8G4A8A/{8BGB}{'''DC''B}/",
    "notes": "| A5 s(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 s(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "g''A{8GFG}/48AAgG{8FED}/48GGAA/{8BGB}{'''DC''B}/48BA",
    "notes": "| A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "''gA8{GFG}/4A8AgG{FED}/48GGAA/8{BGB}{'''DC''B}/4B8AgA{GFG}/4A8AgG{FED}/4G",
    "notes": "| A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e  A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "fag 1",
    "pae": "'q6C,{8BAB}/'4C8C,q6B{8AGF}/4B8B'4C8C/{8D,B'D}{FED}/4D8Cq6C{,8BAB}/'4C8C,q6B{8AGF}/",
    "notes": "| C4 s(g)  Bb3 e  A3 e  Bb3 e | C4 q  C4 e  Bb3 s(g)  A3 e  G3 e  F3 e | Bb3 q  Bb3 e  C4 q  C4 e | D4 e  Bb3 e  D4 e  F4 e  Eb4 e  D4 e | D4 q  C4 e  C4 s(g)  Bb3 e  A3 e  Bb3 e | C4 q  C4 e  Bb3 s(g)  A3 e  G3 e  F3 e |"
   }
  }
 },
 {
  "item": "TMXWX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "{''8CE}8-E{3EFED}8C-G/{3GAGF}8E-'''C{''BA8A}8-",
   "notes": "| C5 e  E5 e  rest e  E5 e  E5 32nd  F5 32nd  E5 32nd  D5 32nd  C5 e  rest e  G5 e | G5 32nd  A5 32nd  G5 32nd  F5 32nd  E5 e  rest e  C6 e  B5 e  A5 e  A5 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4C^'F''C^'F''8C^'F6-{''DC'BAG}/i/!{F3AB''6C'A}!f!{G3B''C6D'B}!f/{F3AB''6C'A}",
    "notes": "| [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | [C5 F4] q  [C5 F4] q  [C5 F4] e  rest s  D5 s  C5 s  Bb4 s  A4 s  G4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s  G4 s  Bb4 32nd  C5 32nd  D5 s  Bb4 s | F4 s  A4 32nd  Bb4 32nd  C5 s  A4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{''8CE}-E{3EFED}8C-G/{3GAGF}8E-'''C{''6BA8A}-{'''6C''A}/",
    "notes": "| C5 e  E5 e  rest e  E5 e  E5 32nd  F5 32nd  E5 32nd  D5 32nd  C5 e  rest e  G5 e | G5 32nd  A5 32nd  G5 32nd  F5 32nd  E5 e  rest e  C6 e  B5 s  A5 s  A5 e  rest e  C6 s  A5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "8'A/{8.''E6F}{8EDCE}-'A/{6GBA''C}{'B''DCE}8qE{DC}-'A/",
    "notes": "| A4 e | E5 e.  F#5 s  E5 e  D5 e  C#5 e  E5 e  rest e  A4 e | G#4 s  B4 s  A4 s  C#5 s  B4 s  D5 s  C#5 s  E5 s  E5 e(g)  D5 e  C#5 e  rest e  A4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''{D6E'G}8{FG}{B6''C'B}8{AtG}/8''{D6E'G}8{FG}6''{DEDE}8.{D6E}/",
    "notes": "| D5 e  E5 s  G4 s  F#4 e  G4 e  B4 e  C5 s  B4 s  A4 e  G4 e | D5 e  E5 s  G4 s  F#4 e  G4 e  D5 s  E5 s  D5 s  E5 s  D5 e.  E5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
