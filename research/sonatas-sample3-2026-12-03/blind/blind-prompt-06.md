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
  "item": "XTKWZ",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "cemb",
   "pae": "{8'DFAF}{''D'FAF}/{DAFA}{GAFA}/{EA''C'A}{''E'A''C'A}/",
   "notes": "| D4 e  F#4 e  A4 e  F#4 e  D5 e  F#4 e  A4 e  F#4 e | D4 e  A4 e  F#4 e  A4 e  G4 e  A4 e  F#4 e  A4 e | E4 e  A4 e  C#5 e  A4 e  E5 e  A4 e  C#5 e  A4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{6''C'A}/q8G8F4F{6''C'A}q8G8F4F6-''C/{8C6.'A3''C}{8C6.'A3''C}({6''CDE})({FED}){8.C6'C}/",
    "notes": "| C5 s  A4 s | G4 e(g)  F4 e  F4 q  C5 s  A4 s  G4 e(g)  F4 e  F4 q  rest s  C5 s | C5 e  A4 s.  C5 32nd  C5 e  A4 s.  C5 32nd  C5 s(3:2)  D5 s(3:2)  E5 s(3:2)  F5 s(3:2)  E5 s(3:2)  D5 s(3:2)  C5 e.  C4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{'8DFAF}{''D'FAF}/{DAFA}{GAFA}/{EA''C'A}{''E'A''C'A}/{EAGA}{FAEA}/",
    "notes": "| D4 e  F#4 e  A4 e  F#4 e  D5 e  F#4 e  A4 e  F#4 e | D4 e  A4 e  F#4 e  A4 e  G4 e  A4 e  F#4 e  A4 e | E4 e  A4 e  C#5 e  A4 e  E5 e  A4 e  C#5 e  A4 e | E4 e  A4 e  G4 e  A4 e  F#4 e  A4 e  E4 e  A4 e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "S",
    "pae": "=2/2.''E8'B''E/2.Gqq6Fr8E6{DC}/8'{BA}4A2-/1-/2''F4.8DF/2A8{AF}{D'A}/{AG}4G-",
    "notes": "| rest x2 bars | Eb5 h.  Bb4 e  Eb5 e | G5 h.  F5 s(g)  Eb5 e  D5 s  C5 s | Bb4 e  Ab4 e  Ab4 q  rest h | rest w | F5 h  D5 q.  F5 e | Ab5 h  Ab5 e  F5 e  D5 e  Ab4 e | Ab4 e  G4 e  G4 q  rest q |",
    "text": "Salve Salve Regina mater misericordie"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''C/2E4CE/2G4E'''C/''AFDG/E--{6FEDC}/",
    "notes": "| C5 q | E5 h  C5 q  E5 q | G5 h  E5 q  C6 q | A5 q  F5 q  D5 q  G5 q | E5 q  rest q  rest q  F5 s  E5 s  D5 s  C5 s |"
   }
  }
 },
 {
  "item": "FJGNB",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "xF",
   "time_signature": "6/8",
   "voice": "cemb",
   "pae": "8'D/4G8G{GAG}/q8G48FGAD/AA{8ABA}/48GABD/''DD{8DC'B}/{''CDE}4E8E/{DGD}{DC'B}/q8B48AAAD/4G8G",
   "notes": "| D4 e | G4 q  G4 e  G4 e  A4 e  G4 e | G4 e(g)  F#4 q  G4 e  A4 q  D4 e | A4 q  A4 e  A4 e  B4 e  A4 e | G4 q  A4 e  B4 q  D4 e | D5 q  D5 e  D5 e  C5 e  B4 e | C5 e  D5 e  E5 e  E5 q  E5 e | D5 e  G5 e  D5 e  D5 e  C5 e  B4 e | B4 e(g)  A4 q  A4 e  A4 q  D4 e | G4 q  G4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": ",8A/'4D8D{D6EDCD}/8{EEE}4E8,A/4'E8E{E6FEDE}/8{FDD}4D",
    "notes": "| A3 e | D4 q  D4 e  D4 e  E4 s  D4 s  C#4 s  D4 s | E4 e  E4 e  E4 e  E4 q  A3 e | E4 q  E4 e  E4 e  F#4 s  E4 s  D4 s  E4 s | F#4 e  D4 e  D4 e  D4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "''8C/4F8C{C'B}A/4.G4G8B/{A''D}C{'BA}G/4.F",
    "notes": "| C5 e | F5 q  C5 e  C5 e  Bb4 e  A4 e | G4 q.  G4 q  Bb4 e | A4 e  D5 e  C5 e  Bb4 e  A4 e  G4 e | F4 q. |",
    "text": "Toujours de tes rigueurs"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "'8D/4G8G{GAG}/q8G4F8G4A8D/4A8A{ABA}/4G8A4B8D/",
    "notes": "| D4 e | G4 q  G4 e  G4 e  A4 e  G4 e | G4 e(g)  F#4 q  G4 e  A4 q  D4 e | A4 q  A4 e  A4 e  B4 e  A4 e | G4 q  A4 e  B4 q  D4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'8G/''4D8E4D8C/'8.B6A8B8.G6A8B/''8.C6D8C'8.B6A8G/4.A+4A",
    "notes": "| G4 e | D5 q  E5 e  D5 q  C5 e | B4 e.  A4 s  B4 e  G4 e.  A4 s  B4 e | C5 e.  D5 s  C5 e  B4 e.  A4 s  G4 e | A4 q.~  A4 q |",
    "text": "Que Colin est joli"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
