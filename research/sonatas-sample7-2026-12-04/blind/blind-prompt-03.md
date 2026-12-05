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
  "item": "VGRGW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "8-{''DDD}/{3EF8.G}{8.At3GA}/4B{6B'''CDE}/{8D6C''B}{8'''C6''BA}/{8GDDD}/",
   "notes": "| rest e  D5 e  D5 e  D5 e | E5 32nd  F#5 32nd  G5 e.  A5 e.  G5 32nd  A5 32nd | B5 q  B5 s  C6 s  D6 s  E6 s | D6 e  C6 s  B5 s  C6 e  B5 s  A5 s | G5 e  D5 e  D5 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "arp",
    "pae": "''4E{8.6GB}/'''4E4-'{6EFG}/{A3BAGA6B}{AA''C'A}/",
    "notes": "| Eb5 q  G5 e.  Bb5 s | Eb6 q  rest q  Eb4 s  F4 s  G4 s | Ab4 s  Bb4 32nd  Ab4 32nd  G4 32nd  Ab4 32nd  Bb4 s  Ab4 s  Ab4 s  C5 s  Ab4 s |"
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
    "clef": "F-4",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "B solo",
    "pae": "=4//4,BB/8B{6AG}8FG/4F-/",
    "notes": "| rest x4 bars | B3 q  B3 q | B3 e  A3 s  G3 s  F#3 e  G3 e | F#3 q  rest q |",
    "text": "Grader Sinn Bescheidenheit"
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
  "item": "SNDXR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c/",
   "voice": "org",
   "pae": "{6''DE8F}8.6-F-F-F/-{'B''CDEFGE}/6D",
   "notes": "| D5 s  Eb5 s  F5 e  rest e.  F5 s  rest e.  F5 s  rest e.  F5 s | rest e.  Bb4 s  C5 e.  D5 s  Eb5 e.  F5 s  G5 e.  Eb5 s | D5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "fl 2",
    "pae": "{8'G6AB}{''CDEF}8G4D8'B/{6''C'G8''EEE}",
    "notes": "| G4 e  A4 s  B4 s  C5 s  D5 s  E5 s  F#5 s  G5 e  D5 q  B4 e | C5 s  G4 s  E5 e  E5 e  E5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "cemb",
    "pae": "{6''DE8F}8.6-F-F-F/-{'B''CD}{EFGE}/{6DE8F}",
    "notes": "| D5 s  Eb5 s  F5 e  rest e.  F5 s  rest e.  F5 s  rest e.  F5 s | rest e.  Bb4 s  C5 e.  D5 s  Eb5 e.  F5 s  G5 e.  Eb5 s | D5 s  Eb5 s  F5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl 2",
    "pae": "4-8-'G{8.C6D8.E6F}/4.G8G4.A8A/4G8-E4.F6-F/",
    "notes": "| rest q  rest e  G4 e  C4 e.  D4 s  E4 e.  F4 s | G4 q.  G4 e  A4 q.  A4 e | G4 q  rest e  E4 e  F4 q.  rest s  F4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "ob 1",
    "pae": "{8'DEFG}/4AA''DD/EE2F/qq6EFr4E{8DC}2D/",
    "notes": "| D4 e  E4 e  F4 e  G4 e | A4 q  A4 q  D5 q  D5 q | E5 q  E5 q  F5 h | E5 s(g)  F5 s(g)  E5 q  D5 e  C5 e  D5 h |"
   }
  }
 },
 {
  "item": "JGRVL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "vl",
   "pae": "'4B/{(''8FED)}4D(8-{EF})({8GAB})/({8AGF})4F",
   "notes": "| Bb4 q | F5 e(3:2)  Eb5 e(3:2)  D5 e(3:2)  D5 q  rest e(3:2)  Eb5 e(3:2)  F5 e(3:2)  G5 e(3:2)  A5 e(3:2)  Bb5 e(3:2) | A5 e(3:2)  G5 e(3:2)  F5 e(3:2)  F5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "4'B/({8''FED})4D4(8-{EF};3)({8GAB})/({8AGF})4F-({8FDF})/4E({8FCF})4D({8FD'B})/4AB",
    "notes": "| Bb4 q | F5 e(3:2)  Eb5 e(3:2)  D5 e(3:2)  D5 q  rest e(3:2)  Eb5 e(3:2)  F5 e(3:2)  G5 e(3:2)  A5 e(3:2)  Bb5 e(3:2) | A5 e(3:2)  G5 e(3:2)  F5 e(3:2)  F5 q  rest q  F5 e(3:2)  D5 e(3:2)  F5 e(3:2) | Eb5 q  F5 e(3:2)  C5 e(3:2)  F5 e(3:2)  D5 q  F5 e(3:2)  D5 e(3:2)  Bb4 e(3:2) | A4 q  Bb4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "3-{'AB''C}/6.3{DDCC}{'BBAA}{BBAA}{GGFF}/{GGFF}{EEDD}{8A,A}4-/",
    "notes": "| rest 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 s.  D5 32nd  C#5 s.  C#5 32nd  B4 s.  B4 32nd  A4 s.  A4 32nd  B4 s.  B4 32nd  A4 s.  A4 32nd  G4 s.  G4 32nd  F#4 s.  F#4 32nd | G4 s.  G4 32nd  F#4 s.  F#4 32nd  E4 s.  E4 32nd  D4 s.  D4 32nd  A4 e  A3 e  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org (clav)",
    "pae": "''C-8-{CDE}/4F-8-{FED}/4C-8-{EFG}/4A-8-{AGF}/4E-2-/",
    "notes": "| C5 q  rest q  rest e  C5 e  D5 e  E5 e | F5 q  rest q  rest e  F5 e  E5 e  D5 e | C5 q  rest q  rest e  E5 e  F5 e  G5 e | A5 q  rest q  rest e  A5 e  G5 e  F5 e | E5 q  rest q  rest h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "'4B/{''8(FED)}4D+8{(DEF)}{(GAB)}/{(AGF)}4Ft-{(8FDF)}/4Et{(8FCF)}4Dt",
    "notes": "| Bb4 q | F5 e(3:2)  Eb5 e(3:2)  D5 e(3:2)  D5 q~  D5 e(3:2)  Eb5 e(3:2)  F5 e(3:2)  G5 e(3:2)  A5 e(3:2)  Bb5 e(3:2) | A5 e(3:2)  G5 e(3:2)  F5 e(3:2)  F5 q  rest q  F5 e(3:2)  D5 e(3:2)  F5 e(3:2) | Eb5 q  F5 e(3:2)  C5 e(3:2)  F5 e(3:2)  D5 q |"
   }
  }
 },
 {
  "item": "HFXRC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/8",
   "voice": "vl 1",
   "pae": "{8'B6B''CDE}/{8DB'''D}/{8'B6B''CDE}/{8DC'B}/{8'B6B''CDE}/{8DB'''D}/{8'B6B''CDE}/{8DC'B}/",
   "notes": "| B4 e  B4 s  C5 s  D5 s  E5 s | D5 e  B5 e  D6 e | B4 e  B4 s  C5 s  D5 s  E5 s | D5 e  C5 e  B4 e | B4 e  B4 s  C5 s  D5 s  E5 s | D5 e  B5 e  D6 e | B4 e  B4 s  C5 s  D5 s  E5 s | D5 e  C5 e  B4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "8''E4E/{3ED}gD4C6C/{3DE6F}{8C'B}/8''Cq8'B4A/",
    "notes": "| E5 e  E5 q | E5 32nd  D5 32nd  D5 e(g)  C#5 q  C#5 s | D5 32nd  E5 32nd  F#5 s  C#5 e  B4 e | C#5 e  B4 e(g)  A4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "'8{G''6C'B''CD}/{8ED}-/{FE}-/4Dqq{3EDCD}r{6EC}/{8ED}6-",
    "notes": "| G4 e  C5 s  B4 s  C5 s  D5 s | E5 e  D5 e  rest e | F5 e  E5 e  rest e | D5 q  E5 32nd(g)  D5 32nd(g)  C5 32nd(g)  D5 32nd(g)  E5 s  C5 s | E5 e  D5 e  rest s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/8",
    "voice": "V",
    "pae": "''8E'B''C/'4B8A/4G8F/EEF/6GF{EFGA}/{BAB''xCxD'B}/''4.E/4.xD/",
    "notes": "| E5 e  B4 e  C5 e | B4 q  A4 e | G4 q  F#4 e | E4 e  E4 e  F#4 e | G4 s  F#4 s  E4 s  F#4 s  G4 s  A4 s | B4 s  A4 s  B4 s  C#5 s  D#5 s  B4 s | E5 q. | D#5 q. |",
    "text": "Le rossignol qui fait l'amour"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "'{8B6B''CDE}/8{DB'''D}/'{8B6B''CDE}/8{DC'B}/",
    "notes": "| B4 e  B4 s  C5 s  D5 s  E5 s | D5 e  B5 e  D6 e | B4 e  B4 s  C5 s  D5 s  E5 s | D5 e  C5 e  B4 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
