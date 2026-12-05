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

## Your batch file (batch_06.json)

```json
[
 {
  "item": "NDWRV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "pf",
   "pae": "''6{qqDFAr}'''2D''4.A8F/{AGEC}4D-/4.D8D",
   "notes": "| D5 s(g)  F#5 s(g)  A5 s(g)  D6 h  A5 q.  F#5 e | A5 e  G5 e  E5 e  C#5 e  D5 q  rest q | D5 q.  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl",
    "pae": "{6''AECE}{'A''C'BA}{BExGB}{''ExGFE}/{AxGFG}{AFBA}",
    "notes": "| A5 s  E5 s  C#5 s  E5 s  A4 s  C#5 s  B4 s  A4 s  B4 s  E4 s  G#4 s  B4 s  E5 s  G#5 s  F#5 s  E5 s | A5 s  G#5 s  F#5 s  G#5 s  A5 s  F#5 s  B5 s  A5 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "pf",
    "pae": "''6{qqDFAr}'''2D''4.A8F/{AGEC}4D-/4.D8D4GB/q8B2A8-{DFA}/",
    "notes": "| D5 s(g)  F#5 s(g)  A5 s(g)  D6 h  A5 q.  F#5 e | A5 e  G5 e  E5 e  C#5 e  D5 q  rest q | D5 q.  D5 e  G5 q  B5 q | B5 e(g)  A5 h  rest e  D5 e  F#5 e  A5 e |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vlc",
    "pae": "4-/8,{FC,,A,C},{FD,,B,D}/{FC,,A,C}{FC,,A,C}/{EC,,B,C}{EC,,B,C}/",
    "notes": "| rest q | F3 e  C3 e  A2 e  C3 e  F3 e  D3 e  Bb2 e  D3 e | F3 e  C3 e  A2 e  C3 e  F3 e  C3 e  A2 e  C3 e | E3 e  C3 e  Bb2 e  C3 e  E3 e  C3 e  Bb2 e  C3 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4.F{6AF}{8CCCC}/4.C{6FC}{8'AAAA}/4.A{6''C'A}{8FFFF}/4F8-",
    "notes": "| F5 q.  A5 s  F5 s  C5 e  C5 e  C5 e  C5 e | C5 q.  F5 s  C5 s  A4 e  A4 e  A4 e  A4 e | A4 q.  C5 s  A4 s  F4 e  F4 e  F4 e  F4 e | F4 q  rest e |"
   }
  }
 },
 {
  "item": "HWMTV",
  "anonymous": {
   "clef": "C-4",
   "key_signature": "xFCG",
   "time_signature": "c/",
   "voice": "T",
   "pae": "=8/2-{'8.C6D}{,8.B'6C}/,8AA-6-A{'8.E6F}{8.D6E}/8CC",
   "notes": "| rest x8 bars | rest h  C#4 e.  D4 s  B3 e.  C#4 s | A3 e  A3 e  rest e  rest s  A3 s  E4 e.  F#4 s  D4 e.  E4 s | C#4 e  C#4 e |",
   "text": "Quei parlanti"
  },
  "candidates": {
   "A": {
    "clef": "C+4",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "T 2",
    "pae": "1-,A2nBB1'C2,A1'D2DC,G2.'D4C,BA2B1'C9D",
    "notes": "| rest semibrevis  A3 semibrevis  B3 minima  B3 minima  C4 semibrevis  A3 minima  D4 semibrevis  D4 minima  C4 minima  G3 minima  D4 minima  C4 semiminima  B3 semiminima  A3 semiminima  B3 minima  C4 semibrevis  D4 brevis |",
    "text": "Fu del fator mirabil magistero"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "cemb",
    "pae": "''{6FGFE}/{DFBF}'''{D''B'''FE}{DC''BA}{GFED}/{ECDE}{FGAB}{'''C''BAG}{FEDC}/{DFDF}{'B''D'B''D}{''CECE}",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 s  F5 s  Bb5 s  F5 s  D6 s  Bb5 s  F6 s  Eb6 s  D6 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s | Eb5 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s | D5 s  F5 s  D5 s  F5 s  Bb4 s  D5 s  Bb4 s  D5 s  C5 s  Eb5 s  C5 s  Eb5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "{8'BB}2B{6''DECD}/{8'BB}2B{6''FGEF}/{8DD}2D",
    "notes": "| Bb4 e  Bb4 e  Bb4 h  D5 s  Eb5 s  C5 s  D5 s | Bb4 e  Bb4 e  Bb4 h  F5 s  G5 s  Eb5 s  F5 s | D5 e  D5 e  D5 h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "4''F6'DFA''D4F6DFA'''D/{8'A6-F}GEFD",
    "notes": "| F#5 q  D4 s  F#4 s  A4 s  D5 s  F#5 q  D5 s  F#5 s  A5 s  D6 s | A4 e  rest s  F#4 s  G4 s  E4 s  F#4 s  D4 s |"
   }
  }
 },
 {
  "item": "RRGMW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "3/8",
   "voice": "fl 1",
   "pae": "''4.C/4D8E/8.{D3EF}8E/4.A/G/8{FED}/{8.E(3FGA)}8G/",
   "notes": "| C5 q. | D5 q  E5 e | D5 e.  E5 32nd  F5 32nd  E5 e | A5 q. | G5 q. | F5 e  E5 e  D5 e | E5 e.  F5 32nd(3:2)  G5 32nd(3:2)  A5 32nd(3:2)  G5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "cemb",
    "pae": "{8'AB}/2''C{8'B''C}/4DCF/EDC/q8C4'B{8AGFE}/",
    "notes": "| A4 e  B4 e | C#5 h  B4 e  C#5 e | D5 q  C#5 q  F#5 q | E5 q  D5 q  C#5 q | C#5 e(g)  B4 q  A4 e  G#4 e  F#4 e  E4 e |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "V",
    "pae": "8B/GEG{A6BAB''C'8B}{6''ED}/{C'B}{AB}8G{6xFE}4E",
    "notes": "| B4 e | G4 e  E4 e  G4 e  A4 e  B4 s  A4 s  B4 s  C5 s  B4 e  E5 s  D5 s | C5 s  B4 s  A4 s  B4 s  G4 e  F#4 s  E4 s  E4 q |",
    "text": "Ich bin noch ganz verirrt"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "V [solo]",
    "pae": "4''C/8'{(FGA)}{(GAB)}A''D/4C'BA/AG",
    "notes": "| C5 q | F4 e(3:2)  G4 e(3:2)  A4 e(3:2)  G4 e(3:2)  A4 e(3:2)  Bb4 e(3:2)  A4 e  D5 e | C5 q  Bb4 q  A4 q | A4 q  G4 q |",
    "text": "Thou Beth'lem in the land of Judah"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "fl",
    "pae": "''4.C/4D8E/8.D{3EF}8E/4.A/G/8FED/8.E",
    "notes": "| C5 q. | D5 q  E5 e | D5 e.  E5 32nd  F5 32nd  E5 e | A5 q. | G5 q. | F5 e  E5 e  D5 e | E5 e. |"
   }
  }
 },
 {
  "item": "JCGGZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "'8G/''4C{8CC}/{8.D6E8FE}/qD{CCCD}/q6C{'8.B6A}8G",
   "notes": "| G4 e | C5 q  C5 e  C5 e | D5 e.  E5 s  F5 e  E5 e | D5 e(g)  C5 e  C5 e  C5 e  D5 e | C5 s(g)  B4 e.  A4 s  G4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "8'G/4''C{8CC}/{8.D6E8FE}/q6D{8CCCD}/q6''C{8.'B6A}{8G6AB}/4''C{8CC}/",
    "notes": "| G4 e | C5 q  C5 e  C5 e | D5 e.  E5 s  F5 e  E5 e | D5 s(g)  C5 e  C5 e  C5 e  D5 e | C5 s(g)  B4 e.  A4 s  G4 e  A4 s  B4 s | C5 q  C5 e  C5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "8'G/4''C{8CC}/{DEFE}/qD{CCCD}/qC{8.'B6A}{8G6AB}/",
    "notes": "| G4 e | C5 q  C5 e  C5 e | D5 e  E5 e  F5 e  E5 e | D5 e(g)  C5 e  C5 e  C5 e  D5 e | C5 e(g)  B4 e.  A4 s  G4 e  A4 s  B4 s |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "V 1",
    "pae": "8G/4''CC8{CD}E/4.F4E8C/{DE}F",
    "notes": "| G4 e | C5 q  C5 q  C5 e  D5 e  E5 e | F5 q.  E5 q  C5 e | D5 e  E5 e  F5 e |",
    "text": "Dein Ruhm ist meine Freude"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "8'G/4''C{8CC}/{8.D6E8FE}/q6D{8CCCD}/q6C{8.'B6A}{8G6AB}/4''C",
    "notes": "| G4 e | C5 q  C5 e  C5 e | D5 e.  E5 s  F5 e  E5 e | D5 s(g)  C5 e  C5 e  C5 e  D5 e | C5 s(g)  B4 e.  A4 s  G4 e  A4 s  B4 s | C5 q |"
   }
  }
 },
 {
  "item": "KDWZF",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "2/4",
   "voice": "pf",
   "pae": "''8F/6{FGFnE}8{FB}/6{FGFnE}8{FD}/'8{BB}",
   "notes": "| F5 e | F5 s  G5 s  F5 s  E5 s  F5 e  Bb5 e | F5 s  G5 s  F5 s  E5 s  F5 e  D5 e | Bb4 e  Bb4 e |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "fag 1",
    "pae": ",8B/{6B'C,BnA}{8B'E}/,{6B'C,BnA}{8BG}/{8EE}{q3G8F6EF}/{GAGF}{8EB}/",
    "notes": "| Bb3 e | Bb3 s  C4 s  Bb3 s  A3 s  Bb3 e  Eb4 e | Bb3 s  C4 s  Bb3 s  A3 s  Bb3 e  G3 e | Eb3 e  Eb3 e  G3 32nd(g)  F3 e  Eb3 s  F3 s | G3 s  Ab3 s  G3 s  F3 s  Eb3 e  Bb3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "''8F/{6FGFnE}{8FB}/{6FGFnE}{8FD}/{'BB}{q6''D8C6'B''C}/",
    "notes": "| F5 e | F5 s  G5 s  F5 s  E5 s  F5 e  Bb5 e | F5 s  G5 s  F5 s  E5 s  F5 e  D5 e | Bb4 e  Bb4 e  D5 s(g)  C5 e  Bb4 s  C5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "8''F/6{FGFnE}8{FB}/6{FGFnE}8{FD}/{'BB}6q''D8{C6'B''C}/6{DEDC}8{'B''F}/",
    "notes": "| F5 e | F5 s  G5 s  F5 s  E5 s  F5 e  Bb5 e | F5 s  G5 s  F5 s  E5 s  F5 e  D5 e | Bb4 e  Bb4 e  D5 s(g)  C5 e  Bb4 s  C5 s | D5 s  Eb5 s  D5 s  C5 s  Bb4 e  F5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "fl 1",
    "pae": "8''G/{6GAGxF}{8G'''C}/{6''GAGxF}{8GE}/{8CC}q6E{8F6CD}/",
    "notes": "| G5 e | G5 s  A5 s  G5 s  F#5 s  G5 e  C6 e | G5 s  A5 s  G5 s  F#5 s  G5 e  E5 e | C5 e  C5 e  E5 s(g)  F5 e  C5 s  D5 s |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
