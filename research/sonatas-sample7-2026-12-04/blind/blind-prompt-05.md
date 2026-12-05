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

## Your batch file (batch_05.json)

```json
[
 {
  "item": "ZRMFS",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "bc",
   "pae": "=4/8-,E4F8-{6ED}{8CD}/{E,,A}{,C6DC},,4B,E/,,A{8A,D}{EDE,,E}/4A",
   "notes": "| rest x4 bars | rest e  E3 e  F#3 q  rest e  E3 s  D3 s  C#3 e  D3 e | E3 e  A2 e  C#3 e  D3 s  C#3 s  B2 q  E3 q | A2 q  A2 e  D3 e  E3 e  D3 e  E3 e  E2 e | A2 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "T 1",
    "pae": "4'B/2''E4E{8FG}/{GF}ED4E8-'B/''C'B4--",
    "notes": "| Bb4 q | Eb5 h  Eb5 q  F5 e  G5 e | G5 e  F5 e  Eb5 e  D5 e  Eb5 q  rest e  Bb4 e | C5 e  Bb4 e  rest q  rest q |",
    "text": "Die Welt scheint zur Freude gemacht"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4.'G8A{B''C}4D+/{8DC'BA}4G''D/{8EDC'B}{''CD}4E/1D+/D/",
    "notes": "| G4 q.  A4 e  B4 e  C5 e  D5 q~ | D5 e  C5 e  B4 e  A4 e  G4 q  D5 q | E5 e  D5 e  C5 e  B4 e  C5 e  D5 e  E5 q | D5 w~ | D5 w |",
    "text": "Regna terrae, cantate Deo"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4F8-F4E8-D/{CCDD}{EFFF}/{FFFF}{FEBB}/",
    "notes": "| F#4 q  rest e  F#4 e  E4 q  rest e  D4 e | C#4 e  C#4 e  D4 e  D4 e  E4 e  F#4 e  F#4 e  F#4 e | F#4 e  F#4 e  F#4 e  F#4 e  F#4 e  E4 e  B4 e  B4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8-''E4F8-{6ED}{8CD}/{E'A}{''C6DC}{'8B''6CD}{EDC'B}/",
    "notes": "| rest e  E5 e  F#5 q  rest e  E5 s  D5 s  C#5 e  D5 e | E5 e  A4 e  C#5 e  D5 s  C#5 s  B4 e  C#5 s  D5 s  E5 s  D5 s  C#5 s  B4 s |"
   }
  }
 },
 {
  "item": "MFLLP",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "org",
   "pae": "4-6{''DEF}{GBAG}{A'''C''BA}/{BGAF}8{GD}",
   "notes": "| rest q  D5 s  E5 s  F#5 s  G5 s  B5 s  A5 s  G5 s  A5 s  C6 s  B5 s  A5 s | B5 s  G5 s  A5 s  F#5 s  G5 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4-8{''CC}{'BG''DD}/4ED{8C'6BA}{8BG}/{AB''CE}4.D8D4/C",
    "notes": "| rest q  C5 e  C5 e  B4 e  G4 e  D5 e  D5 e | E5 q  D5 q  C5 e  B4 s  A4 s  B4 e  G4 e | A4 e  B4 e  C5 e  E5 e  D5 q.  D5 e | C5 q |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "V",
    "pae": "=14/1-/8-,CCDE6-EEEEF/8AG4-2-/8-F6GDGB'8D6-,GGGFD/4C4-2-/",
    "notes": "| rest x14 bars | rest w | rest e  C3 e  C3 e  D3 e  E3 e  rest s  E3 s  E3 s  E3 s  E3 s  F3 s | A3 e  G3 e  rest q  rest h | rest e  F3 e  G3 s  D3 s  G3 s  B3 s  D4 e  rest s  G3 s  G3 s  G3 s  F3 s  D3 s | C3 q  rest q  rest h |",
    "text": "Wir sind schon da beendigt ist die Reise"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4.G6-A{8.F6F}{8.G6G}/4.E6-F{8.D6D}{8.E6E}/4.C6-D{'8.B6G}{''8.G6C}/2F",
    "notes": "| G5 q.  rest s  A5 s  F5 e.  F5 s  G5 e.  G5 s | E5 q.  rest s  F5 s  D5 e.  D5 s  E5 e.  E5 s | C5 q.  rest s  D5 s  B4 e.  G4 s  G5 e.  C5 s | F5 h |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "org",
    "pae": "'4G/6{GDEF}{GBAG}{A''C'BA}/{BAGA}{B''DC'B}{''C'BAG}/{AGFG}{A''C'BA}{BAGF}/",
    "notes": "| G4 q | G4 s  D4 s  E4 s  F#4 s  G4 s  B4 s  A4 s  G4 s  A4 s  C5 s  B4 s  A4 s | B4 s  A4 s  G4 s  A4 s  B4 s  D5 s  C5 s  B4 s  C5 s  B4 s  A4 s  G4 s | A4 s  G4 s  F#4 s  G4 s  A4 s  C5 s  B4 s  A4 s  B4 s  A4 s  G4 s  F#4 s |"
   }
  }
 },
 {
  "item": "GDWLR",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": "4''D{6C'BAG}/{6''C33C'B}{''6CD}4E/8{'AA}{A''D}/",
   "notes": "| D5 q  C5 s  B4 s  A4 s  G4 s | C5 s  C5 32nd  B4 32nd  C5 s  D5 s  E5 q | A4 e  A4 e  A4 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": "4''Ct4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}4(6-{CDEFG};6)/8{FtE}{EtD}/{6.Ct3'B8''C}6-'{G''CE}/8{D'D}{EF}/",
    "notes": "| C5 q  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s(6:2)  C5 s(6:2)  D5 s(6:2)  E5 s(6:2)  F5 s(6:2)  G5 s(6:2) | F5 e  E5 e  E5 e  D5 e | C5 s.  B4 32nd  C5 e  rest s  G4 s  C5 s  E5 s | D5 e  D4 e  E4 e  F4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''EC}/{8'BA}8-{6''FD}/{8C'B}-{6''BA}/{AGGF}{FEED}/",
    "notes": "| E5 s  C#5 s | B4 e  A4 e  rest e  F#5 s  D5 s | C#5 e  B4 e  rest e  B5 s  A5 s | A5 s  G#5 s  G#5 s  F#5 s  F#5 s  E5 s  E5 s  D5 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "cl 1",
    "pae": "4''F{6EDC'B}/{6''Eq8F3ED}{6EF}4G/{8CCCF}/{ED}4C/",
    "notes": "| F5 q  Eb5 s  D5 s  C5 s  Bb4 s | Eb5 s  F5 e(g)  Eb5 32nd  D5 32nd  Eb5 s  F5 s  G5 q | C5 e  C5 e  C5 e  F5 e | Eb5 e  D5 e  C5 q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "S",
    "pae": "=15/4-8-''F/({6FED})8D({6DC'B})8B/g''F({6EDC})8C-C/({6DFE})({EGF})({FGF})",
    "notes": "| rest x15 bars | rest q  rest e  F5 e | F5 s(3:2)  Eb5 s(3:2)  D5 s(3:2)  D5 e  D5 s(3:2)  C5 s(3:2)  Bb4 s(3:2)  Bb4 e | F5 e(g)  Eb5 s(3:2)  D5 s(3:2)  C5 s(3:2)  C5 e  rest e  C5 e | D5 s(3:2)  F5 s(3:2)  Eb5 s(3:2)  Eb5 s(3:2)  G5 s(3:2)  F5 s(3:2)  F5 s(3:2)  G5 s(3:2)  F5 s(3:2) |",
    "text": "Sospiri del cor mio"
   }
  }
 },
 {
  "item": "GRDWT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "cemb",
   "pae": "{''6GFED}{C'BAG}q4G2A/{''6FExDxC}{'BAGF}q4F2G/",
   "notes": "| G5 s  F#5 s  E5 s  D5 s  C5 s  B4 s  A4 s  G4 s  G4 q(g)  A4 h | F#5 s  E5 s  D#5 s  C#5 s  B4 s  A4 s  G4 s  F#4 s  F#4 q(g)  G4 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{6''GFED}{C'BAG}q4G2A/{6''FExDxC}{'BAGF}q4F2G/",
    "notes": "| G5 s  F#5 s  E5 s  D5 s  C5 s  B4 s  A4 s  G4 s  G4 q(g)  A4 h | F#5 s  E5 s  D#5 s  C#5 s  B4 s  A4 s  G4 s  F#4 s  F#4 q(g)  G4 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "V",
    "pae": "8-''E6{GF}{ED}/{C'B}{AG}8.A6B8Gq8F8E8G6FE/4B",
    "notes": "| rest e  E5 e  G5 s  F#5 s  E5 s  D5 s | C5 s  B4 s  A4 s  G4 s  A4 e.  B4 s  G4 e  F#4 e(g)  E4 e  G4 e  F#4 s  E4 s | B4 q |",
    "text": "Amour dans ce séjour aimable"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "8''C/4FF6{FEDC}{'BAGF}/8{''EFGF}4E-/",
    "notes": "| C5 e | F5 q  F5 q  F5 s  E5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  F4 s | E5 e  F5 e  G5 e  F5 e  E5 q  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4G/''C{3qDqC'qB}''{8.C6D}4E{3qFqEqD}{8.E6F}/4G2G8{AB}/'''C''{BA}{GF}{ED}C/4.D6{EF}4E8-'E/",
    "notes": "| G4 q | C5 q  D5 32nd(g)  C5 32nd(g)  B4 32nd(g)  C5 e.  D5 s  E5 q  F5 32nd(g)  E5 32nd(g)  D5 32nd(g)  E5 e.  F5 s | G5 q  G5 h  A5 e  B5 e | C6 e  B5 e  A5 e  G5 e  F5 e  E5 e  D5 e  C5 e | D5 q.  E5 s  F5 s  E5 q  rest e  E4 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
