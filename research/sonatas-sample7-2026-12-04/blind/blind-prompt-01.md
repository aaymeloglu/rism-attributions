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
  "item": "MPHJN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "''q6A8{GFG}/4A8Aq6G8{FED}/4G8G4A8A",
   "notes": "| A5 s(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 s(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "g''A{8GFG}/48AAgG{8FED}/48GGAA/{8BGB}{'''DC''B}/48BA",
    "notes": "| A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "fl 1",
    "pae": "q''6A{8GFG}/4A8Aq6G{8FED}/4G8G4A8A/{8BGB}{'''DC''B}/",
    "notes": "| A5 s(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 s(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "fag 1",
    "pae": "'q6C,{8BAB}/'4C8C,q6B{8AGF}/4B8B'4C8C/{8D,B'D}{FED}/4D8Cq6C{,8BAB}/'4C8C,q6B{8AGF}/",
    "notes": "| C4 s(g)  Bb3 e  A3 e  Bb3 e | C4 q  C4 e  Bb3 s(g)  A3 e  G3 e  F3 e | Bb3 q  Bb3 e  C4 q  C4 e | D4 e  Bb3 e  D4 e  F4 e  Eb4 e  D4 e | D4 q  C4 e  C4 s(g)  Bb3 e  A3 e  Bb3 e | C4 q  C4 e  Bb3 s(g)  A3 e  G3 e  F3 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "6q''A8{GFG}/4A8A8qG8{FED}/48GGAA/8{BGB}{'''DC''B}/4B8A",
    "notes": "| A5 s(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e |"
   }
  }
 },
 {
  "item": "XQWQX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "4''F-E-/'F-E-/@c 4''A8-{6FG}{866AFG}{AFG}/{AFG}{8AB}{866ABA}{GAG}/{FDE}",
   "notes": "| F#5 q  rest q  E5 q  rest q | F#4 q  rest q  E4 q  rest q | A5 q  rest e  F#5 s  G5 s  A5 e  F#5 s  G5 s  A5 e  F#5 s  G5 s | A5 e  F#5 s  G5 s  A5 e  B5 e  A5 e  B5 s  A5 s  G5 e  A5 s  G5 s | F#5 e  D5 s  E5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "pf primo",
    "pae": "4.B{6''C'B}8A-F-/''8gC{8.'B6A8.B''6D}4G8F-/'4.B{''6C'B}8A-''F-/",
    "notes": "| Bb4 q.  C5 s  Bb4 s  A4 e  rest e  F4 e  rest e | C5 e(g)  Bb4 e.  A4 s  Bb4 e.  D5 s  G5 q  F5 e  rest e | Bb4 q.  C5 s  Bb4 s  A4 e  rest e  F5 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4F4-E4-/'F4-/E4-/''A8-{6FG}{8A6FG}{8A6FG}/",
    "notes": "| F#5 q  rest q  E5 q  rest q | F#4 q  rest q | E4 q  rest q | A5 q  rest e  F#5 s  G5 s  A5 e  F#5 s  G5 s  A5 e  F#5 s  G5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 2",
    "pae": "{'8A6.F3G}{8AB}{BA}''4G+/{8GFED}",
    "notes": "| A4 e  F#4 s.  G4 32nd  A4 e  B4 e  B4 e  A4 e  G5 q~ | G5 e  F#5 e  E5 e  D5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''{6.A3B}/{8.'''C6C}{8.C6D}{8C''B}-{6.G3A}/{8.B6B}{8.B6'''C}4''A8-",
    "notes": "| A5 s.  Bb5 32nd | C6 e.  C6 s  C6 e.  D6 s  C6 e  Bb5 e  rest e  G5 s.  A5 32nd | Bb5 e.  Bb5 s  Bb5 e.  C6 s  A5 q  rest e |"
   }
  }
 },
 {
  "item": "TQBPJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "{8''G3DCDE}{8D3DCDE}{8D3B'''C6D}4({6''B'''CDC''BA};6)/{8''G3DCDE}{8D3DCDE}{8D3B'''C6D}4({6''B'''CDC''BA};6)/{8G'G}6-",
   "notes": "| G5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  B5 32nd  C6 32nd  D6 s  B5 s(6:2)  C6 s(6:2)  D6 s(6:2)  C6 s(6:2)  B5 s(6:2)  A5 s(6:2) | G5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  B5 32nd  C6 32nd  D6 s  B5 s(6:2)  C6 s(6:2)  D6 s(6:2)  C6 s(6:2)  B5 s(6:2)  A5 s(6:2) | G5 e  G4 e  rest s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "8.688'AB''CC/{'AB}''CC/{8'BAB''C}/'A-4-/",
    "notes": "| A4 e.  Bb4 s  C5 e  C5 e | A4 e.  Bb4 s  C5 e  C5 e | Bb4 e  A4 e  Bb4 e  C5 e | A4 e  rest e  rest q |",
    "text": "Kyrie eleison Christe eleison Kyrie eleison"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "g''F{6EDEF}/{8G6FG}{8AA}/{G'''C}{''6GFGA}/{GFGA}{FEFG}/{8EC}",
    "notes": "| F5 e(g)  E5 s  D5 s  E5 s  F5 s | G5 e  F5 s  G5 s  A5 e  A5 e | G5 e  C6 e  G5 s  F5 s  G5 s  A5 s | G5 s  F5 s  G5 s  A5 s  F5 s  E5 s  F5 s  G5 s | E5 e  C5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/{8.E6D}q8E{D6C'B}{8A,A}{'6.A3B6''CC}/",
    "notes": "| C#5 s.  D5 32nd | E5 e.  D5 s  E5 e(g)  D5 e  C#5 s  B4 s  A4 e  A3 e  A4 s.  B4 32nd  C#5 s  C#5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8-''{DDD}/{3EF8.G}gB{8A6GA}/4B6{B'''CDE}/",
    "notes": "| rest e  D5 e  D5 e  D5 e | E5 32nd  F#5 32nd  G5 e.  B5 e(g)  A5 e  G5 s  A5 s | B5 q  B5 s  C6 s  D6 s  E6 s |"
   }
  }
 },
 {
  "item": "NDBQB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "i",
   "pae": "''8D{DEC}/4'B8B{B''C'A}/48GDGB/",
   "notes": "| D5 e  D5 e  E5 e  C5 e | B4 q  B4 e  B4 e  C5 e  A4 e | G4 q  D4 e  G4 q  B4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "''8D{DE}C/4'B8B{B''C}'A/4G8D4G8B/''4D8D{DE}C/'4B",
    "notes": "| D5 e  D5 e  E5 e  C5 e | B4 q  B4 e  B4 e  C5 e  A4 e | G4 q  D4 e  G4 q  B4 e | D5 q  D5 e  D5 e  E5 e  C5 e | B4 q |",
    "text": "[Ça n' se peut pas]"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "{8.''F6xE8F}4A8G/4D8E4.F/{8.A6xG8F}4xE8F/{8.nE6F8D}4.C/",
    "notes": "| F#5 e.  F5 s  F#5 e  A5 q  G5 e | D5 q  E5 e  F#5 q. | A5 e.  G#5 s  F#5 e  F5 q  F#5 e | E5 e.  F#5 s  D5 e  C#5 q. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "org",
    "pae": "''4.A+8A{8BG}/i/i/4F8D{8EDC}/4.D",
    "notes": "| A5 q.~  A5 e  B5 e  G5 e | A5 q.~  A5 e  B5 e  G5 e | A5 q.~  A5 e  B5 e  G5 e | F#5 q  D5 e  E5 e  D5 e  C#5 e | D5 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{8''BB}{B6'''C''A}/{8GG}{G6AF}/{6E'B''EG}gG{8F6ED}/{6E'B''CD}{EFGA}/{8BB}",
    "notes": "| Bb5 e  Bb5 e  Bb5 e  C6 s  Ab5 s | G5 e  G5 e  G5 e  Ab5 s  F5 s | Eb5 s  Bb4 s  Eb5 s  G5 s  G5 e(g)  F5 e  Eb5 s  D5 s | Eb5 s  Bb4 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  Ab5 s | Bb5 e  Bb5 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
