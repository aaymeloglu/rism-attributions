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
  "item": "SXKKQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/8",
   "voice": "cor 1",
   "pae": "8'A/{''D'A''D}/{FDF}/4.A/G/{8FGF}/{EtDE}/4.D+/4D8-/",
   "notes": "| A4 e | D5 e  A4 e  D5 e | F#5 e  D5 e  F#5 e | A5 q. | G5 q. | F#5 e  G5 e  F#5 e | E5 e  D5 e  E5 e | D5 q.~ | D5 q  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "S solo",
    "pae": "=15/8--'G/''C'G''C/ECE/G6{FE}{FD}/8E6{DC}",
    "notes": "| rest x15 bars | rest e  rest e  G4 e | C5 e  G4 e  C5 e | E5 e  C5 e  E5 e | G5 e  F5 s  E5 s  F5 s  D5 s | E5 e  D5 s  C5 s |",
    "text": "Nur tapfer gestritten nur mutig gelitten"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "2D4.8DD/4D--8''A-/B-A-'''D-C-/",
    "notes": "| D4 h  D4 q.  D4 e | D4 q  rest q  rest q  A5 e  rest e | B5 e  rest e  A5 e  rest e  D6 e  rest e  C#6 e  rest e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{6'D3EFGAB''C}/4D{8.6DD}4DD/D'AF{6DEFG}/4A8.6{AA}4A''D/'A8.6{,AA}4A''E/",
    "notes": "| D4 s  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q  D5 q | A4 q  A3 e.  A3 s  A3 q  E5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "S 1",
    "pae": "=3/4-8-4-'8F/BFB''D'B''D/2.F+/4.F+4F8E/4D",
    "notes": "| rest x3 bars | rest q  rest e  rest q  F4 e | Bb4 e  F4 e  Bb4 e  D5 e  Bb4 e  D5 e | F5 h.~ | F5 q.~  F5 q  Eb5 e | D5 q |",
    "text": "Wie ist doch die Erde so schön"
   }
  }
 },
 {
  "item": "LDKWV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl 2",
   "pae": "{8''CACA}{CACA}/{CACA}{CACA}/{'B''G'B''G}{'B''G'B''G}/",
   "notes": "| C#5 e  A5 e  C#5 e  A5 e  C#5 e  A5 e  C#5 e  A5 e | C#5 e  A5 e  C#5 e  A5 e  C#5 e  A5 e  C#5 e  A5 e | B4 e  G#5 e  B4 e  G#5 e  B4 e  G#5 e  B4 e  G#5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8''C6CC}{3F6.C}{3A6.C}{3D6.C}4D8D/{3FE6DDD}{BDDD}8D4C8D/",
    "notes": "| C5 e  C5 s  C5 s  F5 32nd  C5 s.  Ab5 32nd  C5 s.  Db5 32nd  C5 s.  Db5 q  Db5 e | F5 32nd  Eb5 32nd  Db5 s  Db5 s  Db5 s  Bb5 s  Db5 s  Db5 s  Db5 s  Db5 e  C5 q  Db5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "=6/2-4''EG/E8{DC}4D'B/''C'BAG/A''C'B''G/'B''G'A''xF/2G'G/",
    "notes": "| rest x6 bars | rest h  E5 q  G5 q | E5 q  D5 e  C5 e  D5 q  B4 q | C5 q  B4 q  A4 q  G4 q | A4 q  C5 q  B4 q  G5 q | B4 q  G5 q  A4 q  F#5 q | G5 h  G4 h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 2",
    "pae": "8G/''{6CC'GG}{''6CC'GG}{''6CC'GG}{''6CC'GG}/6{''EECC}6{''EECC}{GEEE}{GEEE}/{E'''C''E'''C}{''E'''C''E'''C}{''E'''C''E'''C}{''E'''C''E'''C}/{''E'''C''E'''C}{''E'''C''E'''C}{''DBDB}{''DBDB}/6C",
    "notes": "| G4 e | C5 s  C5 s  G4 s  G4 s  C5 s  C5 s  G4 s  G4 s  C5 s  C5 s  G4 s  G4 s  C5 s  C5 s  G4 s  G4 s | E5 s  E5 s  C5 s  C5 s  E5 s  E5 s  C5 s  C5 s  G5 s  E5 s  E5 s  E5 s  G5 s  E5 s  E5 s  E5 s | E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s | E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  D5 s  B5 s  D5 s  B5 s  D5 s  B5 s  D5 s  B5 s | C5 s |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "pf",
    "pae": "'{8.B6G}/8E4E8E+{6EEGE}{BG''E'G}/8F4F8F+{6FFAF}{''C'A''FE}/4E",
    "notes": "| Bb4 e.  G4 s | Eb4 e  Eb4 q  Eb4 e~  Eb4 s  Eb4 s  G4 s  Eb4 s  Bb4 s  G4 s  Eb5 s  G4 s | F4 e  F4 q  F4 e~  F4 s  F4 s  Ab4 s  F4 s  C5 s  Ab4 s  F5 s  Eb5 s | Eb5 q |"
   }
  }
 },
 {
  "item": "ZPCXZ",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "S",
   "pae": "=6/8''E6.3'AG8A''FqE(6{DCD})4C8C/",
   "notes": "| rest x6 bars | E5 e  A4 s.  G#4 32nd  A4 e  F#5 e  E5 e(g)  D5 s(3:2)  C#5 s(3:2)  D5 s(3:2)  C#5 q  C#5 e |",
   "text": "Pensa a serbarmi o cara"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8'G/{''CDEF}4D8-G/{C6'B''C}{8DC}4'B6-",
    "notes": "| G4 e | C5 e  D5 e  E5 e  F5 e  D5 q  rest e  G5 e | C5 e  B4 s  C5 s  D5 e  C5 e  B4 q  rest s |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "pf",
    "pae": "{3,,EDED}{3,,EDED}{3,,EDED}{3,,EDED}8E-4-/{3,,EDED}{3,,EDED}{3,,EDED}{3,,EDED}8E-4-/",
    "notes": "| E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 e  rest e  rest q | E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 32nd  D#2 32nd  E2 e  rest e  rest q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "S",
    "pae": "=6/''8E6.3'AG8A''F(6{6DCD})4C8C/8Fq6E8Dq6C'8B8A{6GF}8E4-/",
    "notes": "| rest x6 bars | E5 e  A4 s.  G#4 32nd  A4 e  F#5 e  D5 s(3:2)  C#5 s(3:2)  D5 s(3:2)  C#5 q  C#5 e | F#5 e  E5 s(g)  D5 e  C#5 s(g)  B4 e  A4 e  G#4 s  F#4 s  E4 e  rest q |",
    "text": "Pensa a serbarmi o cara"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4F^'A^D!g''E{8D6CD}!f{8F^'A^D''A}/4F^'A^D!g''E{8D6CD}!f{8G^'B^D''B}/4G^'B^D!g''E{8D6CD}!f{8G^'B^D''B}/4F^'A",
    "notes": "| [F#5 A4 D4] q  E5 e(g)  D5 e  C#5 s  D5 s  E5 e(g)  D5 e  C#5 s  D5 s  [F#5 A4 D4] e  A5 e | [F#5 A4 D4] q  E5 e(g)  D5 e  C#5 s  D5 s  E5 e(g)  D5 e  C#5 s  D5 s  [G5 B4 D4] e  B5 e | [G5 B4 D4] q  E5 e(g)  D5 e  C#5 s  D5 s  E5 e(g)  D5 e  C#5 s  D5 s  [G5 B4 D4] e  B5 e | [F#5 A4] q |"
   }
  }
 },
 {
  "item": "QZRQV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "=22/2-4-8-'F/{(6BF''D)'8B}-B{(''6D'B''F)8D}-D/({6FDB})({6GEC})({'6B''DF})({6EC'A})({6BF''D})8B",
   "notes": "| rest x22 bars | rest h  rest q  rest e  F4 e | Bb4 s(3:2)  F4 s(3:2)  D5 s(3:2)  Bb4 e  rest e  Bb4 e  D5 s(3:2)  Bb4 s(3:2)  F5 s(3:2)  D5 e  rest e  D5 e | F5 s(3:2)  D5 s(3:2)  Bb5 s(3:2)  G5 s(3:2)  Eb5 s(3:2)  C5 s(3:2)  Bb4 s(3:2)  D5 s(3:2)  F5 s(3:2)  Eb5 s(3:2)  C5 s(3:2)  A4 s(3:2)  Bb4 s(3:2)  F4 s(3:2)  D5 s(3:2)  Bb5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 2",
    "pae": "8G/''{6CC'GG}{''6CC'GG}{''6CC'GG}{''6CC'GG}/6{''EECC}6{''EECC}{GEEE}{GEEE}/{E'''C''E'''C}{''E'''C''E'''C}{''E'''C''E'''C}{''E'''C''E'''C}/{''E'''C''E'''C}{''E'''C''E'''C}{''DBDB}{''DBDB}/6C",
    "notes": "| G4 e | C5 s  C5 s  G4 s  G4 s  C5 s  C5 s  G4 s  G4 s  C5 s  C5 s  G4 s  G4 s  C5 s  C5 s  G4 s  G4 s | E5 s  E5 s  C5 s  C5 s  E5 s  E5 s  C5 s  C5 s  G5 s  E5 s  E5 s  E5 s  G5 s  E5 s  E5 s  E5 s | E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s | E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  E5 s  C6 s  D5 s  B5 s  D5 s  B5 s  D5 s  B5 s  D5 s  B5 s | C5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "8-/=21/2-4-8-'F/6{(BF''D)8'B}-B{6(''D'B''F)8D}-D/6{(FDB)}{(GEC)}",
    "notes": "| rest e | rest x21 bars | rest h  rest q  rest e  F4 e | Bb4 s(3:2)  F4 s(3:2)  D5 s(3:2)  Bb4 e  rest e  Bb4 e  D5 s(3:2)  Bb4 s(3:2)  F5 s(3:2)  D5 e  rest e  D5 e | F5 s(3:2)  D5 s(3:2)  Bb5 s(3:2)  G5 s(3:2)  Eb5 s(3:2)  C5 s(3:2) |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "12/8",
    "voice": "keyb",
    "pae": "6-{CFCAF}-{FAF''C'A}-{A''C'A''F'A}-{''CFCAC}/-{FAF'''C''F}-{'A''C'A''FC}-{'FAF''C'F}-{CFCAC}/",
    "notes": "| rest s  C4 s  F4 s  C4 s  A4 s  F4 s  rest s  F4 s  A4 s  F4 s  C5 s  A4 s  rest s  A4 s  C5 s  A4 s  F5 s  A4 s  rest s  C5 s  F5 s  C5 s  A5 s  C5 s | rest s  F5 s  A5 s  F5 s  C6 s  F5 s  rest s  A4 s  C5 s  A4 s  F5 s  C5 s  rest s  F4 s  A4 s  F4 s  C5 s  F4 s  rest s  C4 s  F4 s  C4 s  A4 s  C4 s |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6C'G''C'G}{''ECEC}{8DG}4-/{6C'G''C'G}{''ECEC}{8D'F}4-/{6ECEC}{GEGE}{8''C'bB}4-/",
    "notes": "| C5 s  G4 s  C5 s  G4 s  E5 s  C5 s  E5 s  C5 s  D5 e  G5 e  rest q | C5 s  G4 s  C5 s  G4 s  E5 s  C5 s  E5 s  C5 s  D5 e  F4 e  rest q | E4 s  C4 s  E4 s  C4 s  G4 s  E4 s  G4 s  E4 s  C5 e  A#4 e  rest q |"
   }
  }
 },
 {
  "item": "RSHVJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "6/8",
   "voice": "i",
   "pae": "'8A/48''DFEG/4.F4-8xD/4E8E{GFE}/",
   "notes": "| A4 e | D5 q  F#5 e  E5 q  G5 e | F#5 q.  rest q  D#5 e | E5 q  E5 e  G5 e  F#5 e  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "8'G/48''CEDF/ExCD-/",
    "notes": "| G4 e | C5 q  E5 e  D5 q  F5 e | E5 q  C#5 e  D5 q  rest e |",
    "text": "Giacchi non è possibili"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4-8-4-8'''D^''D/4'''D^''D8'''D''^D4'''D^''D8'''D''^D/{8'''D^''D'''C''B}A-B^'B/4''B^'B8''B'^B4''B^'B8''B^'B/{''BAG}8F--/",
    "notes": "| rest q  rest e  rest q  [D6 D5] e | [D6 D5] q  D6 e  D5 e  [D6 D5] q  D6 e  D5 e | [D6 D5] e  C#6 e  B5 e  A5 e  rest e  [B5 B4] e | [B5 B4] q  B5 e  B4 e  [B5 B4] q  [B5 B4] e | B5 e  A5 e  G5 e  F#5 e  rest e  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "guit",
    "pae": "8'G/4''C8E4D8F/4.E+4E8xC/4D8D{FED}/4.C",
    "notes": "| G4 e | C5 q  E5 e  D5 q  F5 e | E5 q.~  E5 q  C#5 e | D5 q  D5 e  F5 e  E5 e  D5 e | C5 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "",
    "pae": "8-{'nAB}-{''EG}/-{GC}-{GA}/-{'nB''C}-[''nAB+}/{B6AGFE}{DC'BnA''C'A}/8B",
    "notes": "| rest e  A4 e  Bb4 e  rest e  Eb5 e  G5 e | rest e  G5 e  C5 e  rest e  G5 e  Ab5 e | rest e  B4 e  C5 e  rest e  A5 e  Bb5 e~ | Bb5 e  Ab5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s  C5 s  A4 s | Bb4 e |"
   }
  }
 },
 {
  "item": "LGJDR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "V",
   "pae": "8'{G6B''C}8{DE}/E4D8'G/6{''C'B''ED}",
   "notes": "| G4 e  B4 s  C5 s  D5 e  E5 e | E5 e  D5 q  G4 e | C5 s  B4 s  E5 s  D5 s |",
   "text": "Cara non più mi sprezzi"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "''4GA/B8-B/{AD}{B6AG}/{A'A}-",
    "notes": "| G5 q  A5 q | B5 q  rest e  B5 e | A5 e  D5 e  B5 e  A5 s  G5 s | A5 s  A4 s  rest s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "'8G6B''C8DE/Et4D'8G/{''6C'B}{''ED}{GE}{DC}/",
    "notes": "| G4 e  B4 s  C5 s  D5 e  E5 e | E5 e  D5 q  G4 e | C5 s  B4 s  E5 s  D5 s  G5 s  E5 s  D5 s  C5 s |",
    "text": "Cara più ti me sprezzi"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "zither",
    "pae": "4('F)8-6{GA}/{8BBBB}/{BBBB}/4''D6{DC'BA}/4G8-6{GA}/8{BBBB}/{''CCCC}/{'BBBB}/",
    "notes": "| F#4 q  rest e  G4 s  A4 s | B4 e  B4 e  B4 e  B4 e | B4 e  B4 e  B4 e  B4 e | D5 q  D5 s  C5 s  B4 s  A4 s | G4 q  rest e  G4 s  A4 s | B4 e  B4 e  B4 e  B4 e | C5 e  C5 e  C5 e  C5 e | B4 e  B4 e  B4 e  B4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl",
    "pae": "8'F6AB8''CD/D4C8'F/{6BA}{''DC}",
    "notes": "| F4 e  A4 s  Bb4 s  C5 e  D5 e | D5 e  C5 q  F4 e | Bb4 s  A4 s  D5 s  C5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
