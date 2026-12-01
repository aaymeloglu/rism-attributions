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
  "item": "CPRCQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "2/4",
   "voice": "i",
   "pae": "{'8.F6G}6.3{FGFG}/4F-/{8.A6B}6.3{ABAB}/4A-/{''8.D6E}6.3{DEDE}/4D-/",
   "notes": "| F#4 e.  G4 s  F#4 s.  G4 32nd  F#4 s.  G4 32nd | F#4 q  rest q | A4 e.  B4 s  A4 s.  B4 32nd  A4 s.  B4 32nd | A4 q  rest q | D5 e.  E5 s  D5 s.  E5 32nd  D5 s.  E5 32nd | D5 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''8C/8(6{FEF};3)8(6{FEF};3)8(6{FEF};3)8(6{FEF};3)/{8.E3FG}{8.F3GA}/",
    "notes": "| C5 e | F5 s(3:2)  E5 s(3:2)  F5 s(3:2)  F5 s(3:2)  E5 s(3:2)  F5 s(3:2)  F5 s(3:2)  E5 s(3:2)  F5 s(3:2)  F5 s(3:2)  E5 s(3:2)  F5 s(3:2) | E5 e.  F5 32nd  G5 32nd  F5 e.  G5 32nd  A5 32nd |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "8''E/{6EF}{EF}8ED/{6CDCD}8C'B/A''C8.E6D/4CE/",
    "notes": "| E5 e | E5 s  F5 s  E5 s  F5 s  E5 e  D5 e | C5 s  D5 s  C5 s  D5 s  C5 e  B4 e | A4 e  C5 e  E5 e.  D5 s | C5 q  E5 q |",
    "text": "Was kümmert mich der Regen in mir ist Sonnenschein"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "ob",
    "pae": "4-''E+/EF/2E/=/4-E+/EF/E-/@3/4 2.E/{8FE}4FE/{8DC}4D{8EC}/",
    "notes": "| rest q  E5 q~ | E5 q  F5 q | E5 h | rest | rest q  E5 q~ | E5 q  F5 q | E5 q  rest q | E5 h. | F5 e  E5 e  F5 q  E5 q | D5 e  C5 e  D5 q  E5 e  C5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "6{''EFEF}{EFEF}{EDED}{EDED}/{FGFG}{FGFG}{FEFE}{FEFE}/{GAGA}{GAGA}{GAGA}{GAGA}/",
    "notes": "| E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s  E5 s  D5 s | F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  G5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s  F5 s  E5 s | G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s  G5 s  A5 s |"
   }
  }
 },
 {
  "item": "HBFKT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/2",
   "voice": "org",
   "pae": "4-8-{6''CC}4CE/'2A''4.A8A/4.A8G4G8{FE}/",
   "notes": "| rest q  rest e  C5 s  C5 s  C5 q  E5 q | A4 h  A5 q.  A5 e | A5 q.  G5 e  G5 q  F5 e  E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2",
    "voice": "V",
    "pae": "''4G8FG/4CDEF/2G4GF/AGF8ED/4Eq8D4C",
    "notes": "| G5 q  F5 e  G5 e | C5 q  D5 q  Eb5 q  F5 q | G5 h  G5 q  F5 q | Ab5 q  G5 q  F5 q  Eb5 e  D5 e | Eb5 q  D5 e(g)  C5 q |",
    "text": "En faisant ma ronde une nuit"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2",
    "voice": "V 1",
    "pae": "''4E8ExD/4E'BAB/GE''4G8FE/4Dq8C'4B''4.xC'8B/2B",
    "notes": "| E5 q  E5 e  D#5 e | E5 q  B4 q  A4 q  B4 q | G4 q  E4 q  G5 q  F#5 e  E5 e | D5 q  C5 e(g)  B4 q  C#5 q.  B4 e | B4 h |",
    "text": "Nous avons tantôt bien à moudre"
   },
   "C": {
    "clef": "G-1",
    "key_signature": "n",
    "time_signature": "2/2",
    "voice": "i",
    "pae": "''4-8-{6CC}4CE/2'A''4.8AA/AG4.G{6FE}/4.F{6FF}4FA/",
    "notes": "| rest q  rest e  C5 s  C5 s  C5 q  E5 q | A4 h  A5 q.  A5 e | A5 q.  G5 e  G5 q.  F5 s  E5 s | F5 q.  F5 s  F5 s  F5 q  A5 q |"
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
  "item": "RFQWX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "i",
   "pae": "4-''8D4D8'B/4''E8E{EFG}/4D8D4D'8B/",
   "notes": "| rest q  D5 e  D5 q  B4 e | E5 q  E5 e  E5 e  F#5 e  G5 e | D5 q  D5 e  D5 q  B4 e |",
   "text": "[On doit soixante mille francs]"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "carillon",
    "pae": "''8D48D'B/''EE8{EFG}/48DDD'B/AA8{AB''C}/'4.B''D/48'BBGB/AA''4.D/48'BBGB/4.A4A//",
    "notes": "| D5 e  D5 q  B4 e | E5 q  E5 e  E5 e  F#5 e  G5 e | D5 q  D5 e  D5 q  B4 e | A4 q  A4 e  A4 e  B4 e  C5 e | B4 q.  D5 q. | B4 q  B4 e  G4 q  B4 e | A4 q  A4 e  D5 q. | B4 q  B4 e  G4 q  B4 e | A4 q.  A4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'8B4B8G/''4C8C{CD}E/'4B8B4B8G/4F8F{FG}A/4.G",
    "notes": "| Bb4 e  Bb4 q  G4 e | C5 q  C5 e  C5 e  D5 e  Eb5 e | Bb4 q  Bb4 e  Bb4 q  G4 e | F4 q  F4 e  F4 e  G4 e  Ab4 e | G4 q. |",
    "text": "[On doit soixante mille francs]"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "6/8",
    "voice": "cl princ",
    "pae": "'8B/''4E{6FG}4E{6FG}/{8EE6FG}{8EE6FG}/{8AAA}{GGG}/{GFE}{ED'B}/",
    "notes": "| Bb4 e | Eb5 q  F5 s  G5 s  Eb5 q  F5 s  G5 s | Eb5 e  Eb5 e  F5 s  G5 s  Eb5 e  Eb5 e  F5 s  G5 s | Ab5 e  Ab5 e  Ab5 e  G5 e  G5 e  G5 e | G5 e  F5 e  Eb5 e  Eb5 e  D5 e  Bb4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "=/4-8''C4C8'A/4''D8D{DE}F/4C8C4C8'A/4G",
    "notes": "| rest | rest q  C5 e  C5 q  A4 e | D5 q  D5 e  D5 e  E5 e  F5 e | C5 q  C5 e  C5 q  A4 e | G4 q |",
    "text": "On doit soixante mille francs"
   }
  }
 },
 {
  "item": "QZSLL",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "cemb",
   "pae": "{6'AB''C}/4D{8.D6D}4DD/D'AF{6DEFG}/4A8.{A6A}4A",
   "notes": "| A4 s  B4 s  C#5 s | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q |"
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
    "voice": "cemb",
    "pae": "qq6'AB''Cr/4D{8.D6D}4DD/D'AF{6DEFG}/4A8.{A6A}4A",
    "notes": "| A4 s(g)  B4 s(g)  C#5 s(g) | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "cemb",
    "pae": "{3DEFGAB''C}/4D{8.D6D}4DD/D'AF{6DEFG}/4A",
    "notes": "| D4 32nd  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1 rip",
    "pae": "3-{'DEF}{GAB''C}/4D{8.D6D}4DD/D'AF{6DEFG}/4A{8.A6A}4A",
    "notes": "| rest 32nd  D4 32nd  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q |"
   }
  }
 },
 {
  "item": "BGVKW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/4",
   "voice": "carillon",
   "pae": "4-8-6''C'A/8.6FAGB/q8''C8'BA8-6AB/8.6''CC6DC'BA/8AG8-6''GE/8.6CEDF/8FE-'6GG/8.6A''C'nB''D4C",
   "notes": "| rest q  rest e  C5 s  A4 s | F4 e.  A4 s  G4 e.  Bb4 s | C5 e(g)  Bb4 e  A4 e  rest e  A4 s  Bb4 s | C5 e.  C5 s  D5 s  C5 s  Bb4 s  A4 s | A4 e  G4 e  rest e  G5 s  E5 s | C5 e.  E5 s  D5 e.  F5 s | F5 e  E5 e  rest e  G4 s  G4 s | A4 e.  C5 s  B4 e.  D5 s  C5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "cl 1",
    "pae": "6'BG/8.6EGFA/8qB8AG-6{GA}/8.{B6B}6{''C'BAG}/8qG4F",
    "notes": "| Bb4 s  G4 s | Eb4 e.  G4 s  F4 e.  Ab4 s | Bb4 e(g)  Ab4 e  G4 e  rest e  G4 s  Ab4 s | Bb4 e.  Bb4 s  C5 s  Bb4 s  Ab4 s  G4 s | G4 e(g)  F4 q |",
    "text": "[Coeurs sensibles coeurs fidèles]"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "{'8.A3GA}{8B''C}/{'8.B''6C}4D/{'8.B3AB}{''8CD}/{8.C6D}4E/",
    "notes": "| A4 e.  G#4 32nd  A4 32nd  B4 e  C#5 e | B4 e.  C#5 s  D5 q | B4 e.  A4 32nd  B4 32nd  C#5 e  D5 e | C#5 e.  D5 s  E5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''{8.Gt3FG}{8AB}/{8.A6B}4'''C/{8.''At3GA}{8B'''C}/{8.''B6'''C}4D/",
    "notes": "| G5 e.  F#5 32nd  G5 32nd  A5 e  B5 e | A5 e.  B5 s  C6 q | A5 e.  G5 32nd  A5 32nd  B5 e  C6 e | B5 e.  C6 s  D6 q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "V",
    "pae": "8.6''EC/'A''C'B''D/q6E8DC-6CD/8.E6E{FE}{DC}/q8C4'B8-",
    "notes": "| E5 e.  C#5 s | A4 e.  C#5 s  B4 e.  D5 s | E5 s(g)  D5 e  C#5 e  rest e  C#5 s  D5 s | E5 e.  E5 s  F#5 s  E5 s  D5 s  C#5 s | C#5 e(g)  B4 q  rest e |",
    "text": "Hier vereint zu froher Stunde sammle sich die Schützenschar"
   }
  }
 },
 {
  "item": "RLMQV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "8''{E6.3'AG}{8A''F}(6{DCD})4C8C/556.{FED}{DC'B}",
   "notes": "| E5 e  A4 s.  G#4 32nd  A4 e  F#5 e  D5 s(3:2)  C#5 s(3:2)  D5 s(3:2)  C#5 q  C#5 e | F#5 64th  E5 64th  D5 s.  D5 64th  C#5 64th  B4 s. |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "keyb",
    "pae": "6''G/4.G3-{GFE4}D8{C6'BA}/{8BG}{''8.G6G}{8G6AB}4xF/",
    "notes": "| G5 s | G5 q.  rest 32nd  G5 32nd  F5 32nd  Eb5 32nd  D5 q  C5 e  Bb4 s  A4 s | Bb4 e  G4 e  G5 e.  G5 s  G5 e  A5 s  Bb5 s  Gb5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''{8E'6.3AG}{8A''F}(6{6DCD})4C8C/{556.FED}{556.DC'B}{6BA}{6AxG}{668GFE}6-",
    "notes": "| E5 e  A4 s.  G#4 32nd  A4 e  F#5 e  D5 s(3:2)  C#5 s(3:2)  D5 s(3:2)  C#5 q  C#5 e | F#5 64th  E5 64th  D5 s.  D5 64th  C#5 64th  B4 s.  B4 s  A4 s  A4 s  G#4 s  G#4 s  F#4 s  E4 e  rest s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''{E6.'A3G}8A''F{6DCD}4C8C/{3''FE6D}{3DC6'B}{BA}{AxG}{GF8E}/",
    "notes": "| E5 e  A4 s.  G#4 32nd  A4 e  F#5 e  D5 s  C#5 s  D5 s  C#5 q  C#5 e | F#5 32nd  E5 32nd  D5 s  D5 32nd  C#5 32nd  B4 s  B4 s  A4 s  A4 s  G#4 s  G#4 s  F#4 s  E4 e |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "org",
    "pae": "''4C{'6BAGF}{''8DC}4-/C{'6BAGF}{8nEF}4-/",
    "notes": "| C5 q  Bb4 s  Ab4 s  G4 s  F4 s  Db5 e  C5 e  rest q | C5 q  Bb4 s  Ab4 s  G4 s  F4 s  E4 e  F4 e  rest q |"
   }
  }
 },
 {
  "item": "WFFDW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1 rip",
   "pae": "{8.'B6''C}/8{DDC'B}{''GGFE}/{ED}2D4C/8({'B''CD})",
   "notes": "| B4 e.  C5 s | D5 e  D5 e  C5 e  B4 e  G5 e  G5 e  F#5 e  E5 e | E5 e  D5 e  D5 h  C5 q | B4 e(3:2)  C5 e(3:2)  D5 e(3:2) |"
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
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F4E8-D/{CCDD}{EFFF}/{FFFF}{FEBB}/",
    "notes": "| F#4 q  rest e  F#4 e  E4 q  rest e  D4 e | C#4 e  C#4 e  D4 e  D4 e  E4 e  F#4 e  F#4 e  F#4 e | F#4 e  F#4 e  F#4 e  F#4 e  F#4 e  E4 e  B4 e  B4 e |"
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
    "time_signature": "c",
    "voice": "arp (cemb, pf)",
    "pae": "{''8BBBB}4.B{6AG}/{8FFFF}4F{6FEDC}/{'8BBBB}4.B{6AG}/{8FD}",
    "notes": "| Bb5 e  Bb5 e  Bb5 e  Bb5 e  Bb5 q.  A5 s  G5 s | F5 e  F5 e  F5 e  F5 e  F5 q  F5 s  Eb5 s  D5 s  C5 s | Bb4 e  Bb4 e  Bb4 e  Bb4 e  Bb4 q.  A4 s  G4 s | F4 e  D4 e |"
   }
  }
 },
 {
  "item": "VZKDL",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bB",
   "time_signature": "3/4",
   "voice": "S",
   "pae": "8'B6BB8BB{6B''C'B''C}/8''D'B4--/8''D6DD",
   "notes": "| Bb4 e  Bb4 s  Bb4 s  Bb4 e  Bb4 e  Bb4 s  C5 s  Bb4 s  C5 s | D5 e  Bb4 e  rest q  rest q | D5 e  D5 s  D5 s |",
   "text": "Armisi la vendetta in questo cor e Tesifone spietata"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "'6{DDDD}{DDDD}8D{DDD}/EDEF4D4-/6{FFFF}{FFFF}8F{FFF}/GFGA4F4-/",
    "notes": "| D4 s  D4 s  D4 s  D4 s  D4 s  D4 s  D4 s  D4 s  D4 e  D4 e  D4 e  D4 e | E4 e  D4 e  E4 e  F#4 e  D4 q  rest q | F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 s  F#4 e  F#4 e  F#4 e  F#4 e | G4 e  F#4 e  G4 e  A4 e  F#4 q  rest q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "4'A2A/4.B{6AB}4''C/C{8DCDC}/{'BAB''C}{'B''C}/",
    "notes": "| A4 q  A4 h | B4 q.  A4 s  B4 s  C#5 q | C#5 q  D5 e  C#5 e  D5 e  C#5 e | B4 e  A4 e  B4 e  C#5 e  B4 e  C#5 e |",
    "text": "Se per brama di gioire"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=10/4--8-'B/''2F8-G/2E8DC/4Eq8D4.C'8B/4xA8FFB''C/8.D{3EDE}4.E8F/2F4-/",
    "notes": "| rest x10 bars | rest q  rest q  rest e  B4 e | F#5 h  rest e  G5 e | E5 h  D5 e  C#5 e | E5 q  D5 e(g)  C#5 q.  B4 e | A#4 q  F#4 e  F#4 e  B4 e  C#5 e | D5 e.  E5 32nd  D5 32nd  E5 32nd  E5 q.  F#5 e | F#5 h  rest q |",
    "text": "Amour je languis dans le chaînes"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "488888.3344''A-{'AB''C}/{'B''CD}C-/A-{CDE}/{DEF}E-/",
    "notes": "| A5 q  rest e  A4 e  B4 e  C#5 e | B4 e.  C#5 32nd  D5 32nd  C#5 q  rest q | A5 q  rest e  C#5 e  D5 e  E5 e | D5 e.  E5 32nd  F#5 32nd  E5 q  rest q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
