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
  "item": "QNWCM",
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
    "voice": "vl 1",
    "pae": "{8''DDDD}{8''DDDD}/{8''DDDD}4CD/2.C4-//@3/4 {6D'DFA}{''D'DFA}4''D/",
    "notes": "| D5 e  D5 e  D5 e  D5 e  D5 e  D5 e  D5 e  D5 e | D5 e  D5 e  D5 e  D5 e  C#5 q  D5 q | C#5 h.  rest q | D5 s  D4 s  F#4 s  A4 s  D5 s  D4 s  F#4 s  A4 s  D5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "i 1",
    "pae": "{6''D'FGA}{8D''A}!{3'''DC8.D}!f/!{3DC8.D}!f!{3''D3C8.D}!f/",
    "notes": "| D5 s  F#4 s  G4 s  A4 s  D4 e  A5 e  D6 32nd  C#6 32nd  D6 e.  D6 32nd  C#6 32nd  D6 e. | D6 32nd  C#6 32nd  D6 e.  D6 32nd  C#6 32nd  D6 e.  D5 32nd  C#5 32nd  D5 e.  D5 32nd  C#5 32nd  D5 e. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'GG/''2C{'8B''C'B''C}/2G{8GFDF}/{FEDC}{'BA''FD}/",
    "notes": "| G4 q  G4 q | C5 h  B4 e  C5 e  B4 e  C5 e | G5 h  G5 e  F5 e  D5 e  F5 e | F5 e  E5 e  D5 e  C5 e  B4 e  A4 e  F5 e  D5 e |"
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
  "item": "XBSVW",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "n",
   "time_signature": "c/",
   "voice": "org",
   "pae": ",6-D/4D,,bBA,F/{8G6FG}{8A,,A}4,D'D+/8DC4,B{'866CC,bB}4A/{8B6BA}4G",
   "notes": "| rest s  D3 s | D3 q  A#2 q  A2 q  F3 q | G3 e  F3 s  G3 s  A3 e  A2 e  D3 q  D4 q~ | D4 e  C4 e  B3 q  C4 e  C4 s  A#3 s  A3 q | B3 e  B3 s  A3 s  G3 q |"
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
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C2C4C+/C2C4C+/C{8.Dt3CD}4E{,6G'CEG}/8qG4.F{6GF}",
    "notes": "| C4 q  C4 h  C4 q~ | C4 q  C4 h  C4 q~ | C4 q  D4 e.  C4 32nd  D4 32nd  E4 q  G3 s  C4 s  E4 s  G4 s | G4 e(g)  F4 q.  G4 s  F4 s |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "b",
    "pae": "6-,D/4D,,bBA,F/{8G6FG}{8A,,A}4,D'D",
    "notes": "| rest s  D3 s | D3 q  A#2 q  A2 q  F3 q | G3 e  F3 s  G3 s  A3 e  A2 e  D3 q  D4 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6'FGFG}{AbBAB}{''CDCD}{CDCD}/{CDCD}",
    "notes": "| F4 s  G4 s  F4 s  G4 s  A4 s  A#4 s  A4 s  A#4 s  C5 s  D5 s  C5 s  D5 s  C5 s  D5 s  C5 s  D5 s | C5 s  D5 s  C5 s  D5 s |"
   }
  }
 },
 {
  "item": "DJHFV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "4/2",
   "voice": "org",
   "pae": "1-2'FB/4AFGC4.F6{ED}4C,B/",
   "notes": "| rest w  F4 h  Bb4 h | A4 q  F4 q  G4 q  C4 q  F4 q.  E4 s  D4 s  C4 q  Bb3 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCGD",
    "time_signature": "c/",
    "voice": "vl solo",
    "pae": "{8''EGB'B}{''E'E}-B/{''EEEE}{ED}-'B/{''C'AE''C}{'BGEB}/{''C'AE''C}{'BGEB}/",
    "notes": "| E5 e  G#5 e  B5 e  B4 e  E5 e  E4 e  rest e  B4 e | E5 e  E5 e  E5 e  E5 e  E5 e  D#5 e  rest e  B4 e | C#5 e  A4 e  E4 e  C#5 e  B4 e  G#4 e  E4 e  B4 e | C#5 e  A4 e  E4 e  C#5 e  B4 e  G#4 e  E4 e  B4 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "V",
    "pae": "=34/!{(8'A''DC)}{('BAG)}!f/{(ABA)}{(EFE)}{(ABA)}{(B''C'B)}/",
    "notes": "| rest x34 bars | A4 e(3:2)  D5 e(3:2)  C#5 e(3:2)  B4 e(3:2)  A4 e(3:2)  G#4 e(3:2)  A4 e(3:2)  D5 e(3:2)  C#5 e(3:2)  B4 e(3:2)  A4 e(3:2)  G#4 e(3:2) | A4 e(3:2)  B4 e(3:2)  A4 e(3:2)  E4 e(3:2)  F#4 e(3:2)  E4 e(3:2)  A4 e(3:2)  B4 e(3:2)  A4 e(3:2)  B4 e(3:2)  C#5 e(3:2)  B4 e(3:2) |",
    "text": "Pour un coeur volage"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "org",
    "pae": "1-2'FB/4AFGC4.F6{ED}4C,B/",
    "notes": "| rest w  F4 h  Bb4 h | A4 q  F4 q  G4 q  C4 q  F4 q.  E4 s  D4 s  C4 q  Bb3 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "2-8.-6A{8.6''DF}/8A-'''D-D-G-/F-D-''A-F-/D-'A-F-D-/1D/Et{6qD6qE}/8F-",
    "notes": "| rest h  rest e.  A4 s  D5 e.  F#5 s | A5 e  rest e  D6 e  rest e  D6 e  rest e  G6 e  rest e | F#6 e  rest e  D6 e  rest e  A5 e  rest e  F#5 e  rest e | D5 e  rest e  A4 e  rest e  F#4 e  rest e  D4 e  rest e | D4 w | E4 w  D4 s(g)  E4 s(g) | F#4 e  rest e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
