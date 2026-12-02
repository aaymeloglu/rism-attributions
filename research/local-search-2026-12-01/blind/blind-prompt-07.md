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

## Your batch file (batch_07.json)

```json
[
 {
  "item": "ZXHRC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "6/8",
   "voice": "fp",
   "pae": "8'A/4.''D{8CDE}/4F8D{'AA''D}/4D8CgF{DCD}/",
   "notes": "| A4 e | D5 q.  C#5 e  D5 e  E5 e | F#5 q  D5 e  A4 e  A4 e  D5 e | D5 q  C#5 e  F#5 e(g)  D5 e  C#5 e  D5 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "T 1 coro",
    "pae": "=11/2-4-,8GG/'C-,B-'C-D-/4EC-8,GG/'8C-,B-'C-D-/4E",
    "notes": "| rest x11 bars | rest h  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q  C4 q  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q |",
    "text": "Laßt uns gehn sie aufzufinden es mag sie Gefahr bedrohn"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "'8A/''4.D{8CDE}/4F8D{8'AA''D}/4D8C{DCD}/4.xD8E-'A/",
    "notes": "| A4 e | D5 q.  C#5 e  D5 e  E5 e | F#5 q  D5 e  A4 e  A4 e  D5 e | D5 q  C#5 e  D5 e  C#5 e  D5 e | D#5 q.  E5 e  rest e  A4 e |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "T 1 coro",
    "pae": "=11/2-4-,8GG/'C-,B-'C-D-/4EC-8,GG/'8C-,B-'C-D-/4E",
    "notes": "| rest x11 bars | rest h  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q  C4 q  rest q  G3 e  G3 e | C4 e  rest e  B3 e  rest e  C4 e  rest e  D4 e  rest e | E4 q |",
    "text": "Laßt uns gehn sie aufzufinden es mag sie Gefahr bedrohn"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "B",
    "pae": "8,G/4.'C8,{B'C}D/4E8C,4G8G/'4C,8B'C,B'C/4.xC8D-",
    "notes": "| G3 e | C4 q.  B3 e  C4 e  D4 e | E4 q  C4 e  G3 q  G3 e | C4 q  B3 e  C4 e  B3 e  C4 e | C#4 q.  D4 e  rest e |",
    "text": "Im einsamen Garten sah ich die Rose der Rosen"
   }
  }
 },
 {
  "item": "WBBSN",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFCGD",
   "time_signature": "c",
   "voice": "vl princ 1",
   "pae": "1'G/A/{8BG}4E4.8''EC/i/",
   "notes": "| G#4 w | A4 w | B4 e  G#4 e  E4 q  E5 q.  C#5 e | B4 e  G#4 e  E4 q  E5 q.  C#5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCGD",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "'1G/A/{8BG}4E''4.E8C/'{BG}4E''4.E8C/{8'BG}2.E/''2E{8GFED}/q8D4C'2B4xB/",
    "notes": "| G#4 w | A4 w | B4 e  G#4 e  E4 q  E5 q.  C#5 e | B4 e  G#4 e  E4 q  E5 q.  C#5 e | B4 e  G#4 e  E4 h. | E5 h  G#5 e  F#5 e  E5 e  D#5 e | D#5 e(g)  C#5 q  B4 h  C5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "'{6AB}/{''C'A}8F-{6''FD}/q6D8{CC}-{6'AB}/",
    "notes": "| A4 s  Bb4 s | C5 s  A4 s  F4 e  rest e  F5 s  D5 s | D5 s(g)  C5 e  C5 e  rest e  A4 s  Bb4 s |"
   },
   "C": {
    "clef": "C-4",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "T",
    "pae": "8-/=6/4-8-{6,AB}/{'C,A}8F-{6'FD}/q6D8CC-{6,AB}/",
    "notes": "| rest e | rest x6 bars | rest q  rest e  A3 s  Bb3 s | C4 s  A3 s  F3 e  rest e  F4 s  D4 s | D4 s(g)  C4 e  C4 e  rest e  A3 s  Bb3 s |",
    "text": "La sposa se cedo la secchia se rendo"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "''4F{6AGFE}4D'A/{'8F6DE}{8FG}{A,A}8-8A/",
    "notes": "| F#5 q  A5 s  G5 s  F#5 s  E5 s  D5 q  A4 q | F#4 e  D4 s  E4 s  F#4 e  G4 e  A4 e  A3 e  rest e  A3 e |"
   }
  }
 },
 {
  "item": "JBKHT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "2/4",
   "voice": "V",
   "pae": "8'G/{''CCE}/{CCE}/{CDE}/{GFD}/{'BG''D}/",
   "notes": "| G4 e | C5 e  C5 e  E5 e | C5 e  C5 e  E5 e | C5 e  D5 e  E5 e | G5 e  F5 e  D5 e | B4 e  G4 e  D5 e |",
   "text": "Bellezza mia cara non vidi giammai"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8'B''D}/4G{8GB}4G{8GB}/4G{8'''D''B}4G",
    "notes": "| B4 e  D5 e | G5 q  G5 e  B5 e  G5 q  G5 e  B5 e | G5 q  D6 e  B5 e  G5 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "'8G/{''CC}E/i/{CDE}/{GFD}/{'BG}''D/",
    "notes": "| G4 e | C5 e  C5 e  E5 e | C5 e  C5 e  E5 e | C5 e  D5 e  E5 e | G5 e  F5 e  D5 e | B4 e  G4 e  D5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{8'B''D}/4G{8GB}4G{8GB}/4G{8'''D''B}4G",
    "notes": "| B4 e  D5 e | G5 q  G5 e  B5 e  G5 q  G5 e  B5 e | G5 q  D6 e  B5 e  G5 q |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/8",
    "voice": "S coro",
    "pae": "=19/4-8'A/A''DD/FDD/FDD/E-",
    "notes": "| rest x19 bars | rest q  A4 e | A4 e  D5 e  D5 e | F#5 e  D5 e  D5 e | F#5 e  D5 e  D5 e | E5 e  rest e |",
    "text": "Es leben die Brautleut' in Friede und Ruh'"
   }
  }
 },
 {
  "item": "ZWLXH",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''2E+{6EGFE}{DC'BA}/2G+{6G''EDC}{'BAGF}/2E-/",
   "notes": "| Eb5 h~  Eb5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  Ab4 s | G4 h~  G4 s  Eb5 s  D5 s  C5 s  Bb4 s  Ab4 s  G4 s  F4 s | Eb4 h  rest h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "2''E6{EGFE}{DC'BA}/2G6{G''EDC}{'BAGF}/2E-/",
    "notes": "| Eb5 h  Eb5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  Ab4 s | G4 h  G4 s  Eb5 s  D5 s  C5 s  Bb4 s  Ab4 s  G4 s  F4 s | Eb4 h  rest h |"
   },
   "B": {
    "clef": "G-1",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl",
    "pae": "8''GBAGFEDC/'B''GFEDC'BA/4G8-G4.''D8D/",
    "notes": "| G5 e  B5 e  A5 e  G5 e  F#5 e  E5 e  D5 e  C5 e | B4 e  G5 e  F#5 e  E5 e  D5 e  C5 e  B4 e  A4 e | G4 q  rest e  G4 e  D5 q.  D5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "1'''Ctqq6''B'''Cr/4E{8DC}{''BAGF}/{E'''C''BA}{GFED}/4C-2-/",
    "notes": "| C6 w  B5 s(g)  C6 s(g) | E6 q  D6 e  C6 e  B5 e  A5 e  G5 e  F5 e | E5 e  C6 e  B5 e  A5 e  G5 e  F5 e  E5 e  D5 e | C5 q  rest q  rest h |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCGD",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''EGFE}{DC'BA}/{G''EDC}{'BAGF}/8E4''B8B+/B4B8A/",
    "notes": "| E5 s  G#5 s  F#5 s  E5 s  D#5 s  C#5 s  B4 s  A4 s | G#4 s  E5 s  D#5 s  C#5 s  B4 s  A4 s  G#4 s  F#4 s | E4 e  B5 q  B5 e~ | B5 e  B5 q  A5 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
