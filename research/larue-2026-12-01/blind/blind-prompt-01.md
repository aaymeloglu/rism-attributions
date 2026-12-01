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
  "item": "DBLXX",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/4",
   "voice": "vl 1",
   "pae": "'4DFA/{''8D6EF}{8GAB'''C}/4D''AF/D'AF/DDD/",
   "notes": "| D4 q  F#4 q  A4 q | D5 e  E5 s  F#5 s  G5 e  A5 e  B5 e  C#6 e | D6 q  A5 q  F#5 q | D5 q  A4 q  F#4 q | D4 q  D4 q  D4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "'4DFA/''{8D6EF}{8GAB'''C}/4D''AF/D'AF/DDD/2.D/",
    "notes": "| D4 q  F#4 q  A4 q | D5 e  E5 s  F#5 s  G5 e  A5 e  B5 e  C#6 e | D6 q  A5 q  F#5 q | D5 q  A4 q  F#4 q | D4 q  D4 q  D4 q | D4 h. |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "cemb",
    "pae": "{6'D3EFGAB''C}/4D{8.6DD}4DD/D'AF{6DEFG}/4A8.6{AA}4A''D/'A8.6{,AA}4A''E/",
    "notes": "| D4 s  E4 32nd  F#4 32nd  G4 32nd  A4 32nd  B4 32nd  C#5 32nd | D5 q  D5 e.  D5 s  D5 q  D5 q | D5 q  A4 q  F#4 q  D4 s  E4 s  F#4 s  G4 s | A4 q  A4 e.  A4 s  A4 q  D5 q | A4 q  A3 e.  A3 s  A3 q  E5 q |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "pf",
    "pae": "5-{'DEFGAB''C}/{8D6DD}{8DD}{D'A}{FD}/{A6AA}{8A''D}'4.At",
    "notes": "| rest 64th  D4 64th  E4 64th  F#4 64th  G4 64th  A4 64th  B4 64th  C#5 64th | D5 e  D5 s  D5 s  D5 e  D5 e  D5 e  A4 e  F#4 e  D4 e | A4 e  A4 s  A4 s  A4 e  D5 e  A4 q. |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4''AAAA/{8A'DFA}{''D6EF}{GAB'''C}/",
    "notes": "| A5 q  A5 q  A5 q  A5 q | A5 e  D4 e  F#4 e  A4 e  D5 e  E5 s  F#5 s  G5 s  A5 s  B5 s  C#6 s |"
   }
  }
 },
 {
  "item": "KKTLZ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "4''GG{6GB}4'B8''C/{6DG}4'B8''C{6DB}4'B8''C/{6DG}4'B8''C{DG}",
   "notes": "| G5 q  G5 q  G5 s  B5 s  B4 q  C5 e | D5 s  G5 s  B4 q  C5 e  D5 s  B5 s  B4 q  C5 e | D5 s  G5 s  B4 q  C5 e  D5 e  G5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "fl 1",
    "pae": "{8''DC}/4'B''GB4'B/4''CA'''C{8''C'B}/4A''FAF/{8GBGB}4G",
    "notes": "| D5 e  C5 e | B4 q  G5 q  B5 q  B4 q | C5 q  A5 q  C6 q  C5 e  B4 e | A4 q  F#5 q  A5 q  F#5 q | G5 e  B5 e  G5 e  B5 e  G5 q |",
    "text": "[Das klinget so herrlich]"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "6.3{AB}/8{''CF}{6(EDC)8D}{CF}{6(EDC)8D}/C4'''C3{''BAGF}{6(GAB)8A}4-/",
    "notes": "| A4 s.  Bb4 32nd | C5 e  F5 e  E5 s(3:2)  D5 s(3:2)  C5 s(3:2)  D5 e  C5 e  F5 e  E5 s(3:2)  D5 s(3:2)  C5 s(3:2)  D5 e | C5 e  C6 q  Bb5 32nd  A5 32nd  G5 32nd  F5 32nd  G5 s(3:2)  A5 s(3:2)  Bb5 s(3:2)  A5 e  rest q |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "xFCGD",
    "time_signature": "c",
    "voice": "B solo",
    "pae": "4-/=6/2-4-{8,GA}/4B'EDC/{8,B'C},{BA}4G",
    "notes": "| rest q | rest x6 bars | rest h  rest q  G#3 e  A3 e | B3 q  E4 q  D#4 q  C#4 q | B3 e  C#4 e  B3 e  A3 e  G#3 q |",
    "text": "Schlagt zu Gevatter ringsumher"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "''4GG6GB'4B''8C/6DG'4B''8C6DB'4B''8C",
    "notes": "| G5 q  G5 q  G5 s  B5 s  B4 q  C5 e | D5 s  G5 s  B4 q  C5 e  D5 s  B5 s  B4 q  C5 e |"
   }
  }
 },
 {
  "item": "CJKZJ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "4''F6-{DC'B}4AG/8{F''A}6-{'BAG}4FE/",
   "notes": "| F#5 q  rest s  D5 s  C#5 s  B4 s  A4 q  G4 q | F#4 e  A5 e  rest s  B4 s  A4 s  G4 s  F#4 q  E4 q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/4",
    "voice": "vl 1",
    "pae": "{''8.Ft3EF}{8AFED}/q4C2'B4A/{8.Bt3AB}{8''D'BAG}/q4F2E4F/",
    "notes": "| F5 e.  E5 32nd  F5 32nd  A5 e  F5 e  E5 e  D5 e | C5 q(g)  Bb4 h  A4 q | Bb4 e.  A4 32nd  Bb4 32nd  D5 e  Bb4 e  A4 e  G4 e | F4 q(g)  E4 h  F4 q |"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bBEAD",
    "time_signature": "c",
    "voice": "org",
    "pae": "''4C{'6BAGF}{''8DC}4-/C{'6BAGF}{8nEF}4-/",
    "notes": "| C5 q  Bb4 s  Ab4 s  G4 s  F4 s  Db5 e  C5 e  rest q | C5 q  Bb4 s  Ab4 s  G4 s  F4 s  E4 e  F4 e  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "3/8",
    "voice": "mandoline",
    "pae": "{8'DGB}/{8.A3B''C}8'B/{GB''D}/{8.C3DE}8D/{6GDDCC'B}/{''ECC'BBA}/",
    "notes": "| D4 e  G4 e  B4 e | A4 e.  B4 32nd  C5 32nd  B4 e | G4 e  B4 e  D5 e | C5 e.  D5 32nd  E5 32nd  D5 e | G5 s  D5 s  D5 s  C5 s  C5 s  B4 s | E5 s  C5 s  C5 s  B4 s  B4 s  A4 s |"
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
 },
 {
  "item": "DJHFV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "2/4",
   "voice": "vl 1",
   "pae": "8''G{6BA}{8GF}/{G,B'CD}/''G{6BA}{8GF}/{G,B'CD}/''G",
   "notes": "| G5 e  B5 s  A5 s  G5 e  F#5 e | G5 e  B3 e  C4 e  D4 e | G5 e  B5 s  A5 s  G5 e  F#5 e | G5 e  B3 e  C4 e  D4 e | G5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "n",
    "time_signature": "2/4",
    "voice": "dessus 1",
    "pae": "4'EE/AA/4.''C8E/{DC}4'B/4EE/AB/4.xG8B/2A://",
    "notes": "| E4 q  E4 q | A4 q  A4 q | C5 q.  E5 e | D5 e  C5 e  B4 q | E4 q  E4 q | A4 q  B4 q | G#4 q.  B4 e | A4 h |",
    "text": "[Ou courrez-vous ma bergere]"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "{8''BB}{B6'''C''A}/{8GG}{G6AF}/{6E'B''EG}gG{8F6ED}/{6E'B''CD}{EFGA}/{8BB}",
    "notes": "| Bb5 e  Bb5 e  Bb5 e  C6 s  Ab5 s | G5 e  G5 e  G5 e  Ab5 s  F5 s | Eb5 s  Bb4 s  Eb5 s  G5 s  G5 e(g)  F5 e  Eb5 s  D5 s | Eb5 s  Bb4 s  C5 s  D5 s  Eb5 s  F5 s  G5 s  Ab5 s | Bb5 e  Bb5 e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "2/4",
    "voice": "vl 1",
    "pae": "!''8G{6BA}{8GF}/{G,B'CD}/!f",
    "notes": "| G5 e  B5 s  A5 s  G5 e  F#5 e | G5 e  B3 e  C4 e  D4 e | rest |"
   },
   "D": {
    "clef": "F-4",
    "key_signature": "xFC",
    "time_signature": "2/4",
    "voice": "B solo",
    "pae": "=4//4,BB/8B{6AG}8FG/4F-/",
    "notes": "| rest x4 bars | B3 q  B3 q | B3 e  A3 s  G3 s  F#3 e  G3 e | F#3 q  rest q |",
    "text": "Grader Sinn Bescheidenheit"
   }
  }
 },
 {
  "item": "ZWKGB",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/8",
   "voice": "vl 1",
   "pae": "8''F3-{'AB''C}{DEFG}/{AGFE}{DC'BA}{GFED}/8''F",
   "notes": "| F#5 e  rest 32nd  A4 32nd  B4 32nd  C#5 32nd  D5 32nd  E5 32nd  F#5 32nd  G5 32nd | A5 32nd  G5 32nd  F#5 32nd  E5 32nd  D5 32nd  C#5 32nd  B4 32nd  A4 32nd  G4 32nd  F#4 32nd  E4 32nd  D4 32nd | F#5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "qq6'ABr{8''C6'BAGF}/qq6''DEr{8FED}/q8D4C{3F6.'A}/q6A{8.B6''Dq6D6.C3'B}/q8B4A{3''F6.'A}//",
    "notes": "| A4 s(g)  Bb4 s(g)  C5 e  Bb4 s  A4 s  G4 s  F4 s | D5 s(g)  E5 s(g)  F5 e  E5 e  D5 e | D5 e(g)  C5 q  F5 32nd  A4 s. | A4 s(g)  Bb4 e.  D5 s  D5 s(g)  C5 s.  Bb4 32nd | Bb4 e(g)  A4 q  F5 32nd  A4 s. |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/8",
    "voice": "vl 1",
    "pae": "//:''8F3-{'AB''C}{DEFG}/{AGFE}{DC'BA}{GFED}://",
    "notes": "| rest | F#5 e  rest 32nd  A4 32nd  B4 32nd  C#5 32nd  D5 32nd  E5 32nd  F#5 32nd  G5 32nd | A5 32nd  G5 32nd  F#5 32nd  E5 32nd  D5 32nd  C#5 32nd  B4 32nd  A4 32nd  G4 32nd  F#4 32nd  E4 32nd  D4 32nd |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "3/8",
    "voice": "S solo",
    "pae": "=8/4.(-)/=7/{6.3'B''C}{8.Ct3'B''C}/6DEq8E8.F6'A/8BF-/",
    "notes": "| rest x8 bars | rest q. | rest x7 bars | Bb4 s.  C5 32nd  C5 e.  Bb4 32nd  C5 32nd | D5 s  Eb5 s  Eb5 e(g)  F5 e.  A4 s | Bb4 e  F4 e  rest e |",
    "text": "Col piacer che siate miei"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "3/8",
    "voice": "vl princ",
    "pae": "{8''D6C'BAG}/{8''F6EDC'B}/{8''A6GFED}/8C4'A/{6F''D'D''D'E''D}/i/{8'F6GFED}/8A4,A/",
    "notes": "| D5 e  C#5 s  B4 s  A4 s  G4 s | F#5 e  E5 s  D5 s  C#5 s  B4 s | A5 e  G5 s  F#5 s  E5 s  D5 s | C#5 e  A4 q | F#4 s  D5 s  D4 s  D5 s  E4 s  D5 s | F#4 s  D5 s  D4 s  D5 s  E4 s  D5 s | F#4 e  G4 s  F#4 s  E4 s  D4 s | A4 e  A3 q |"
   }
  }
 },
 {
  "item": "SSQRV",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "c/",
   "voice": "vl solo",
   "pae": "4''DD4.'D8''D/8F4E8D{C'BAG}/",
   "notes": "| D5 q  D5 q  D4 q.  D5 e | F#5 e  E5 q  D5 e  C#5 e  B4 e  A4 e  G4 e |"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S solo",
    "pae": "4-/=4/2-4-''8CC/4C'C-''{8CE}/{6DC}{'BA}{8GF}4E",
    "notes": "| rest q | rest x4 bars | rest h  rest q  C5 e  C5 e | C5 q  C4 q  rest q  C5 e  E5 e | D5 s  C5 s  B4 s  A4 s  G4 e  F4 e  E4 q |",
    "text": "Selig wer hier Busse tut"
   },
   "B": {
    "clef": "C-1",
    "key_signature": "bB",
    "time_signature": "c/",
    "voice": "V",
    "pae": "'2FF/F4ED/2.C4F/FCCF/4.E8DCDEF/2G",
    "notes": "| F4 h  F4 h | F4 h  E4 q  D4 q | C4 h.  F4 q | F4 q  C4 q  C4 q  F4 q | E4 q.  D4 e  C4 e  D4 e  E4 e  F4 e | G4 h |",
    "text": "Bien mieux qu'en séjourr"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "Bariton",
    "pae": "=8/,4.B8A4GF/GFE8-,,8B/,4E8EG4FB/2G4F-/",
    "notes": "| rest x8 bars | B3 q.  A3 e  G3 q  F#3 q | G3 q  F#3 q  E3 q  rest e  B2 e | E3 q  E3 e  G3 e  F#3 q  B3 q | G3 h  F#3 q  rest q |",
    "text": "Ah! le bon pays, Scapin!"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c/",
    "voice": "vl 1",
    "pae": "8.{'''D6C}/4''BAGF/EDC'B/8{(A''C'B)}{(A''CE)}{(EDC)}{('BAG)}/F",
    "notes": "| D6 e.  C6 s | B5 q  A5 q  G5 q  F#5 q | E5 q  D5 q  C5 q  B4 q | A4 e(3:2)  C5 e(3:2)  B4 e(3:2)  A4 e(3:2)  C5 e(3:2)  E5 e(3:2)  E5 e(3:2)  D5 e(3:2)  C5 e(3:2)  B4 e(3:2)  A4 e(3:2)  G4 e(3:2) | F#4 e |"
   }
  }
 }
]```

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
