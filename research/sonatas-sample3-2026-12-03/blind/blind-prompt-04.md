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

## Your batch file (batch_04.json)

```json
[
 {
  "item": "SHFFL",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "vla d'amore",
   "pae": "1'F/4FFED/1G+/4GEDC/{8,A'FDF}{,A'FDF}/{,A'GEG}{,A'GEG}/1F/G/4F-",
   "notes": "| F#4 w | F#4 q  F#4 q  E4 q  D4 q | G4 w~ | G4 q  E4 q  D4 q  C#4 q | A3 e  F#4 e  D4 e  F#4 e  A3 e  F#4 e  D4 e  F#4 e | A3 e  G4 e  E4 e  G4 e  A3 e  G4 e  E4 e  G4 e | F#4 w | G4 w | F#4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "B",
    "pae": "=7/2-8-,F/4.F8FED/2G+8G-/2-8-E/2A",
    "notes": "| rest x7 bars | rest h  rest e  F#3 e | F#3 q.  F#3 e  E3 e  D3 e | G3 h~  G3 e  rest e | rest h  rest e  E3 e | A3 h |",
    "text": "Sognai che un'innocente fanciulla"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "S 1",
    "pae": "2-4-B/BBB8AG/''4.C'8A4F",
    "notes": "| rest h  rest q  B4 q | B4 q  B4 q  B4 q  A4 e  G4 e | C5 q.  A4 e  F#4 q |",
    "text": "Wohin habt ihr ihn getragen"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "''4E8E{ED}C/4.FD/4G8-4-8-/",
    "notes": "| E5 q  E5 e  E5 e  D5 e  C5 e | F5 q.  D5 q. | G5 q  rest e  rest q  rest e |",
    "text": "Kyrie, eleison Christe eleison Kyrie eleison"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "'8D/4G8G{GAG}/q8G4F8G4A8D/4A8A{ABA}/4G8A4B8D/",
    "notes": "| D4 e | G4 q  G4 e  G4 e  A4 e  G4 e | G4 e(g)  F#4 q  G4 e  A4 q  D4 e | A4 q  A4 e  A4 e  B4 e  A4 e | G4 q  A4 e  B4 q  D4 e |"
   }
  }
 },
 {
  "item": "SCWTS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "2/4",
   "voice": "vl",
   "pae": "'8F/4B''C/{8D'BAB}/qq''6CDr4EC/{8D'BAB}/",
   "notes": "| F4 e | Bb4 q  C5 q | D5 e  Bb4 e  A4 e  Bb4 e | C5 s(g)  D5 s(g)  Eb5 q  C5 q | D5 e  Bb4 e  A4 e  Bb4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "8'F/4B''C/{8D'BAB}/qq6''CDr4bEC/{8D'BAB}/qq6''CDr4bEC/",
    "notes": "| F4 e | Bb4 q  C5 q | D5 e  Bb4 e  A4 e  Bb4 e | C5 s(g)  D5 s(g)  Eb5 q  C5 q | D5 e  Bb4 e  A4 e  Bb4 e | C5 s(g)  D5 s(g)  Eb5 q  C5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "V",
    "pae": "8D/GA4.B8G/FG''4C'B/",
    "notes": "| D4 e | G4 e  A4 e  B4 q.  G4 e | F#4 e  G4 e  C5 q  B4 q |",
    "text": "Ich muss ins Feld ich will dich meiden"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "V",
    "pae": "'8E/AB4.''C8'A/GA4''DC/'B8A",
    "notes": "| E4 e | A4 e  B4 e  C#5 q.  A4 e | G#4 e  A4 e  D5 q  C#5 q | B4 q  A4 e |",
    "text": "Ich muß ins Feld ich will dich meiden"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "V",
    "pae": "4-/=7/4--A/4.84''DEF/DCD/GFE/4D-",
    "notes": "| rest q | rest x7 bars | rest q  rest q  A4 q | D5 q.  E5 e  F#5 q | D5 q.  C#5 e  D5 q | G5 q.  F#5 e  E5 q | D5 q  rest q |",
    "text": "Steh auf und öffne das Fenster schnell"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
