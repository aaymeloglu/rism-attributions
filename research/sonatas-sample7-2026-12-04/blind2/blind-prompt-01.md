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
  "item": "JTXBG",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "''4F-2-/4-{6'A''DFA}8G-{6'A''CEG}/4F-2-/",
   "notes": "| F#5 q  rest q  rest h | rest q  A4 s  D5 s  F#5 s  A5 s  G5 e  rest e  A4 s  C#5 s  E5 s  G5 s | F#5 q  rest q  rest h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "{8''C'B}/{AB''CEDC}/'B6-D4G{8B''D}/C6-'D4F{8A''C}/8'B6-D4G",
    "notes": "| C5 e  B4 e | A4 e  B4 e  C5 e  E5 e  D5 e  C5 e | B4 e  rest s  D4 s  G4 q  B4 e  D5 e | C5 e  rest s  D4 s  F#4 q  A4 e  C5 e | B4 e  rest s  D4 s  G4 q |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "8''{DE}/{FEDAGF}/{E'G}4''C8{EG}/{F'G}4'B8{''DF}/{E'G}4''C",
    "notes": "| D5 e  E5 e | F5 e  E5 e  D5 e  A5 e  G5 e  F5 e | E5 e  G4 e  C5 q  E5 e  G5 e | F5 e  G4 e  B4 q  D5 e  F5 e | E5 e  G4 e  C5 q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "8''{DE}/4D8{EFGA}/{BDGB}4'''D/8{C''DFA}4'''C/8{''BDGB}4'''D/",
    "notes": "| D5 e  E5 e | D5 q  E5 e  F#5 e  G5 e  A5 e | B5 e  D5 e  G5 e  B5 e  D6 q | C6 e  D5 e  F#5 e  A5 e  C6 q | B5 e  D5 e  G5 e  B5 e  D6 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "org",
    "pae": "''2D{'8FB''DF}/2E{'8FA''CE}/2D",
    "notes": "| D5 h  F4 e  Bb4 e  D5 e  F5 e | Eb5 h  F4 e  A4 e  C5 e  Eb5 e | D5 h |"
   }
  }
 },
 {
  "item": "ZDNFS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "2/2",
   "voice": "V",
   "pae": "''8C'B/4AAA8GA/''{C'B}4G8-GAG/4FA''4.C'8B/4G-",
   "notes": "| C5 e  Bb4 e | A4 q  A4 q  A4 q  G4 e  A4 e | C5 e  Bb4 e  G4 q  rest e  G4 e  A4 e  G4 e | F4 q  A4 q  C5 q.  Bb4 e | G4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "B 1",
    "pae": "=3/4-8--/=35/4-8-{6'DC}/,8BB{8B6A}B/{6.'D3C},8A-A/8.B6A{GA}{B'C}/4,B8A",
    "notes": "| rest x3 bars | rest q  rest e  rest e | rest x35 bars | rest q  rest e  D4 s  C4 s | B3 e  B3 e  B3 e  A3 s  B3 s | D4 s.  C4 32nd  A3 e  rest e  A3 e | B3 e.  A3 s  G3 s  A3 s  B3 s  C4 s | B3 q  A3 e |",
    "text": "Du stehst an Gottes Throne als seine Königin"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/2",
    "voice": "vl 1",
    "pae": "'4A/''2DD1D/{8DCFE}{8DCFE}{8DCDE}{FEFG}/4AFD'A''4D2D{8FD}/4E2E{8GE}{8FE}2D",
    "notes": "| A4 q | D5 h  D5 h  D5 w | D5 e  C#5 e  F#5 e  E5 e  D5 e  C#5 e  F#5 e  E5 e  D5 e  C#5 e  D5 e  E5 e  F#5 e  E5 e  F#5 e  G5 e | A5 q  F#5 q  D5 q  A4 q  D5 q  D5 h  F#5 e  D5 e | E5 q  E5 h  G5 e  E5 e  F#5 e  E5 e  D5 h |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "2/2",
    "voice": "V",
    "pae": "'4A/2B''4.D{6C'B}/2.A''8DF/2E'4A''G/2Fq8E4D",
    "notes": "| A4 q | B4 h  D5 q.  C#5 s  B4 s | A4 h.  D5 e  F#5 e | E5 h  A4 q  G5 q | F#5 h  E5 e(g)  D5 q |",
    "text": "Du dieu des coeurs on adore l'empire"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/2",
    "voice": "",
    "pae": "''2F4DC/4.F8G4FE/tDC8DCDE/2F4C-",
    "notes": "| F5 h  D5 q  C5 q | F5 q.  G5 e  F5 q  E5 q | D5 q  C5 q  D5 e  C5 e  D5 e  E5 e | F5 h  C5 q  rest q |"
   }
  }
 },
 {
  "item": "WLTVJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/4",
   "voice": "pf",
   "pae": "''4.F8G4E/2D4C/'{8BxAB''CD'B}/2A4-/",
   "notes": "| F#5 q.  G5 e  E5 q | D5 h  C#5 q | B4 e  A#4 e  B4 e  C#5 e  D5 e  B4 e | A4 h  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "S coro",
    "pae": "=9/4-''DxC/DDE/FDG/ECF/",
    "notes": "| rest x9 bars | rest q  D5 q  Db5 q | D5 q  D5 q  E5 q | F5 q  D5 q  G5 q | E5 q  C5 q  F5 q |",
    "text": "Agnus Dei qui tollis peccata mundi dona eis requiem"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "pf",
    "pae": "''4.F8G4E/8qE2D4C/'{8BxAB''CD'B}/2nA4-/",
    "notes": "| F5 q.  G5 e  E5 q | E5 e(g)  D5 h  C5 q | B4 e  A#4 e  B4 e  C5 e  D5 e  B4 e | A4 h  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{6''C'BAB}/{''CCCC}{DEFD}/i/{CCCC}",
    "notes": "| C5 s  Bb4 s  A4 s  Bb4 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s  D5 s  E5 s  F5 s  D5 s | C5 s  C5 s  C5 s  C5 s |"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S",
    "pae": "=10/4--8-'B/''2F8-G/2E8DC/4Eq8D4.C'8B/4xA8FFB''C/8.D{3EDE}4.E8F/2F4-/",
    "notes": "| rest x10 bars | rest q  rest q  rest e  B4 e | F#5 h  rest e  G5 e | E5 h  D5 e  C#5 e | E5 q  D5 e(g)  C#5 q.  B4 e | A#4 q  F#4 e  F#4 e  B4 e  C#5 e | D5 e.  E5 32nd  D5 32nd  E5 32nd  E5 q.  F#5 e | F#5 h  rest q |",
    "text": "Amour je languis dans le chaînes"
   }
  }
 },
 {
  "item": "MQSXZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "{8''G3DCDE}{8D3DCDE}{8D3B'''C6D}4({6''B'''CDC''BA};6)/{8''G3DCDE}{8D3DCDE}{8D3B'''C6D}4({6''B'''CDC''BA};6)/{8G'G}6-",
   "notes": "| G5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  B5 32nd  C6 32nd  D6 s  B5 s(6:2)  C6 s(6:2)  D6 s(6:2)  C6 s(6:2)  B5 s(6:2)  A5 s(6:2) | G5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  D5 32nd  C5 32nd  D5 32nd  E5 32nd  D5 e  B5 32nd  C6 32nd  D6 s  B5 s(6:2)  C6 s(6:2)  D6 s(6:2)  C6 s(6:2)  B5 s(6:2)  A5 s(6:2) | G5 e  G4 e  rest s |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/{8.E6D}q8E{D6C'B}{8A,A}{'6.A3B6''CC}/",
    "notes": "| C#5 s.  D5 32nd | E5 e.  D5 s  E5 e(g)  D5 e  C#5 s  B4 s  A4 e  A3 e  A4 s.  B4 32nd  C#5 s  C#5 s |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "S",
    "pae": "''8.E6CD8EDC'B/4A2-4-/=1/4-8''FF4EE/",
    "notes": "| E5 e.  C#5 s  D5 s  E5 e  D5 e  C#5 e  B4 e | A4 q  rest h  rest q | rest | rest q  F#5 e  F#5 e  E5 q  E5 q |",
    "text": "Statuit ei Dominus testamentum pacis"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''8Gq6E{3DxCDE}8Dq6E{3DxCDE}8D{3B'''C6D}{3''B'''C6D}q6D{C3''BA}/i/",
    "notes": "| G5 e  E5 s(g)  D5 32nd  C#5 32nd  D5 32nd  E5 32nd  D5 e  E5 s(g)  D5 32nd  C#5 32nd  D5 32nd  E5 32nd  D5 e  B5 32nd  C6 32nd  D6 s  B5 32nd  C6 32nd  D6 s  D6 s(g)  C6 s  B5 32nd  A5 32nd | G5 e  E5 s(g)  D5 32nd  C#5 32nd  D5 32nd  E5 32nd  D5 e  E5 s(g)  D5 32nd  C#5 32nd  D5 32nd  E5 32nd  D5 e  B5 32nd  C6 32nd  D6 s  B5 32nd  C6 32nd  D6 s  D6 s(g)  C6 s  B5 32nd  A5 32nd |"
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
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
