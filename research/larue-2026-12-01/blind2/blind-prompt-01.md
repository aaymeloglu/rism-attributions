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
  "item": "NKNFC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "6/8",
   "voice": "org",
   "pae": "'4.EgG{8FEF}/4.G+{8G''C'B}/''4C'8G{GAF}/",
   "notes": "| E4 q.  G4 e(g)  F4 e  E4 e  F4 e | G4 q.~  G4 e  C5 e  B4 e | C5 q  G4 e  G4 e  A4 e  F4 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4.'Eq8G{8FEF}/4.G+{8G''C'B}/4''C8'G{GAF}/{FDE}4.E/",
    "notes": "| E4 q.  G4 e(g)  F4 e  E4 e  F4 e | G4 q.~  G4 e  C5 e  B4 e | C5 q  G4 e  G4 e  A4 e  F4 e | F4 e  D4 e  E4 e  E4 q. |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "fl 1",
    "pae": "'4.B''q6D{8C'B''C}/4.D+{8DGF}/4G8D{DEC}/{C'AB}4.B/",
    "notes": "| B4 q.  D5 s(g)  C5 e  B4 e  C5 e | D5 q.~  D5 e  G5 e  F#5 e | G5 q  D5 e  D5 e  E5 e  C5 e | C5 e  A4 e  B4 e  B4 q. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "i",
    "pae": "4.'Eq6G{8FEF}/4.G+{8G''C'B}/4''C8'G{GAF}/",
    "notes": "| E4 q.  G4 s(g)  F4 e  E4 e  F4 e | G4 q.~  G4 e  C5 e  B4 e | C5 q  G4 e  G4 e  A4 e  F4 e |"
   },
   "D": {
    "clef": "g-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "lute",
    "pae": "'8E/{AxGA}{AGA}/{AxGA}{AGA}/{B''CD}{CD'B}/''{C'BA},,4A",
    "notes": "| E4 e | A4 e  G#4 e  A4 e  A4 e  G#4 e  A4 e | A4 e  G#4 e  A4 e  A4 e  G#4 e  A4 e | B4 e  C5 e  D5 e  C5 e  D5 e  B4 e | C5 e  B4 e  A4 e  A2 q |"
   }
  }
 },
 {
  "item": "BMNWX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "fl",
   "pae": "'2D4FA/''4.D'8A{FAFD}/2G4B''D/4.G8D'{B''D'BG}/2D",
   "notes": "| D4 h  F#4 q  A4 q | D5 q.  A4 e  F#4 e  A4 e  F#4 e  D4 e | G4 h  B4 q  D5 q | G5 q.  D5 e  B4 e  D5 e  B4 e  G4 e | D4 h |"
  },
  "candidates": {
   "A": {
    "clef": "F-4",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "V",
    "pae": "=10/2-4-,4G/'2C4CC/,2G4GG/2E4.G8G/4EC2-/",
    "notes": "| rest x10 bars | rest h  rest q  G3 q | C4 h  C4 q  C4 q | G3 h  G3 q  G3 q | E3 h  G3 q.  G3 e | E3 q  C3 q  rest h |",
    "text": "Zu Tausenden schlug ich die Tataren und Türken"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''BBB-/{866,B'DF}{BFD}{EGB}{''E'BG}/{FA''C}{FC'A}{FB''D}{FD'B}/{FB''D}{FD'B}{8''DC'nB''C}/{CbD'GbB}{6AFA''C}{FC'AF}/",
    "notes": "| Bb5 q  Bb5 q  Bb5 q  rest q | Bb3 e  D4 s  F4 s  Bb4 e  F4 s  D4 s  Eb4 e  G4 s  Bb4 s  Eb5 e  Bb4 s  G4 s | F4 e  A4 s  C5 s  F5 e  C5 s  A4 s  F4 e  Bb4 s  D5 s  F5 e  D5 s  Bb4 s | F4 e  Bb4 s  D5 s  F5 e  D5 s  Bb4 s  D5 e  C5 e  B4 e  C5 e | C5 e  Db5 e  G4 e  Bb4 e  A4 s  F4 s  A4 s  C5 s  F5 s  C5 s  A4 s  F4 s |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''F8-A{FD'AF}/4''G8-B{GD'BG}/",
    "notes": "| F#5 q  rest e  A5 e  F#5 e  D5 e  A4 e  F#4 e | G5 q  rest e  B5 e  G5 e  D5 e  B4 e  G4 e |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "fl 1",
    "pae": "''C'''C{6EC}{8''G'''C''EG}/4C-EG/'''C''G{8EGEC}/4FA'''C''A/F-",
    "notes": "| C5 q  C6 q  E6 s  C6 s  G5 e  C6 e  E5 e  G5 e | C5 q  rest q  E5 q  G5 q | C6 q  G5 q  E5 e  G5 e  E5 e  C5 e | F5 q  A5 q  C6 q  A5 q | F5 q  rest q |"
   }
  }
 },
 {
  "item": "ZBBQS",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bB",
   "time_signature": "c/",
   "voice": "vl 1",
   "pae": "4.'F{3GAB''CDE}4F'F/4.G{3AB''CDEF}4G'G/Aq8G4F",
   "notes": "| F4 q.  G4 32nd  A4 32nd  Bb4 32nd  C5 32nd  D5 32nd  E5 32nd  F5 q  F4 q | G4 q.  A4 32nd  Bb4 32nd  C5 32nd  D5 32nd  E5 32nd  F5 32nd  G5 q  G4 q | A4 q  G4 e(g)  F4 q |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "cemb",
    "pae": "''{6FGFE}/{D'B''CD}{EFGA}{BAGF}{GFED}/{ECDE}{FGAB}'''{C''BAG}{FEDC}/6qqEr{6DxCDE}{FDnC'B}",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 s  Bb4 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s  Bb5 s  A5 s  G5 s  F5 s  G5 s  F5 s  Eb5 s  D5 s | Eb5 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s | Eb5 s(g)  D5 s  Db5 s  D5 s  Eb5 s  F5 s  D5 s  C5 s  Bb4 s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "fl 2",
    "pae": "{8'G6AB}{''CDEF}8G4D8'B/{6''C'G8''EEE}",
    "notes": "| G4 e  A4 s  B4 s  C5 s  D5 s  E5 s  F#5 s  G5 e  D5 q  B4 e | C5 s  G4 s  E5 e  E5 e  E5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "6'D/4D8.-6A4A8.-6''D/2D+4D+6{D3EFGAB'''C}/4.D8D4.D8D/2''G+4G",
    "notes": "| D4 s | D4 q  rest e.  A4 s  A4 q  rest e.  D5 s | D5 h~  D5 q~  D5 s  E5 32nd  F#5 32nd  G5 32nd  A5 32nd  B5 32nd  C#6 32nd | D6 q.  D6 e  D6 q.  D6 e | G5 h~  G5 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "vl",
    "pae": "'4.Fqq{3GAB''CDE}r4F'F/4.Gqq{3AB''CDEF}r4G'G/",
    "notes": "| F4 q.  G4 32nd(g)  A4 32nd(g)  Bb4 32nd(g)  C5 32nd(g)  D5 32nd(g)  E5 32nd(g)  F5 q  F4 q | G4 q.  A4 32nd(g)  Bb4 32nd(g)  C5 32nd(g)  D5 32nd(g)  E5 32nd(g)  F5 32nd(g)  G5 q  G4 q |"
   }
  }
 },
 {
  "item": "MWTTF",
  "anonymous": {
   "clef": "G-1",
   "key_signature": "n",
   "time_signature": "3/4",
   "voice": "fl",
   "pae": "4.''A8G4F/EEF/4.D8E4xC/D4.D8xC/2D",
   "notes": "| A5 q.  G5 e  F5 q | E5 q  E5 q  F5 q | D5 q.  E5 e  C#5 q | D5 q  D5 q.  C#5 e | D5 h |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEAD",
    "time_signature": "3/4",
    "voice": "S coro",
    "pae": "4''C8{ED}{C'B}/2A4A/B8{''DC}{'BA}/4GAB/",
    "notes": "| C5 q  Eb5 e  Db5 e  C5 e  Bb4 e | Ab4 h  Ab4 q | Bb4 q  Db5 e  C5 e  Bb4 e  Ab4 e | G4 q  Ab4 q  Bb4 q |",
    "text": "Zu seiner Ehre zu seinem Ruhme"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "S",
    "pae": "8-B''D6C'B8.A6A4B/8GA4xFG8GG/8A6AA8A6AA8.A6A4A/8B''C'B''C'B6BB8BB/B6BB4''C'A8.'B6B/8BB''CC4'AB/2-4-B/",
    "notes": "| rest e  Bb4 e  D5 e  C5 s  Bb4 s  A4 e.  A4 s  Bb4 q | G4 e  A4 e  Gb4 q  G4 q  G4 e  G4 e | A4 e  A4 s  A4 s  A4 e  A4 s  A4 s  A4 e.  A4 s  A4 q | Bb4 e  C5 e  Bb4 e  C5 e  Bb4 e  Bb4 s  Bb4 s  Bb4 e  Bb4 e | Bb4 e  Bb4 s  Bb4 s  C5 q  A4 q  Bb4 e.  Bb4 s | Bb4 e  Bb4 e  C5 e  C5 e  A4 q  Bb4 q | rest h  rest q  Bb4 q |",
    "text": "In exitu Israel, de Aegypto domus Jacob"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "S",
    "pae": "2''D/q4C2'BA/(A)B/GA/x(F)''D/",
    "notes": "| D5 h | C5 q(g)  Bb4 h  A4 h | A4 h  Bb4 h | G4 h  A4 h | Gb4 h  D5 h |",
    "text": "O Traurigkeit o Herzeleid"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "gAr2''A8{GF}/{EFC'A}4F/''gE8'''{DC''BG}4E/i/'gA2''A8{GF}/",
    "notes": "| A4 e(g)  A5 h  G5 e  F5 e | E5 e  F5 e  C5 e  A4 e  F4 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | E5 e(g)  D6 e  C6 e  Bb5 e  G5 e  E5 q | A4 e(g)  A5 h  G5 e  F5 e |"
   }
  }
 },
 {
  "item": "LGWBQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "n",
   "time_signature": "6/8",
   "voice": "pf",
   "pae": "'4.Eq8G{FEF}/qA{G''C'B}/''4C'8G{GAF}/{FDE}4.E/",
   "notes": "| E4 q.  G4 e(g)  F4 e  E4 e  F4 e | A4 e(g)  G4 e  C5 e  B4 e | C5 q  G4 e  G4 e  A4 e  F4 e | F4 e  D4 e  E4 e  E4 q. |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "6/8",
    "voice": "cemb",
    "pae": "8'F/{BAB}{BAB}/i/{''CDE}{EDC}/{'B''DF}{'B''DF}/{CDE}{EDC}4.'BF/",
    "notes": "| F4 e | Bb4 e  A4 e  Bb4 e  Bb4 e  A4 e  Bb4 e | Bb4 e  A4 e  Bb4 e  Bb4 e  A4 e  Bb4 e | C5 e  D5 e  Eb5 e  Eb5 e  D5 e  C5 e | Bb4 e  D5 e  F5 e  Bb4 e  D5 e  F5 e | C5 e  D5 e  Eb5 e  Eb5 e  D5 e  C5 e  Bb4 q.  F4 q. |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "fl",
    "pae": "8'A/!{''DCD}!f/i/{EDE}{EAC}/4.D",
    "notes": "| A4 e | D5 e  C#5 e  D5 e  D5 e  C#5 e  D5 e | D5 e  C#5 e  D5 e  D5 e  C#5 e  D5 e | E5 e  D5 e  E5 e  E5 e  A5 e  C#5 e | D5 q. |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "pf",
    "pae": "'4.Eq6G{8FEF}/4.G+{8G''C'B}/''4C'8G{GAF}/{FDE}4.E/",
    "notes": "| E4 q.  G4 s(g)  F4 e  E4 e  F4 e | G4 q.~  G4 e  C5 e  B4 e | C5 q  G4 e  G4 e  A4 e  F4 e | F4 e  D4 e  E4 e  E4 q. |"
   },
   "D": {
    "clef": "g-2",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "lute",
    "pae": "'8E/{AxGA}{AGA}/{AxGA}{AGA}/{B''CD}{CD'B}/''{C'BA},,4A",
    "notes": "| E4 e | A4 e  G#4 e  A4 e  A4 e  G#4 e  A4 e | A4 e  G#4 e  A4 e  A4 e  G#4 e  A4 e | B4 e  C5 e  D5 e  C5 e  D5 e  B4 e | C5 e  B4 e  A4 e  A2 q |"
   }
  }
 },
 {
  "item": "RZFVT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "cemb",
   "pae": "{8.''G3BA}6{GD'BG}/''8.{C3DE}4D/{8.''G3BA}6{GD'BG}/8.{F3GA}4G/",
   "notes": "| G5 e.  B5 32nd  A5 32nd  G5 s  D5 s  B4 s  G4 s | C5 e.  D5 32nd  E5 32nd  D5 q | G5 e.  B5 32nd  A5 32nd  G5 s  D5 s  B4 s  G4 s | F#4 e.  G4 32nd  A4 32nd  G4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "S",
    "pae": "4-/2-4-'8DD/4G8GB4A8A''C/q4C'2B4-",
    "notes": "| rest q | rest h  rest q  D4 e  D4 e | G4 q  G4 e  B4 e  A4 q  A4 e  C5 e | C5 q(g)  B4 h  rest q |",
    "text": "Je voudrais que vous fussiez"
   },
   "B": {
    "clef": "C-4",
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "T",
    "pae": "=32/,2.B/'C/4DC,B/AGF/2F4E/2D4-/",
    "notes": "| rest x32 bars | Bb3 h. | C4 h. | D4 q  C4 q  Bb3 q | A3 q  G3 q  F3 q | F3 h  Eb3 q | D3 h  rest q |",
    "text": "E soccorso d’incognita mano"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "S solo",
    "pae": "6-/=5/4--8-'A/4.''D{6EF}{FE}{ED}/{8.6DC}4C8-E/4.E{6DC}{'BA}{GA}/{8.6GF}4F8-A/''4.D{6FE}{DC}{'BxA}/{8.6xAB}4B8-''D/",
    "notes": "| rest s | rest x5 bars | rest q  rest q  rest e  A4 e | D5 q.  E5 s  F#5 s  F#5 s  E5 s  E5 s  D5 s | D5 e.  C#5 s  C#5 q  rest e  E5 e | E5 q.  D5 s  C#5 s  B4 s  A4 s  G4 s  A4 s | G4 e.  F#4 s  F#4 q  rest e  A4 e | D5 q.  F#5 s  E5 s  D5 s  C#5 s  B4 s  A#4 s | A#4 e.  B4 s  B4 q  rest e  D5 e |",
    "text": "Gran Dio de' lumi padre"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "12/8",
    "voice": "T",
    "pae": "=2/4.-4-'8D{DGG}{GAB}/4A8A4-8A{B''CD}{EDC}/2.D-/",
    "notes": "| rest x2 bars | rest q.  rest q  D4 e  D4 e  G4 e  G4 e  G4 e  A4 e  B4 e | A4 q  A4 e  rest q  A4 e  B4 e  C#5 e  D5 e  E5 e  D5 e  C#5 e | D5 h.  rest h. |",
    "text": "Le vrai bonheur de la vie"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
