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
  "item": "KGPKP",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "6/8",
   "voice": "org",
   "pae": "{''8CEF}{GAB}/{AEF}{'''C''CbE}/{DBF}",
   "notes": "| C5 e  E5 e  F5 e  G5 e  A5 e  Bb5 e | A5 e  E5 e  F5 e  C6 e  C5 e  Eb5 e | D5 e  Bb5 e  F5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'4B''8C/4D8D4E8E/4.D'2B''8C/4D8D{EF}G/4E8D",
    "notes": "| B4 q  C5 e | D5 q  D5 e  E5 q  E5 e | D5 q.  B4 h  C5 e | D5 q  D5 e  E5 e  F#5 e  G5 e | E5 q  D5 e |",
    "text": "L'autre jour le biau Colas"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "ob 1",
    "pae": "{'8B''DE}4.F/{8FGF}4.F/{8FGF}{FGF}/",
    "notes": "| Bb4 e  D5 e  Eb5 e  F5 q. | F5 e  G5 e  F5 e  F5 q. | F5 e  G5 e  F5 e  F5 e  G5 e  F5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "''8{CEF}{GAB}/{AEF}{'''C''CbE}/{DBF}{EGB}/",
    "notes": "| C5 e  E5 e  F5 e  G5 e  A5 e  Bb5 e | A5 e  E5 e  F5 e  C6 e  C5 e  Eb5 e | D5 e  Bb5 e  F5 e  E5 e  G5 e  Bb5 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "vl",
    "pae": "4.G+{8GB''C}/2.D/4.E+{8EDC}/",
    "notes": "| G4 q.~  G4 e  B4 e  C5 e | D5 h. | E5 q.~  E5 e  D5 e  C5 e |"
   }
  }
 },
 {
  "item": "KWQNW",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "3/4",
   "voice": "fl",
   "pae": "4-8'{B''CD'B}/{''CECDEC}/4D2B+/4B2A/",
   "notes": "| rest q  Bb4 e  C5 e  D5 e  Bb4 e | C5 e  Eb5 e  C5 e  D5 e  Eb5 e  C5 e | D5 q  Bb5 h~ | Bb5 q  A5 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "6{,BABA}{B'CD,B}{'CDEC}/{xCDED}{DEFE}{EDnC,B}/",
    "notes": "| Bb3 s  A3 s  Bb3 s  A3 s  Bb3 s  C4 s  D4 s  Bb3 s  C4 s  D4 s  Eb4 s  C4 s | Db4 s  D4 s  Eb4 s  D4 s  D4 s  Eb4 s  F4 s  Eb4 s  Eb4 s  D4 s  C4 s  Bb3 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4-8{'AB''C'A}/{B''D'B''CD'B}/4''C2A+/4A2G/4AEF/",
    "notes": "| rest q  A4 e  B4 e  C#5 e  A4 e | B4 e  D5 e  B4 e  C#5 e  D5 e  B4 e | C#5 q  A5 h~ | A5 q  G#5 h | A5 q  E5 q  F#5 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "''4C8DE{6F3GA}6F/4D8-D{6FD}{FD}/{8.C'6A}''4C-/",
    "notes": "| C5 q  D5 e  E5 e  F5 s  G5 32nd  A5 32nd  F5 s | D5 q  rest e  D5 e  F5 s  D5 s  F5 s  D5 s | C5 e.  A4 s  C5 q  rest q |",
    "text": "Ah non lasciarmi bell'idol mio"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "''8qD{8.6C'B}2/''C8qD{8.6C'B}2/''C8qD{8.6C'B}8/''{CDEFGA}/8qG4F{8FE}{8.6DxC}2/D8qE{8.6DxC}2/D8qE{8.6DnC}/{8C'B}",
    "notes": "| D5 e(g)  C5 e.  B4 s | C5 h  D5 e(g)  C5 e.  B4 s | C5 h  D5 e(g)  C5 e.  B4 s | C5 e  D5 e  E5 e  F5 e  G5 e  A5 e | G5 e(g)  F5 q  F5 e  E5 e  D5 e.  C#5 s | D5 h  E5 e(g)  D5 e.  C#5 s | D5 h  E5 e(g)  D5 e.  C5 s | C5 e  B4 e |"
   }
  }
 },
 {
  "item": "FKNQL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "3/4",
   "voice": "treble",
   "pae": "{''8ExD}4.E8F/{8xDxC}'4.B''8E/{8C'B}''4CD/",
   "notes": "| E5 e  D#5 e  E5 q.  F#5 e | D#5 e  C#5 e  B4 q.  E5 e | C5 e  B4 e  C5 q  D5 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "treble",
    "pae": "{''8.A6xG}4.A8B/{8xGxF}4.E8A/{8FE}4FG/",
    "notes": "| A5 e.  G#5 s  A5 q.  B5 e | G#5 e  F#5 e  E5 q.  A5 e | F5 e  E5 e  F5 q  G5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "3/4",
    "voice": "S coro",
    "pae": "4''C8{ED}{C'B}/2A4A/B8{''DC}{'BA}/4GAB/",
    "notes": "| C5 q  Eb5 e  Db5 e  C5 e  Bb4 e | Ab4 h  Ab4 q | Bb4 q  Db5 e  C5 e  Bb4 e  Ab4 e | G4 q  Ab4 q  Bb4 q |",
    "text": "Zu seiner Ehre zu seinem Ruhme"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl",
    "pae": "4A/{8.''D6xC}4.D6-E/{8.xC6'nB}4.A6-''D/{8.'B6A}4.B6-''C/{8.'A6''C8.F6E}4F/8-6-D4.'G6F/2F4-",
    "notes": "| A4 q | D5 e.  Db5 s  D5 q.  rest s  E5 s | Db5 e.  B4 s  A4 q.  rest s  D5 s | Bb4 e.  A4 s  Bb4 q.  rest s  C5 s | A4 e.  C5 s  F5 e.  E5 s  F5 q | rest e  rest s  D5 s  G4 q.  F4 s | F4 h  rest q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "i",
    "pae": "{'8B''CD'BAG}/''2D{8EF}/4GFEt/{8D'B}4G-/",
    "notes": "| B4 e  C5 e  D5 e  B4 e  A4 e  G4 e | D5 h  E5 e  F#5 e | G5 q  F#5 q  E5 q | D5 e  B4 e  G4 q  rest q |",
    "text": "[Lovely nymph assuage my anguish]"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
