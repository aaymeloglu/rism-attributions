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

## Your batch file (batch_08.json)

```json
[
 {
  "item": "TWMVD",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "Bass",
   "pae": ",4D'D2xC/4D,D2E/xF4G,,G/,DC,,2B/",
   "notes": "| D3 q  D4 q  Db4 h | D4 q  D3 q  E3 h | Gb3 h  G3 q  G2 q | D3 q  C3 q  Bb2 h |"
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
    "key_signature": "n",
    "time_signature": "c",
    "voice": "pf",
    "pae": "{6,GAB}/2'C4.C8C/''2.C8-6-{6,GAB}/2.'C4.C8C/2.''E4-/4'GAB''C/",
    "notes": "| G3 s  A3 s  B3 s | C4 h  C4 q.  C4 e | C5 h.  rest e  rest s  G3 s  A3 s  B3 s | C4 h.  C4 q.  C4 e | E5 h.  rest q | G4 q  A4 q  B4 q  C5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl princ",
    "pae": "'4B{6,B'CDE}4.F8E/{DF}{B''D}'4.F8E/{DF}{B''D}2F/gF{8E6DC}'2G4A/''gC{'8B6AG}4.F{8B''DF}/",
    "notes": "| Bb4 q  Bb3 s  C4 s  D4 s  Eb4 s  F4 q.  Eb4 e | D4 e  F4 e  Bb4 e  D5 e  F4 q.  Eb4 e | D4 e  F4 e  Bb4 e  D5 e  F5 h | F5 e(g)  Eb5 e  D5 s  C5 s  G4 h  A4 q | C5 e(g)  Bb4 e  A4 s  G4 s  F4 q.  Bb4 e  D5 e  F5 e |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "org (=bc)",
    "pae": "8,C4'C8,B4'C{,C6DE}/{8,F,,F}{6,FGAnB}{8'C,CDB}/",
    "notes": "| C3 e  C4 q  B3 e  C4 q  C3 q  D3 s  E3 s | F3 e  F2 e  F3 s  G3 s  A3 s  B3 s  C4 e  C3 e  D3 e  B3 e |"
   }
  }
 },
 {
  "item": "PVGPJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c",
   "voice": "fl",
   "pae": "''4F-E-/F-2-/'''1C+/C+/4.C''8A'''{C''BAG}/4F-2-/",
   "notes": "| F5 q  rest q  E5 q  rest q | F5 q  rest q  rest h | C6 w~ | C6 w~ | C6 q.  A5 e  C6 e  Bb5 e  A5 e  G5 e | F5 q  rest q  rest h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/8",
    "voice": "V",
    "pae": "8-/4.-/4.-/4(-)'8E/8.A6G8A/''EC",
    "notes": "| rest e | rest q. | rest q. | rest q  E4 e | A4 e.  G#4 s  A4 e | E5 e  C#5 e |",
    "text": "Keen Graff is so breet un keen Müer so hoch"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "org",
    "pae": "2''G4''E4.''G8''F4''E2''D/''C4-4''C+''C''D''E8''{D''C}/4'B2''C4'B1''C/2''G4''E''G+''G8''{F''E}2''D/",
    "notes": "| G5 h  E5 q  G5 q.  F5 e  E5 q  D5 h | C5 h  rest q  C5 q~  C5 q  D5 q  E5 q  D5 e  C5 e | B4 q  C5 h  B4 q  C5 w | G5 h  E5 q  G5 q~  G5 q  F5 e  E5 e  D5 h |",
    "text": "Quasi lucido specchio"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl",
    "pae": "4''F4-E4-/F4-2-/1'''C+/C+/4.C8''A{'''C''BAG}/4F4-2-/",
    "notes": "| F5 q  rest q  E5 q  rest q | F5 q  rest q  rest h | C6 w~ | C6 w~ | C6 q.  A5 e  C6 e  Bb5 e  A5 e  G5 e | F5 q  rest q  rest h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/8",
    "voice": "V",
    "pae": "8-/=1/=1/4(-)'8E/8.A6G8A/''EC",
    "notes": "| rest e | rest | rest | rest q  E4 e | A4 e.  G#4 s  A4 e | E5 e  C#5 e |",
    "text": "Keen Graff is so breet un keen Müer so hoch"
   }
  }
 },
 {
  "item": "NPMDH",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "treble",
   "pae": "'8B/{6GFE''E}{8.F6G}4xD6-{6GGF}/{6FEED}{6DCC'B}{6BAAG}{6G''GFE}/",
   "notes": "| B4 e | G4 s  F#4 s  E4 s  E5 s  F#5 e.  G5 s  D#5 q  rest s  G5 s  G5 s  F#5 s | F#5 s  E5 s  E5 s  D5 s  D5 s  C5 s  C5 s  B4 s  B4 s  A4 s  A4 s  G4 s  G4 s  G5 s  F#5 s  E5 s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl1 conc",
    "pae": "{8''G6FbE}{DC'BA}{GAB''C}{DExFG}/{8xFD}6-{GnFG}{bEDC'B}{8A''F}/{D,B}",
    "notes": "| G5 e  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s  G4 s  A4 s  Bb4 s  C5 s  D5 s  Eb5 s  Gb5 s  G5 s | Gb5 e  D5 e  rest s  G5 s  F5 s  G5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 e  F5 e | D5 e  Bb3 e |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4A/{8.''D6xC}4.D6-E/{8.xC6'nB}4.A6-''D/{8.'B6A}4.B6-''C/{8.'A6''C8.F6E}4F/8-6-D4.'G6F/2F4-",
    "notes": "| A4 q | D5 e.  Db5 s  D5 q.  rest s  E5 s | Db5 e.  B4 s  A4 q.  rest s  D5 s | Bb4 e.  A4 s  Bb4 q.  rest s  C5 s | A4 e.  C5 s  F5 e.  E5 s  F5 q | rest e  rest s  D5 s  G4 q.  F4 s | F4 h  rest q |"
   },
   "C": {
    "clef": "C-3",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "A",
    "pae": "=37/'8{AG}2F/8{FE}2D/''D8{C'B}/4BA'D/''D8{C'B}/4BA-/",
    "notes": "| rest x37 bars | A4 e  G4 e  F#4 h | F#4 e  E4 e  D4 h | D5 h  C#5 e  B4 e | B4 q  A4 q  D4 q | D5 q  C#5 e  B4 e | B4 q  A4 q  rest q |",
    "text": "Nel tuo dono io veggo assai"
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
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
