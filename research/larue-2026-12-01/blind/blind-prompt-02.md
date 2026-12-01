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
  "item": "WNBPD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "4.'A{6(B''CD)}4E{8.'E6nG}/4.F{6(AB''C)}4D{8.'D6F}/4E",
   "notes": "| A4 q.  B4 s(3:2)  C#5 s(3:2)  D5 s(3:2)  E5 q  E4 e.  G4 s | F#4 q.  A4 s(3:2)  B4 s(3:2)  C#5 s(3:2)  D5 q  D4 e.  F#4 s | E4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 2",
    "pae": "''4F6{AGFE}4D'A/{8F6DE}{8FG}{A,A}-'A/''6{D'AAA}{AAAA}",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A4 e | D5 s  A4 s  A4 s  A4 s  A4 s  A4 s  A4 s  A4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "'4.A{6B''CD}4E{'8.E6nG}/4.F{6AB''C}4D{'8.D6F}/",
    "notes": "| A4 q.  B4 s  C#5 s  D5 s  E5 q  E4 e.  G4 s | F#4 q.  A4 s  B4 s  C#5 s  D5 q  D4 e.  F#4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4F{6AGFE}4D'A/{'8F6DE}{8FG}{A,A}8-8A/",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A3 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "4.'A{6(B''CD)}4E{8.'E6nG}/4.F{6(AB''C)}4D{8.'D6F}/4E",
    "notes": "| A4 q.  B4 s(3:2)  C#5 s(3:2)  D5 s(3:2)  E5 q  E4 e.  G4 s | F#4 q.  A4 s(3:2)  B4 s(3:2)  C#5 s(3:2)  D5 q  D4 e.  F#4 s | E4 q |"
   }
  }
 },
 {
  "item": "XBSVW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "866{'AA''C}{'AA''C}{'AA''C}{'AA''C}/{'8A''A}qB{A6GF}{8ED}4C/",
   "notes": "| A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s | A4 e  A5 e  B5 e(g)  A5 e  G#5 s  F#5 s  E5 e  D5 e  C#5 q |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "8{,FAFA}{FAFA}/i/{EGEG}{EGEG}/{FAFA}",
    "notes": "| F3 e  A3 e  F3 e  A3 e  F3 e  A3 e  F3 e  A3 e | F3 e  A3 e  F3 e  A3 e  F3 e  A3 e  F3 e  A3 e | E3 e  G3 e  E3 e  G3 e  E3 e  G3 e  E3 e  G3 e | F3 e  A3 e  F3 e  A3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8{''GBGB}{GBGB}/{GBGB}{GBGB}/{FAFA}{FAFA}/",
    "notes": "| G5 e  B5 e  G5 e  B5 e  G5 e  B5 e  G5 e  B5 e | G5 e  B5 e  G5 e  B5 e  G5 e  B5 e  G5 e  B5 e | F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e  F#5 e  A5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "!{'8A6A''C}!fff/{'8A''A}{A6GF}{8ED}4C/!{'8A6A''C}!fff/{'8A''E}{E6FD}{8C'B}4A/A8E",
    "notes": "| A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s | A4 e  A5 e  A5 e  G#5 s  F#5 s  E5 e  D5 e  C#5 q | A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s  A4 e  A4 s  C#5 s | A4 e  E5 e  E5 e  F#5 s  D5 s  C#5 e  B4 e  A4 q | A4 q  E4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "'8{DFDF}{DFDF}/i/i/{CECE}{CECE}/{DFDF}{DFDF}/",
    "notes": "| D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e | D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e | D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e | C#4 e  E4 e  C#4 e  E4 e  C#4 e  E4 e  C#4 e  E4 e | D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e  D4 e  F#4 e |"
   }
  }
 },
 {
  "item": "XMLHT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''4AAAA/{8A'DFA}''{D6EF}{GAB'''C}/4D''AFD/EEEE/",
   "notes": "| A5 q  A5 q  A5 q  A5 q | A5 e  D4 e  F#4 e  A4 e  D5 e  E5 s  F#5 s  G5 s  A5 s  B5 s  C#6 s | D6 q  A5 q  F#5 q  D5 q | E5 q  E5 q  E5 q  E5 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{6'D3EFGAB''C}/4D{8.6DD}4DD/D'AF{6DEFG}/4A8.6{AA}4A''D/'A8.6{,AA}4A''E/",
    "notes": "| D4 s  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q  D5 q | A4 q  A3 e.  A3 s  A3 q  E5 q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "5-{'DEFGAB''C}/{8D6DD}{8DD}{D'A}{FD}/{A6AA}{8A''D}'4.At",
    "notes": "| rest 64th  D4 64th  E4 64th  F#4 64th  G4 64th  A4 64th  B4 64th  C#5 64th | D5 e  D5 s  D5 s  D5 e  D5 e  D5 e  A4 e  F#4 e  D4 e | A4 e  A4 s  A4 s  A4 e  D5 e  A4 q. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''AAAA/{8A'DFA}{''D6EF}{GAB'''C}/",
    "notes": "| A5 q  A5 q  A5 q  A5 q | A5 e  D4 e  F#4 e  A4 e  D5 e  E5 s  F#5 s  G5 s  A5 s  B5 s  C#6 s |"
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
  "item": "XTXWB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2",
   "voice": "dessus 1",
   "pae": "''4C'A''4.E8E/2.E8-E/4.A8A4.A8B/2xG",
   "notes": "| C5 q  A4 q  E5 q.  E5 e | E5 h.  rest e  E5 e | A5 q.  A5 e  A5 q.  B5 e | G#5 h |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "xF",
    "time_signature": "2",
    "voice": "V",
    "pae": "4,DD/GAB4.8'C,A/4'D,B4.8GG/4F8FG4.8EA/4FD/",
    "notes": "| D3 q  D3 q | G3 q  A3 q  B3 q  C4 q.  A3 e | D4 q  B3 q  G3 q.  G3 e | F#3 q  F#3 e  G3 e  E3 q.  A3 e | F#3 q  D3 q |",
    "text": "Quoi qu'un juste dépit m'inspire"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2",
    "voice": "V",
    "pae": "''2D'A/F4D8DE/4FFFD/2A4AA/''DDD",
    "notes": "| D5 h  A4 h | F4 h  D4 q  D4 e  E4 e | F4 q  F4 q  F4 q  D4 q | A4 h  A4 q  A4 q | D5 q  D5 q  D5 q |",
    "text": "Quand l'orage sur l'onde exerce sa rage"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "A (Bariton)",
    "pae": "4G/D8EF/4E8CG/2G/4G8-G/''4.C8C/4C8DC/'4nB-/",
    "notes": "| G4 q | D4 q  Eb4 e  F4 e | Eb4 q  C4 e  G4 e | G4 h | G4 q  rest e  G4 e | C5 q.  C5 e | C5 q  D5 e  C5 e | B4 q  rest q |",
    "text": "Wohl waren es Tage der Sonne"
   },
   "D": {
    "clef": "G-1",
    "key_signature": "n",
    "time_signature": "2",
    "voice": "dessus 1",
    "pae": "4-8-{''6CC}4CE/'2A''4.A8A/4.A8G4G{8FE}/4.F{6FF}4FA/4.D8D4.G8G/4.G8E4.E8F/4.D'8B''4E",
    "notes": "| rest q  rest e  C5 s  C5 s  C5 q  E5 q | A4 h  A5 q.  A5 e | A5 q.  G5 e  G5 q  F5 e  E5 e | F5 q.  F5 s  F5 s  F5 q  A5 q | D5 q.  D5 e  G5 q.  G5 e | G5 q.  E5 e  E5 q.  F5 e | D5 q.  B4 e  E5 q |"
   }
  }
 },
 {
  "item": "NDNDQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "ob",
   "pae": "4''CC8-'E/{FGAB''CD}/4EC8-'G/{AB''CDEF}/4GC{6AGxFG}/",
   "notes": "| C5 q  C5 q  rest e  E4 e | F4 e  G4 e  A4 e  B4 e  C5 e  D5 e | E5 q  C5 q  rest e  G4 e | A4 e  B4 e  C5 e  D5 e  E5 e  F5 e | G5 q  C5 q  A5 s  G5 s  F#5 s  G5 s |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "''4C8DE{6F3GA}6F/4D8-D{6FD}{FD}/{8.C'6A}''4C-/",
    "notes": "| C5 q  D5 e  E5 e  F5 s  G5 32nd  A5 32nd  F5 s | D5 q  rest e  D5 e  F5 s  D5 s  F5 s  D5 s | C5 e.  A4 s  C5 q  rest q |",
    "text": "Ah non lasciarmi bell'idol mio"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/2",
    "voice": "vl 1",
    "pae": "6'B^D/4B^D8-6(-)''F4F8-6(-)B^'B/4''B^'B-2(-)/(-)qq3''DEFGAB'''Cr{8D6-''B}{8F6-D}/4E-2-/",
    "notes": "| [Bb4 D4] s | [Bb4 D4] q  rest e  rest s  F5 s  F5 q  rest e  rest s  [Bb5 Bb4] s | [Bb5 Bb4] q  rest q  rest h | rest h  D5 32nd(g)  Eb5 32nd(g)  F5 32nd(g)  G5 32nd(g)  A5 32nd(g)  Bb5 32nd(g)  C6 32nd(g)  D6 e  rest s  Bb5 s  F5 e  rest s  D5 s | Eb5 q  rest q  rest h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "8'-{FGAB''C}/D4DD8D+/{D6FE}{8FFFF}/{8.6FE}4E-/",
    "notes": "| rest e  F#4 e  G4 e  A4 e  B4 e  C#5 e | D5 e  D5 q  D5 q  D5 e~ | D5 e  F#5 s  E5 s  F#5 e  F#5 e  F#5 e  F#5 e | F#5 e.  E5 s  E5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "4.'D6{EF}{GAB''C}/8{D6-3DE}8{F6-3FG}8A-/8-'{AxGAFD}/{CE}4.,A8xA/",
    "notes": "| D4 q.  E4 s  F#4 s  G4 s  A4 s  B4 s  C#5 s | D5 e  rest s  D5 32nd  E5 32nd  F#5 e  rest s  F#5 32nd  G5 32nd  A5 e  rest e | rest e  A4 e  G#4 e  A4 e  F#4 e  D4 e | C#4 e  E4 e  A3 q.  A#3 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
