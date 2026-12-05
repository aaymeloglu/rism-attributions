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
  "item": "GQMDS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl",
   "pae": "{6''EAG}/{8''AE}{6''E3FG6AG}{8''A'A}{8'A6''AE}",
   "notes": "| E5 s  A5 s  G#5 s | A5 e  E5 e  E5 s  F#5 32nd  G#5 32nd  A5 s  G#5 s  A5 e  A4 e  A4 e  A5 s  E5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org (clav)",
    "pae": "''C-8-{CDE}/4F-8-{FED}/4C-8-{EFG}/4A-8-{AGF}/4E-2-/",
    "notes": "| C5 q  rest q  rest e  C5 e  D5 e  E5 e | F5 q  rest q  rest e  F5 e  E5 e  D5 e | C5 q  rest q  rest e  E5 e  F5 e  G5 e | A5 q  rest q  rest e  A5 e  G5 e  F5 e | E5 q  rest q  rest h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "cl 1",
    "pae": "=2/2-2'E/EE/4,B'C2D/4ED2C/1,B+/4B-",
    "notes": "| rest x2 bars | rest h  Eb4 h | Eb4 h  Eb4 h | Bb3 q  C4 q  D4 h | Eb4 q  D4 q  C4 h | Bb3 w~ | Bb3 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4'''C''B8{'''C''GAE}/{FDG'G}{''C'GAE}/{FDG,G}6{'C''GGG}{GGGG}/",
    "notes": "| C6 q  B5 q  C6 e  G5 e  A5 e  E5 e | F5 e  D5 e  G5 e  G4 e  C5 e  G4 e  A4 e  E4 e | F4 e  D4 e  G4 e  G3 e  C4 s  G5 s  G5 s  G5 s  G5 s  G5 s  G5 s  G5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl",
    "pae": "6''{EAG}/8{AE}6{E3FG6AG}8{A'A}{A6''AF}/{CDFD}{CDED}{C'B8A}{''E'A}/",
    "notes": "| E5 s  A5 s  G#5 s | A5 e  E5 e  E5 s  F#5 32nd  G#5 32nd  A5 s  G#5 s  A5 e  A4 e  A4 e  A5 s  F#5 s | C#5 s  D5 s  F#5 s  D5 s  C#5 s  D5 s  E5 s  D5 s  C#5 s  B4 s  A4 e  E5 e  A4 e |"
   }
  }
 },
 {
  "item": "BHZDB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "{'6GAB''C}{DEFG}/{DEFG}{AB'''CD}/{C''BAG}{FEDxC}/{8DDD}-://:{6D'''C''BA}{GFBA}/{GFGA}{B'''C8D}/",
   "notes": "| G4 s  A4 s  B4 s  C5 s  D5 s  E5 s  F#5 s  G5 s | D5 s  E5 s  F#5 s  G5 s  A5 s  B5 s  C6 s  D6 s | C6 s  B5 s  A5 s  G5 s  F#5 s  E5 s  D5 s  C#5 s | D5 e  D5 e  D5 e  rest e | D5 s  C6 s  B5 s  A5 s  G5 s  F#5 s  B5 s  A5 s | G5 s  F#5 s  G5 s  A5 s  B5 s  C6 s  D6 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "4''D'''D''D{8'DE}/F-{FG}A-''D-/2C",
    "notes": "| D5 q  D6 q  D5 q  D4 e  E4 e | F#4 e  rest e  F#4 e  G4 e  A4 e  rest e  D5 e  rest e | C#5 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": ",6A3B'C/4D8-6DE4F8-6FG/4A--6GFED/8C-D-E-F-/4G",
    "notes": "| A3 s  B3 32nd  C#4 32nd | D4 q  rest e  D4 s  E4 s  F#4 q  rest e  F#4 s  G4 s | A4 q  rest q  rest q  G4 s  F#4 s  E4 s  D4 s | C#4 e  rest e  D4 e  rest e  E4 e  rest e  F#4 e  rest e | G4 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''Ct4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}6-'{G''CE}/8{D'D}{EF}/",
    "notes": "| C5 q  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s  G4 s  C5 s  E5 s | D5 e  D4 e  E4 e  F4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'E,B'CD}{EFGA}{BAGF}{GFED}/{E,B'CD}{EFGA}{BAGF}{GFED}/",
    "notes": "| Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s | Eb4 s  Bb3 s  C4 s  D4 s  Eb4 s  F4 s  G4 s  Ab4 s  Bb4 s  Ab4 s  G4 s  F4 s  G4 s  F4 s  Eb4 s  D4 s |"
   }
  }
 },
 {
  "item": "DTWDP",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "8'A/{6''DCDE}{8DE}{6FEFG}{8FG}/{A6GA}{8B6AG}{8A6GA}{8B6AG}/",
   "notes": "| A4 e | D5 s  C#5 s  D5 s  E5 s  D5 e  E5 e  F#5 s  E5 s  F#5 s  G5 s  F#5 e  G5 e | A5 e  G5 s  A5 s  B5 e  A5 s  G5 s  A5 e  G5 s  A5 s  B5 e  A5 s  G5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "(6{8AB''C})(6{8'B''CD})(6{8C'BA})''4E+/(6{8EFxG})(6{8FGA})(6{8GFE})4A+/(6{8ABA})(6{8xGAF})(6{8xExDC})4F+/",
    "notes": "| A4 e(3:2)  B4 e(3:2)  C#5 e(3:2)  B4 e(3:2)  C#5 e(3:2)  D5 e(3:2)  C#5 e(3:2)  B4 e(3:2)  A4 e(3:2)  E5 q~ | E5 e(3:2)  F#5 e(3:2)  G#5 e(3:2)  F#5 e(3:2)  G#5 e(3:2)  A5 e(3:2)  G#5 e(3:2)  F#5 e(3:2)  E5 e(3:2)  A5 q~ | A5 e(3:2)  B5 e(3:2)  A5 e(3:2)  G#5 e(3:2)  A5 e(3:2)  F#5 e(3:2)  F5 e(3:2)  D#5 e(3:2)  C#5 e(3:2)  F#5 q~ |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{''8.C'3BA}{8GA}{8.A3GA}{8G''6.C3C}/{8C'6B''C}q8E4({6DC'BAGF};6)4F{8E''6.C3C}/",
    "notes": "| C5 e.  B4 32nd  A4 32nd  G4 e  A4 e  A4 e.  G4 32nd  A4 32nd  G4 e  C5 s.  C5 32nd | C5 e  B4 s  C5 s  E5 e(g)  D5 s(6:2)  C5 s(6:2)  B4 s(6:2)  A4 s(6:2)  G4 s(6:2)  F4 s(6:2)  F4 q  E4 e  C5 s.  C5 32nd |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'8A/{''6DCDE}{8DE}{6FEFG}{8FG}/{A6GA}{8B6AG}{8A6GA}{8B6AG}/{8A6GF}{8GF}{FE}",
    "notes": "| A4 e | D5 s  C#5 s  D5 s  E5 s  D5 e  E5 e  F#5 s  E5 s  F#5 s  G5 s  F#5 e  G5 e | A5 e  G5 s  A5 s  B5 e  A5 s  G5 s  A5 e  G5 s  A5 s  B5 e  A5 s  G5 s | A5 e  G5 s  F#5 s  G5 e  F#5 e  F#5 e  E5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4-'gE{6DCDE}{8DE}4F/8-{''6DC}q8E{D6CD}{8FD}q8E4D/",
    "notes": "| rest q  E4 e(g)  D4 s  C#4 s  D4 s  E4 s  D4 e  E4 e  F#4 q | rest e  D5 s  C#5 s  E5 e(g)  D5 e  C#5 s  D5 s  F#5 e  D5 e  E5 e(g)  D5 q |"
   }
  }
 },
 {
  "item": "FZQZR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "G{8''EC}/{C'nB}4-/G{8''FD}/{DC}4-/'G{8''GF}/{EG}-C/D-'nB-/4''C-/",
   "notes": "| G4 q  Eb5 e  C5 e | C5 e  B4 e  rest q | G4 q  F5 e  D5 e | D5 e  C5 e  rest q | G4 q  G5 e  F5 e | Eb5 e  G5 e  rest e  C5 e | D5 e  rest e  B4 e  rest e | C5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "4.''C{6AF}/4F8nE-/4.C{6BG}/4G8A6-",
    "notes": "| C5 q.  Ab5 s  F5 s | F5 q  E5 e  rest e | C5 q.  Bb5 s  G5 s | G5 q  Ab5 e  rest s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "''4.C{6AF}/4F8nE-/4.C{6BG}/",
    "notes": "| C5 q.  Ab5 s  F5 s | F5 q  E5 e  rest e | C5 q.  Bb5 s  G5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''4.C{6AF}/4F8nE-/4.C{6BG}/4G8A6-C/",
    "notes": "| C5 q.  Ab5 s  F5 s | F5 q  E5 e  rest e | C5 q.  Bb5 s  G5 s | G5 q  Ab5 e  rest s  C5 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''4.C{6AF}/4F8nE-/4.C{6BG}/",
    "notes": "| C5 q.  Ab5 s  F5 s | F5 q  E5 e  rest e | C5 q.  Bb5 s  G5 s |"
   }
  }
 },
 {
  "item": "MDPXZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "vl",
   "pae": "''4E8{CDEF}/q6E8{D6CD}4C-/'2.A/4FE-/1-",
   "notes": "| E5 q  C5 e  D5 e  E5 e  F5 e | E5 s(g)  D5 e  C5 s  D5 s  C5 q  rest q | A4 h. | F4 q  E4 q  rest q | rest w |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "''E{8CDEF}/8qE{8D6CD}4C-/'2.A/4FE-/",
    "notes": "| E5 q  C5 e  D5 e  E5 e  F5 e | E5 e(g)  D5 e  C5 s  D5 s  C5 q  rest q | A4 h. | F4 q  E4 q  rest q |"
   },
   "B": {
    "clef": "C-3",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "A",
    "pae": "'1F2D1C2.F4E2CDE2.F4EDC2.D4C,A",
    "notes": "| F4 w  D4 h  C4 w  F4 h.  E4 q  C4 h  D4 h  E4 h  F4 h.  E4 q  D4 q  C4 q  D4 h.  C4 q  A3 q |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "6{,BABA}{B'CD,B}{'CDEC}/{xCDED}{DEFE}{EDnC,B}/",
    "notes": "| Bb3 s  A3 s  Bb3 s  A3 s  Bb3 s  C4 s  D4 s  Bb3 s  C4 s  D4 s  Eb4 s  C4 s | Db4 s  D4 s  Eb4 s  D4 s  D4 s  Eb4 s  F4 s  Eb4 s  Eb4 s  D4 s  C4 s  Bb3 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "qq6''DEFr8G-D-'B-/4G--/{6AB''C'B}{AB''C'B}q''D{8C6'BA}/{8GG}G-",
    "notes": "| D5 s(g)  E5 s(g)  F#5 s(g)  G5 e  rest e  D5 e  rest e  B4 e  rest e | G4 q  rest q  rest q | A4 s  B4 s  C5 s  B4 s  A4 s  B4 s  C5 s  B4 s  D5 s(g)  C5 e  B4 s  A4 s | G4 e  G4 e  G4 e  rest e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
