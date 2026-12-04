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
  "item": "TNWQD",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "8''{EDCD}{DFED}/{CDED}{C'BAxG}/{AB''CD}{EFxGA}/{xGABA}{GFExD}/E",
   "notes": "| E5 e  D5 e  C#5 e  D5 e  D5 e  F#5 e  E5 e  D5 e | C#5 e  D5 e  E5 e  D5 e  C#5 e  B4 e  A4 e  G#4 e | A4 e  B4 e  C#5 e  D5 e  E5 e  F#5 e  G#5 e  A5 e | G#5 e  A5 e  B5 e  A5 e  G#5 e  F#5 e  E5 e  D#5 e | E5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'4C8-{3'CDEF}4G8.-3{GAB}/{''8CC'BA}4G4-/,4A8-{3AB'CD}'4E8.-3{EFG}/",
    "notes": "| C4 q  rest e  C4 32nd  D4 32nd  E4 32nd  F4 32nd  G4 q  rest e.  G4 32nd  A4 32nd  B4 32nd | C5 e  C5 e  B4 e  A4 e  G4 q  rest q | A3 q  rest e  A3 32nd  B3 32nd  C4 32nd  D4 32nd  E4 q  rest e.  E4 32nd  F4 32nd  G4 32nd |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "'2D+{8D6ExF}{GAB''xC}/8D4A'''D''A8xF/4G^'B^D''4.G{6xFG}{8AG}/xF4A'''D''A8F/4G^'B^D",
    "notes": "| D4 h~  D4 e  E4 s  F#4 s  G4 s  A4 s  B4 s  C#5 s | D5 e  A5 q  D6 q  A5 q  F#5 e | [G5 B4 D4] q  G5 q.  F#5 s  G5 s  A5 e  G5 e | F#5 e  A5 q  D6 q  A5 q  F#5 e | [G5 B4 D4] q |"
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
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "4-'AB/qq6ABr4''C{8'BAGF}/4''DEF/qq6'ABr4''C{8'BAGF}/4GAB//",
    "notes": "| rest q  A4 q  Bb4 q | A4 s(g)  Bb4 s(g)  C5 q  Bb4 e  A4 e  G4 e  F4 e | D5 q  E5 q  F5 q | A4 s(g)  Bb4 s(g)  C5 q  Bb4 e  A4 e  G4 e  F4 e | G4 q  A4 q  Bb4 q |"
   }
  }
 },
 {
  "item": "FTTZD",
  "anonymous": {
   "clef": "F-4",
   "key_signature": "bBEA",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": ",8{EEEE}/{EE,,BB}/{,EGA}-/8.-6A{8B,,B}/",
   "notes": "| Eb3 e  Eb3 e  Eb3 e  Eb3 e | Eb3 e  Eb3 e  Bb2 e  Bb2 e | Eb3 e  G3 e  Ab3 e  rest e | rest e.  Ab3 s  Bb3 e  Bb2 e |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vlne",
    "pae": "{8,EEEE}/{EE,,BB}/{,EGA}-/8.-6A{8B,,B}/{8,EEEE}/",
    "notes": "| Eb3 e  Eb3 e  Eb3 e  Eb3 e | Eb3 e  Eb3 e  Bb2 e  Bb2 e | Eb3 e  G3 e  Ab3 e  rest e | rest e.  Ab3 s  Bb3 e  Bb2 e | Eb3 e  Eb3 e  Eb3 e  Eb3 e |"
   },
   "B": {
    "clef": "F-4",
    "key_signature": "bBE",
    "time_signature": "2/4",
    "voice": "B",
    "pae": "=11/4,B8'DE/4.F6,F4F/,B8'DE/4.F6,F4F/",
    "notes": "| rest x11 bars | Bb3 q  D4 e  Eb4 e | F4 q.  F3 s  F3 q | Bb3 q  D4 e  Eb4 e | F4 q.  F3 s  F3 q |",
    "text": "Oh che sproposito"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "cemb",
    "pae": ",8{EEEE}/{EE,,BB}/{,EGA}-/",
    "notes": "| Eb3 e  Eb3 e  Eb3 e  Eb3 e | Eb3 e  Eb3 e  Bb2 e  Bb2 e | Eb3 e  G3 e  Ab3 e  rest e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "'{8E,B'E,B}/4.'E8B/{B''C'BA}/4AG/{8E,B'E,B}/4.8'EG/{8GAGF}/4FE",
    "notes": "| Eb4 e  Bb3 e  Eb4 e  Bb3 e | Eb4 q.  Bb4 e | Bb4 e  C5 e  Bb4 e  Ab4 e | Ab4 q  G4 q | Eb4 e  Bb3 e  Eb4 e  Bb3 e | Eb4 q.  G4 e | G4 e  Ab4 e  G4 e  F4 e | F4 q  Eb4 q |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
