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
  "item": "VVMDN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "c",
   "voice": "pf",
   "pae": "8''E/qq6{xDEF}r4.E(6{nDC'B}){8A''AGF}/{ExD}4.nD{6CD}{EDC'B}/{8AG}",
   "notes": "| E5 e | D#5 s(g)  E5 s(g)  F#5 s(g)  E5 q.  D5 s(3:2)  C#5 s(3:2)  B4 s(3:2)  A4 e  A5 e  G#5 e  F#5 e | E5 e  D#5 e  D5 q.  C#5 s  D5 s  E5 s  D5 s  C#5 s  B4 s | A4 e  G#4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''3DC'BA}/8G''4G{3DC'BA}8G''4G{3GFED}/{EDC'B}{AGFE}{8D''C}{'3BA6G}8G-",
    "notes": "| D5 32nd  C5 32nd  B4 32nd  A4 32nd | G4 e  G5 q  D5 32nd  C5 32nd  B4 32nd  A4 32nd  G4 e  G5 q  G5 32nd  F#5 32nd  E5 32nd  D5 32nd | E5 32nd  D5 32nd  C5 32nd  B4 32nd  A4 32nd  G4 32nd  F#4 32nd  E4 32nd  D4 e  C5 e  B4 32nd  A4 32nd  G4 s  G4 e  rest e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "clav",
    "pae": "8''E/qq{6xDEF}r4.E{6nDC'B}{8A''AGF}/{8ExD}4.nD{6CD}{EDC'B}/",
    "notes": "| E5 e | D#5 s(g)  E5 s(g)  F#5 s(g)  E5 q.  D5 s  C#5 s  B4 s  A4 e  A5 e  G#5 e  F#5 e | E5 e  D#5 e  D5 q.  C#5 s  D5 s  E5 s  D5 s  C#5 s  B4 s |"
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
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/q6F{8E6DC}qC{'8B6AG}{6.G3A}8A-{''6FA}/{GE}{DF}{EC}{'B''D}q8D4C8-",
    "notes": "| C#5 s.  D5 32nd | F#5 s(g)  E5 e  D5 s  C#5 s  C#5 s(g)  B4 e  A4 s  G#4 s  G#4 s.  A4 32nd  A4 e  rest e  F#5 s  A5 s | G#5 s  E5 s  D5 s  F#5 s  E5 s  C#5 s  B4 s  D5 s  D5 e(g)  C#5 q  rest e |"
   }
  }
 },
 {
  "item": "HLNHS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "3/4",
   "voice": "pf",
   "pae": "{8.C6D}/2E4F/2D{8.E6D}/{8.C6E}4AA/q4A2G",
   "notes": "| C#4 e.  D4 s | E4 h  F#4 q | D4 h  E4 e.  D4 s | C#4 e.  E4 s  A4 q  A4 q | A4 q(g)  G#4 h |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S",
    "pae": "=1/44.6688-'AB''CD'B/{6''C'B}8A",
    "notes": "| rest | rest q  A4 q.  Bb4 s  C5 s  D5 e  Bb4 e | C5 s  Bb4 s  A4 e |",
    "text": "Dormono l'aure estive"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "S",
    "pae": "=1/44.6688-'AB''CD'B/{6''C'B}8A4-",
    "notes": "| rest | rest q  A4 q.  Bb4 s  C5 s  D5 e  Bb4 e | C5 s  Bb4 s  A4 e  rest q |",
    "text": "Dormono l'aure estive"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "b[B]",
    "time_signature": "c/",
    "voice": "T",
    "pae": "=1/4-,4.A6B'C8D,B/{'6C,B}8A",
    "notes": "| rest | rest q  A3 q.  Bb3 s  C4 s  D4 e  Bb3 e | C4 s  Bb3 s  A3 e |",
    "text": "Dormono l'aure estive"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "clav",
    "pae": "{8.6'CD}/2E4F/2D{8.6ED}/{CD}4AA/",
    "notes": "| C#4 e.  D4 s | E4 h  F#4 q | D4 h  E4 e.  D4 s | C#4 e.  D4 s  A4 q  A4 q |"
   }
  }
 },
 {
  "item": "BMCQF",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCG",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "8''E/{8.E6F8E}A-E/{8.E6F8E}B-D/{CDE}{FGA}/",
   "notes": "| E5 e | E5 e.  F#5 s  E5 e  A5 e  rest e  E5 e | E5 e.  F#5 s  E5 e  B5 e  rest e  D5 e | C#5 e  D5 e  E5 e  F#5 e  G#5 e  A5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "{8''CDC}4F8E/{ExCD}4D8-/{'GAG}4''D8C/",
    "notes": "| C5 e  D5 e  C5 e  F5 q  E5 e | E5 e  Db5 e  D5 e  D5 q  rest e | G4 e  A4 e  G4 e  D5 q  C5 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "6/8",
    "voice": "clav",
    "pae": "8''E/{8.68EFE}8A-E/{8.68EFE}8B-D/{CDE}{FGA}/",
    "notes": "| E5 e | E5 e.  F#5 s  E5 e  A5 e  rest e  E5 e | E5 e.  F#5 s  E5 e  B5 e  rest e  D5 e | C#5 e  D5 e  E5 e  F#5 e  G#5 e  A5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'4B''8C/4D8D4E8E/4.D'2B''8C/4D8D{EF}G/4E8D",
    "notes": "| B4 q  C5 e | D5 q  D5 e  E5 q  E5 e | D5 q.  B4 h  C5 e | D5 q  D5 e  E5 e  F#5 e  G5 e | E5 q  D5 e |",
    "text": "L'autre jour le biau Colas"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "''gA8{GFG}/4A8AgG{FED}/48GGAA/8{BGB}{'''DC''B}/4B8AgA{GFG}/4A8AgG{FED}/4G",
    "notes": "| A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q  G5 e  A5 q  A5 e | B5 e  G5 e  B5 e  D6 e  C6 e  B5 e | B5 q  A5 e  A5 e(g)  G5 e  F#5 e  G5 e | A5 q  A5 e  G5 e(g)  F#5 e  E5 e  D5 e | G5 q |"
   }
  }
 },
 {
  "item": "KLTJC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "vl",
   "pae": "{''6C'BA}{BGAB}{''CEDC}{D'B''CD}",
   "notes": "| C5 s  B4 s  A4 s  B4 s  G4 s  A4 s  B4 s  C5 s  E5 s  D5 s  C5 s  D5 s  B4 s  C5 s  D5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "'8{G''6C'B''CD}/{8ED}-/{FE}-/4Dqq{3EDCD}r{6EC}/{8ED}6-",
    "notes": "| G4 e  C5 s  B4 s  C5 s  D5 s | E5 e  D5 e  rest e | F5 e  E5 e  rest e | D5 q  E5 32nd(g)  D5 32nd(g)  C5 32nd(g)  D5 32nd(g)  E5 s  C5 s | E5 e  D5 e  rest s |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "S coro",
    "pae": "=4/1.G4FE/2FDEF/G1B4AG/2AFGA/",
    "notes": "| rest x4 bars | G4 w.  F#4 q  E4 q | F#4 h  D4 h  E4 h  F#4 h | G4 h  B4 w  A4 q  G4 q | A4 h  F#4 h  G4 h  A4 h |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org",
    "pae": "2''C4'BA/BGAB/''CEDC/D'B''CD/2E-/",
    "notes": "| C5 h  B4 q  A4 q | B4 q  G4 q  A4 q  B4 q | C5 q  E5 q  D5 q  C5 q | D5 q  B4 q  C5 q  D5 q | E5 h  rest h |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "{8'A6GF}{GEFG}{A''C'BA}{BGAB}/8''CC'BB8.A6G4G/",
    "notes": "| A4 e  G#4 s  F#4 s  G#4 s  E4 s  F#4 s  G#4 s  A4 s  C#5 s  B4 s  A4 s  B4 s  G#4 s  A4 s  B4 s | C#5 e  C#5 e  B4 e  B4 e  A4 e.  G#4 s  G#4 q |",
    "text": "Herr dir zu Lob Ehr' und Dank"
   }
  }
 },
 {
  "item": "KHQMK",
  "anonymous": {
   "clef": "C-3",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "a-vla",
   "pae": "{'8GGGG}{GGGG}/{GGGG}{F6GF}{8G,G}/",
   "notes": "| G4 e  G4 e  G4 e  G4 e  G4 e  G4 e  G4 e  G4 e | G4 e  G4 e  G4 e  G4 e  F#4 e  G4 s  F#4 s  G4 e  G3 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "i 1",
    "pae": "{6''D'FGA}{8D''A}!{3'''DC8.D}!f/!{3DC8.D}!f!{3''D3C8.D}!f/",
    "notes": "| D5 s  F#4 s  G4 s  A4 s  D4 e  A5 e  D6 32nd  C#6 32nd  D6 e.  D6 32nd  C#6 32nd  D6 e. | D6 32nd  C#6 32nd  D6 e.  D6 32nd  C#6 32nd  D6 e.  D5 32nd  C#5 32nd  D5 e.  D5 32nd  C#5 32nd  D5 e. |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'GG/''2C{'8B''C'B''C}/2G{8GFDF}/{FEDC}{'BA''FD}/",
    "notes": "| G4 q  G4 q | C5 h  B4 e  C5 e  B4 e  C5 e | G5 h  G5 e  F5 e  D5 e  F5 e | F5 e  E5 e  D5 e  C5 e  B4 e  A4 e  F5 e  D5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8''DDDD}{8''DDDD}/{8''DDDD}4CD/2.C4-//@3/4 {6D'DFA}{''D'DFA}4''D/",
    "notes": "| D5 e  D5 e  D5 e  D5 e  D5 e  D5 e  D5 e  D5 e | D5 e  D5 e  D5 e  D5 e  C#5 q  D5 q | C#5 h.  rest q | D5 s  D4 s  F#4 s  A4 s  D5 s  D4 s  F#4 s  A4 s  D5 q |"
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
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
