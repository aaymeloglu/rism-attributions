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
  "item": "HLKQR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "''{6.F3F}/{866FED}{DC'B}/{6BA8A}-''{6.E3E}/{866EDC}{C'BA}/{6''C'B8B}-",
   "notes": "| F5 s.  F5 32nd | F5 e  Eb5 s  D5 s  D5 e  C5 s  Bb4 s | Bb4 s  A4 s  A4 e  rest e  Eb5 s.  Eb5 32nd | Eb5 e  D5 s  C5 s  C5 e  Bb4 s  A4 s | C5 s  Bb4 s  Bb4 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "{6.3''FF}/{866FED}{DC'B}/{6BA8A}-{6.3''EE}/{866EDC}{C'BA}/{6''C'B8B}",
    "notes": "| F5 s.  F5 32nd | F5 e  Eb5 s  D5 s  D5 e  C5 s  Bb4 s | Bb4 s  A4 s  A4 e  rest e  Eb5 s.  Eb5 32nd | Eb5 e  D5 s  C5 s  C5 e  Bb4 s  A4 s | C5 s  Bb4 s  Bb4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "6,B/{B8'G6F}{xD8E6,B}/{B8'G6F}{xD8E6,B}/{B8'A6G}{xE8F6,B}/{B8'A6G}{xE8F6B/{B''8G6F}{E8'''E6D/{D8C''BA6G}/{G8FExD6E}/4G8F6-",
    "notes": "| B3 s | B3 s  G4 e  F#4 s  D#4 s  E4 e  B3 s | B3 s  G4 e  F#4 s  D#4 s  E4 e  B3 s | B3 s  A4 e  G4 s  F4 s  F#4 e  B3 s | B3 s  A4 e  G4 s  F4 s  F#4 e  B4 s | B4 s  G5 e  F#5 s  E5 s  E6 e  D6 s | D6 s  C6 e  B5 e  A5 e  G5 s | G5 s  F#5 e  E5 e  D#5 e  E5 s | G5 q  F#5 e  rest s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{8.6'B''E8'BB}/B4G8A/B4E8F/{G-E}-/4''GF/AG/{6FGFE}{DC'BnA}/4B-/",
    "notes": "| Bb4 e.  Eb5 s  Bb4 e  Bb4 e | Bb4 e  G4 q  Ab4 e | Bb4 e  Eb4 q  F4 e | G4 e  rest e  Eb4 e  rest e | G5 q  F5 q | Ab5 q  G5 q | F5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s | Bb4 q  rest q |"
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
  "item": "GFVFX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "pf",
   "pae": "''4BA/4.G8F4E6qq{FEC}r8.{F6G}/4G8D-",
   "notes": "| B5 q  A5 q | G5 q.  F#5 e  E5 q  F#5 s(g)  E5 s(g)  C5 s(g)  F#5 e.  G5 s | G5 q  D5 e  rest e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "A''2E{6FEDC}/8'B-''C-D-'B-/4A''2E{6FEDC}/8'B-''C-D-'B-",
    "notes": "| A4 q  E5 h  F#5 s  E5 s  D5 s  C#5 s | B4 e  rest e  C#5 e  rest e  D5 e  rest e  B4 e  rest e | A4 q  E5 h  F#5 s  E5 s  D5 s  C#5 s | B4 e  rest e  C#5 e  rest e  D5 e  rest e  B4 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{''8.D6bE8FD}{8.G6G8.F6bE}/4D{8.C6D}4bE{8.D6bE}/",
    "notes": "| D5 e.  Eb5 s  F5 e  D5 e  G5 e.  G5 s  F5 e.  Eb5 s | D5 q  C5 e.  D5 s  Eb5 q  D5 e.  Eb5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "pf",
    "pae": "''BA/4.8GF4E6qqFEDr{8.6FG}4/G8D-4AA/",
    "notes": "| B5 q  A5 q | G5 q.  F#5 e  E5 q  F#5 s(g)  E5 s(g)  D5 s(g)  F#5 e.  G5 s | G5 q  D5 e  rest e  A5 q  A5 q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "=1/1''D/2D8D6DD8DD/1E/F/{8.E6D}4C8'BBBB/{8.''C6D}4E8-{6'AxG}{A''C'B''D}/",
    "notes": "| rest | D5 w | D5 h  D5 e  D5 s  D5 s  D5 e  D5 e | E5 w | F#5 w | E5 e.  D5 s  C#5 q  B4 e  B4 e  B4 e  B4 e | C#5 e.  D5 s  E5 q  rest e  A4 s  G#4 s  A4 s  C#5 s  B4 s  D5 s |",
    "text": "Gloria, in excelsis Deo et in terra pax"
   }
  }
 },
 {
  "item": "BCZFH",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "pf",
   "pae": "4,DFAB/1xC/4DFAB/1xC/",
   "notes": "| D3 q  F3 q  A3 q  Bb3 q | Db3 w | D3 q  F3 q  A3 q  Bb3 q | Db3 w |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "pf",
    "pae": ",4DFAB/1xC/4DFAB/1xC/",
    "notes": "| D3 q  F3 q  A3 q  Bb3 q | Db3 w | D3 q  F3 q  A3 q  Bb3 q | Db3 w |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F{FABG}/i/4F8-C{8FCFC}/4F",
    "notes": "| F4 q  rest e  F4 e  F4 e  A4 e  Bb4 e  G4 e | F4 q  rest e  F4 e  F4 e  A4 e  Bb4 e  G4 e | F4 q  rest e  C4 e  F4 e  C4 e  F4 e  C4 e | F4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8.6''DF}4A8-6-{F8.6DC}/{'B''D}4F8-6-{D8.6'BA}/{GG}{8.Ft3EF}8E",
    "notes": "| D5 e.  F#5 s  A5 q  rest e  rest s  F#5 s  D5 e.  C#5 s | B4 e.  D5 s  F#5 q  rest e  rest s  D5 s  B4 e.  A4 s | G4 e.  G4 s  F#4 e.  E4 32nd  F#4 32nd  E4 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vlc",
    "pae": "4-/8,{FC,,A,C},{FD,,B,D}/{FC,,A,C}{FC,,A,C}/{EC,,B,C}{EC,,B,C}/",
    "notes": "| rest q | F3 e  C3 e  A2 e  C3 e  F3 e  D3 e  Bb2 e  D3 e | F3 e  C3 e  A2 e  C3 e  F3 e  C3 e  A2 e  C3 e | E3 e  C3 e  Bb2 e  C3 e  E3 e  C3 e  Bb2 e  C3 e |"
   }
  }
 },
 {
  "item": "LGWBQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "3/4",
   "voice": "",
   "pae": "{''8C8D}4E'4A/4B4E4B/{''8C8E8D8C'8B8A}/4G{8F8G}4E/",
   "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e | G#4 q  F#4 e  G#4 e  E4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "3/4",
    "voice": "S coro",
    "pae": "4''C8{ED}{C'B}/2A4A/B8{''DC}{'BA}/4GAB/",
    "notes": "| C5 q  Eb5 e  Db5 e  C5 e  Bb4 e | Ab4 h  Ab4 q | Bb4 q  Db5 e  C5 e  Bb4 e  Ab4 e | G4 q  Ab4 q  Bb4 q |",
    "text": "Zu seiner Ehre zu seinem Ruhme"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "{8''CD}4E'A/BEB/{8''CEDC'BA}/4Gt{8FG}4E/",
    "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e | G#4 q  F#4 e  G#4 e  E4 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "'{8B''C}4D'G/ADA/{8B''DC'BAG}/4F{8EF}4D/",
    "notes": "| B4 e  C5 e  D5 q  G4 q | A4 q  D4 q  A4 q | B4 e  D5 e  C5 e  B4 e  A4 e  G4 e | F#4 q  E4 e  F#4 e  D4 q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "org",
    "pae": "8{''CD}4E'A/BEB/8{''CEDC'BA}/4G8{FG}4E/8{AB}4''C'A/8{''FExDC'BA}/",
    "notes": "| C#5 e  D5 e  E5 q  A4 q | B4 q  E4 q  B4 q | C#5 e  E5 e  D5 e  C#5 e  B4 e  A4 e | G#4 q  F#4 e  G#4 e  E4 q | A4 e  B4 e  C#5 q  A4 q | F#5 e  E5 e  D#5 e  C#5 e  B4 e  A4 e |"
   }
  }
 },
 {
  "item": "FCCWF",
  "anonymous": {
   "clef": "G-1",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "fl",
   "pae": "4.''C8CD'G-''D/E3EF6G8.6FE8D'G",
   "notes": "| C5 q.  C5 e  D5 e  G4 e  rest e  D5 e | E5 e  E5 32nd  F5 32nd  G5 s  F5 e.  E5 s  D5 e  G4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "fl 1",
    "pae": "4''CC{8D'G}8-''D/{E3EF6G}{8.F6E}{8D'G}-''G/",
    "notes": "| C5 q  C5 q  D5 e  G4 e  rest e  D5 e | E5 e  E5 32nd  F5 32nd  G5 s  F5 e.  E5 s  D5 e  G4 e  rest e  G5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/{8.E6D}q8E{D6C'B}{8A,A}{'6.A3B6''CC}/",
    "notes": "| C#5 s.  D5 32nd | E5 e.  D5 s  E5 e(g)  D5 e  C#5 s  B4 s  A4 e  A3 e  A4 s.  B4 32nd  C#5 s  C#5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/q6F{8E6DC}qC{'8B6AG}{6.G3A}8A-{''6FA}/{GE}{DF}{EC}{'B''D}q8D4C8-",
    "notes": "| C#5 s.  D5 32nd | F#5 s(g)  E5 e  D5 s  C#5 s  C#5 s(g)  B4 e  A4 s  G#4 s  G#4 s.  A4 32nd  A4 e  rest e  F#5 s  A5 s | G#5 s  E5 s  D5 s  F#5 s  E5 s  C#5 s  B4 s  D5 s  D5 e(g)  C#5 q  rest e |"
   },
   "D": {
    "clef": "C-3",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vla 1",
    "pae": "''{8CD}8-C{'6BtA8G}8-''C+/{6CEDC}4D+{6DFED}4E/",
    "notes": "| C5 e  D5 e  rest e  C5 e  B4 s  A4 s  G4 e  rest e  C5 e~ | C5 s  E5 s  D5 s  C5 s  D5 q~  D5 s  F5 s  E5 s  D5 s  E5 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
