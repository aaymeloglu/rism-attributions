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

\`\`\`json
[
 {
  "item": "XLLNL",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "n",
   "time_signature": "c",
   "voice": "S",
   "pae": "'8A6B''C'8.B6A4xG-/8A6B''C'8.B6A4xG8-''C/",
   "notes": "| A4 e  B4 s  C5 s  B4 e.  A4 s  G#4 q  rest q | A4 e  B4 s  C5 s  B4 e.  A4 s  G#4 q  rest e  C5 e |",
   "text": "Sì bella bocca sì con baci"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "'8A6B''C'8.B6A4xG-/8A6B''C'8.B6A4xG8-''C/",
    "notes": "| A4 e  B4 s  C5 s  B4 e.  A4 s  G#4 q  rest q | A4 e  B4 s  C5 s  B4 e.  A4 s  G#4 q  rest e  C5 e |",
    "text": "Sì bella bocca sì con baci"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "=2/4.'A+3{A5B''CDEFG}4AA+/8{AGxFG}4G-/=1/4.'E+3{E5FGAB''CD}8{E6DC}{C'BAG}/8{GFnEF}",
    "notes": "| rest x2 bars | Ab4 q.~  Ab4 32nd  Bb4 64th  C5 64th  D5 64th  Eb5 64th  F5 64th  G5 64th  Ab5 q  Ab5 q~ | Ab5 e  G5 e  Gb5 e  G5 e  G5 q  rest q | rest | Eb4 q.~  Eb4 32nd  F4 64th  G4 64th  Ab4 64th  Bb4 64th  C5 64th  D5 64th  Eb5 e  D5 s  C5 s  C5 s  Bb4 s  Ab4 s  G4 s | G4 e  F4 e  E4 e  F4 e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "S",
    "pae": "4'GA8B6''CD8EC/8D'G-{6AB}8''CCCC/866C{'BA}B{''CD}",
    "notes": "| G4 q  A4 q  B4 e  C5 s  D5 s  E5 e  C5 e | D5 e  G4 e  rest e  A4 s  B4 s  C5 e  C5 e  C5 e  C5 e | C5 e  B4 s  A4 s  B4 e  C5 s  D5 s |",
    "text": "Sento che nel mio petto"
   },
   "D": {
    "clef": "C-3",
    "key_signature": "n",
    "time_signature": "c",
    "voice": "A",
    "pae": "'8D6EF8ED4xC-/8D6EF8ED4xC8-F/DD-",
    "notes": "| D4 e  E4 s  F4 s  E4 e  D4 e  C#4 q  rest q | D4 e  E4 s  F4 s  E4 e  D4 e  C#4 q  rest e  F4 e | D4 e  D4 e  rest e |",
    "text": "Sì bella bocca sì con baci"
   }
  }
 },
 {
  "item": "MLMDW",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "n",
   "time_signature": "6/8",
   "voice": "S",
   "pae": "8-''CDEFG/4C8F{FE}E/--D{DC}D/'8.B6A8G",
   "notes": "| rest e  C5 e  D5 e  E5 e  F5 e  G5 e | C5 q  F5 e  F5 e  E5 e  E5 e | rest e  rest e  D5 e  D5 e  C5 e  D5 e | B4 e.  A4 s  G4 e |",
   "text": "Se mai dico di sì"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'8G/''4D8E4D8C/'8.B6A8B8.G6A8B/''8.C6D8C'8.B6A8G/4.A+4A",
    "notes": "| G4 e | D5 q  E5 e  D5 q  C5 e | B4 e.  A4 s  B4 e  G4 e.  A4 s  B4 e | C5 e.  D5 s  C5 e  B4 e.  A4 s  G4 e | A4 q.~  A4 q |",
    "text": "Que Colin est joli"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4-8-4-8'''D^''D/4'''D^''D8'''D''^D4'''D^''D8'''D''^D/{8'''D^''D'''C''B}A-B^'B/4''B^'B8''B'^B4''B^'B8''B^'B/{''BAG}8F--/",
    "notes": "| rest q  rest e  rest q  [D6 D5] e | [D6 D5] q  D6 e  D5 e  [D6 D5] q  D6 e  D5 e | [D6 D5] e  C#6 e  B5 e  A5 e  rest e  [B5 B4] e | [B5 B4] q  B5 e  B4 e  [B5 B4] q  [B5 B4] e | B5 e  A5 e  G5 e  F#5 e  rest e  rest e |"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "8-''CDEFG/4C8F{FE}E/--D{DC}D/",
    "notes": "| rest e  C5 e  D5 e  E5 e  F5 e  G5 e | C5 q  F5 e  F5 e  E5 e  E5 e | rest e  rest e  D5 e  D5 e  C5 e  D5 e |",
    "text": "Se mai dico di sì"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "8-''CDEFG/4C8F{FE}E/--D{DC}D/'8.B6A8G",
    "notes": "| rest e  C5 e  D5 e  E5 e  F5 e  G5 e | C5 q  F5 e  F5 e  E5 e  E5 e | rest e  rest e  D5 e  D5 e  C5 e  D5 e | B4 e.  A4 s  G4 e |",
    "text": "Se mai dico di sì"
   }
  }
 },
 {
  "item": "NRPTC",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xF",
   "time_signature": "c",
   "voice": "vl 1",
   "pae": "4'G{8''EG}{FDCE}/{D'BA''C}'4B-/",
   "notes": "| G4 q  E5 e  G5 e  F#5 e  D5 e  C5 e  E5 e | D5 e  B4 e  A4 e  C5 e  B4 q  rest q |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "2-8-6-{(3''BBB)}{8B6-(3GGG)}/8F-4-8-6-{(3''AAA)}{8A6-(3FFF)}/8G-4-8-6-",
    "notes": "| rest h  rest e  rest s  Bb5 32nd(3:2)  Bb5 32nd(3:2)  Bb5 32nd(3:2)  Bb5 e  rest s  G5 32nd(3:2)  G5 32nd(3:2)  G5 32nd(3:2) | F5 e  rest e  rest q  rest e  rest s  Ab5 32nd(3:2)  Ab5 32nd(3:2)  Ab5 32nd(3:2)  Ab5 e  rest s  F5 32nd(3:2)  F5 32nd(3:2)  F5 32nd(3:2) | G5 e  rest e  rest q  rest e  rest s |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "{''6.C3D}/q6F{8E6DC}qC{'8B6AG}{6.G3A}8A-{''6FA}/{GE}{DF}{EC}{'B''D}q8D4C8-",
    "notes": "| C#5 s.  D5 32nd | F#5 s(g)  E5 e  D5 s  C#5 s  C#5 s(g)  B4 e  A4 s  G#4 s  G#4 s.  A4 32nd  A4 e  rest e  F#5 s  A5 s | G#5 s  E5 s  D5 s  F#5 s  E5 s  C#5 s  B4 s  D5 s  D5 e(g)  C#5 q  rest e |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "c",
    "voice": "V",
    "pae": "8-''E6{GF}{ED}/{C'B}{AG}8.A6B8Gq8F8E8G6FE/4B",
    "notes": "| rest e  E5 e  G5 s  F#5 s  E5 s  D5 s | C5 s  B4 s  A4 s  G4 s  A4 e.  B4 s  G4 e  F#4 e(g)  E4 e  G4 e  F#4 s  E4 s | B4 q |",
    "text": "Amour dans ce séjour aimable"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBE",
    "time_signature": "c",
    "voice": "ob 1",
    "pae": "8{'G6GG}8{GG}{GBAxF}/8{B6BB}8{BB}{B''DC'A}/",
    "notes": "| G4 e  G4 s  G4 s  G4 e  G4 e  G4 e  Bb4 e  A4 e  Gb4 e | Bb4 e  Bb4 s  Bb4 s  Bb4 e  Bb4 e  Bb4 e  D5 e  C5 e  A4 e |"
   }
  }
 },
 {
  "item": "CBXVT",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBEA",
   "time_signature": "c",
   "voice": "vl-obbl",
   "pae": "'2EF/G4-{''8C'B}/4FFFF/2(F)-/FG/A4-''8C",
   "notes": "| Eb4 h  F4 h | G4 h  rest q  C5 e  Bb4 e | F4 q  F4 q  F4 q  F4 q | F4 h  rest h | F4 h  G4 h | Ab4 h  rest q  C5 e |"
  },
  "candidates": {
   "A": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "3/4",
    "voice": "cor a chiavi 1",
    "pae": "8G-2G/i/{8.E6F}4G''C/'8B-2F/8F-2F/i/",
    "notes": "| G4 e  rest e  G4 h | G4 e  rest e  G4 h | Eb4 e.  F4 s  G4 q  C5 q | Bb4 e  rest e  F4 h | F4 e  rest e  F4 h | F4 e  rest e  F4 h |"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "vl 1",
    "pae": "4.'E{6FG}{8FEDC}/2C4,nB8-'D/2C,4nB-/",
    "notes": "| Eb4 q.  F4 s  G4 s  F4 e  Eb4 e  D4 e  C4 e | C4 h  B3 q  rest e  D4 e | C4 h  B3 q  rest q |"
   },
   "C": {
    "clef": "G-2",
    "key_signature": "bB",
    "time_signature": "c",
    "voice": "A",
    "pae": "1'A/A/B/2AB/2A4GF/1G/A/",
    "notes": "| A4 w | A4 w | Bb4 w | A4 h  Bb4 h | A4 h  G4 q  F4 q | G4 w | A4 w |",
    "text": "Ojos claros y serenos"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "bBEA",
    "time_signature": "c",
    "voice": "V",
    "pae": "2-/=3/4-8-''C4EE/2C4DD/2'G4GnA/nB8''CC4D'G/2''C4EE/4.C8C4DD/",
    "notes": "| rest h | rest x3 bars | rest q  rest e  C5 e  Eb5 q  Eb5 q | C5 h  D5 q  D5 q | G4 h  G4 q  A4 q | B4 q  C5 e  C5 e  D5 q  G4 q | C5 h  Eb5 q  Eb5 q | C5 q.  C5 e  D5 q  D5 q |",
    "text": "Je suis modeste et soumise"
   }
  }
 },
 {
  "item": "DJQFK",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "xFC",
   "time_signature": "3/4",
   "voice": "fl 1",
   "pae": "{8''D6C'B}{8AGFE}/D4FA{6B''C}/",
   "notes": "| D5 e  C#5 s  B4 s  A4 e  G4 e  F#4 e  E4 e | D4 e  F#4 q  A4 q  B4 s  C#5 s |"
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
    "key_signature": "bBE",
    "time_signature": "3/4",
    "voice": "pf",
    "pae": "{6''FGFE}/{8DFDB}4F/{8FBF'''D}4''B/{6AB'''C''B}{AGFE}{DC'BA}/",
    "notes": "| F5 s  G5 s  F5 s  Eb5 s | D5 e  F5 e  D5 e  Bb5 e  F5 q | F5 e  Bb5 e  F5 e  D6 e  Bb5 q | A5 s  Bb5 s  C6 s  Bb5 s  A5 s  G5 s  F5 s  Eb5 s  D5 s  C5 s  Bb4 s  A4 s |"
   },
   "C": {
    "clef": "F-4",
    "key_signature": "xFC",
    "time_signature": "3/4",
    "voice": "bc",
    "pae": "{8,D'6DC}{8D,AFA}{,D'6DC}{8D,AFA}/{,D'6DC}{8,BAGF}{ED}4A,,A/,D",
    "notes": "| D3 e  D4 s  C#4 s  D4 e  A3 e  F#3 e  A3 e  D3 e  D4 s  C#4 s  D4 e  A3 e  F#3 e  A3 e | D3 e  D4 s  C#4 s  B3 e  A3 e  G3 e  F#3 e  E3 e  D3 e  A3 q  A2 q | D3 q |"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "3/4",
    "voice": "keyb",
    "pae": "'8A''4CE{6FG}/{8A6GF}{8ED}{C'B}/A''4CE{6FG}/",
    "notes": "| A4 e  C#5 q  E5 q  F#5 s  G#5 s | A5 e  G#5 s  F#5 s  E5 e  D5 e  C#5 e  B4 e | A4 e  C#5 q  E5 q  F#5 s  G#5 s |"
   }
  }
 },
 {
  "item": "WRSGR",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "n",
   "time_signature": "6/8",
   "voice": "S",
   "pae": "8-''CDEFG/4C8F{FE}E/--D{DC}D/'8.B6A8G",
   "notes": "| rest e  C5 e  D5 e  E5 e  F5 e  G5 e | C5 q  F5 e  F5 e  E5 e  E5 e | rest e  rest e  D5 e  D5 e  C5 e  D5 e | B4 e.  A4 s  G4 e |",
   "text": "Se mai dico di sì"
  },
  "candidates": {
   "A": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "8-''CDEFG/4C8F{FE}E/--D{DC}D/'8.B6A8G",
    "notes": "| rest e  C5 e  D5 e  E5 e  F5 e  G5 e | C5 q  F5 e  F5 e  E5 e  E5 e | rest e  rest e  D5 e  D5 e  C5 e  D5 e | B4 e.  A4 s  G4 e |",
    "text": "Se mai dico di sì"
   },
   "B": {
    "clef": "G-2",
    "key_signature": "xF",
    "time_signature": "6/8",
    "voice": "V",
    "pae": "'8G/''4D8E4D8C/'8.B6A8B8.G6A8B/''8.C6D8C'8.B6A8G/4.A+4A",
    "notes": "| G4 e | D5 q  E5 e  D5 q  C5 e | B4 e.  A4 s  B4 e  G4 e.  A4 s  B4 e | C5 e.  D5 s  C5 e  B4 e.  A4 s  G4 e | A4 q.~  A4 q |",
    "text": "Que Colin est joli"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "n",
    "time_signature": "6/8",
    "voice": "S",
    "pae": "8-''CDEFG/4C8F{FE}E/--D{DC}D/",
    "notes": "| rest e  C5 e  D5 e  E5 e  F5 e  G5 e | C5 q  F5 e  F5 e  E5 e  E5 e | rest e  rest e  D5 e  D5 e  C5 e  D5 e |",
    "text": "Se mai dico di sì"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFC",
    "time_signature": "6/8",
    "voice": "vl 1",
    "pae": "4-8-4-8'''D^''D/4'''D^''D8'''D''^D4'''D^''D8'''D''^D/{8'''D^''D'''C''B}A-B^'B/4''B^'B8''B'^B4''B^'B8''B^'B/{''BAG}8F--/",
    "notes": "| rest q  rest e  rest q  [D6 D5] e | [D6 D5] q  D6 e  D5 e  [D6 D5] q  D6 e  D5 e | [D6 D5] e  C#6 e  B5 e  A5 e  rest e  [B5 B4] e | [B5 B4] q  B5 e  B4 e  [B5 B4] q  [B5 B4] e | B5 e  A5 e  G5 e  F#5 e  rest e  rest e |"
   }
  }
 },
 {
  "item": "WSVGQ",
  "anonymous": {
   "clef": "G-2",
   "key_signature": "bBE",
   "time_signature": "c/",
   "voice": "vl",
   "pae": "''4F/DF'2.B4FB''D/CF2.C'4F''CE/D",
   "notes": "| F5 q | D5 q  F5 q  Bb4 h.  F4 q  Bb4 q  D5 q | C5 q  F5 q  C5 h.  F4 q  C5 q  Eb5 q | D5 q |"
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
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "S",
    "pae": "=2/4''D8.6'AA4.''D6-F/{EC}8'A",
    "notes": "| rest x2 bars | D5 q  A4 e.  A4 s  D5 q.  rest s  F#5 s | E5 s  C#5 s  A4 e |",
    "text": "Quando saprai chi sono"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "S",
    "pae": "4-/=12/2-4-''F/DF'2B+/4BFB''D/CF2C+/4C'F''CE/DF4.D{6CD}/4EG",
    "notes": "| rest q | rest x12 bars | rest h  rest q  F5 q | D5 q  F5 q  Bb4 h~ | Bb4 q  F4 q  Bb4 q  D5 q | C5 q  F5 q  C5 h~ | C5 q  F4 q  C5 q  Eb5 q | D5 q  F5 q  D5 q.  C5 s  D5 s | Eb5 q  G5 q |",
    "text": "Le belle che s'accendono"
   },
   "D": {
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "V",
    "pae": "4-EAA/BB''C8{FE}/4E-C8{E'A}/4B''8{D'G}4A-",
    "notes": "| rest q  E4 q  A4 q  A4 q | B4 q  B4 q  C#5 q  F#5 e  E5 e | E5 q  rest q  C#5 q  E5 e  A4 e | B4 q  D5 e  G#4 e  A4 q  rest q |",
    "text": "Je céde au charme dont je joui"
   }
  }
 },
 {
  "item": "CSBXS",
  "anonymous": {
   "clef": "C-1",
   "key_signature": "bBE",
   "time_signature": "c/",
   "voice": "S",
   "pae": "4-/=7/2-4-''4F/DF'2B+/4BFB''DCF2C+/4C'F''CED",
   "notes": "| rest q | rest x7 bars | rest h  rest q  F5 q | D5 q  F5 q  Bb4 h~ | Bb4 q  F4 q  Bb4 q  D5 q  C5 q  F5 q  C5 h~ | C5 q  F4 q  C5 q  Eb5 q  D5 q |",
   "text": "Le belle che s'accendono"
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
    "clef": "G-2",
    "key_signature": "xFCG",
    "time_signature": "c/",
    "voice": "V",
    "pae": "4-EAA/BB''C8{FE}/4E-C8{E'A}/4B''8{D'G}4A-",
    "notes": "| rest q  E4 q  A4 q  A4 q | B4 q  B4 q  C#5 q  F#5 e  E5 e | E5 q  rest q  C#5 q  E5 e  A4 e | B4 q  D5 e  G#4 e  A4 q  rest q |",
    "text": "Je céde au charme dont je joui"
   },
   "C": {
    "clef": "C-1",
    "key_signature": "xFC",
    "time_signature": "c/",
    "voice": "S",
    "pae": "=2/4''D8.6'AA4.''D6-F/{EC}8'A",
    "notes": "| rest x2 bars | D5 q  A4 e.  A4 s  D5 q.  rest s  F#5 s | E5 s  C#5 s  A4 e |",
    "text": "Quando saprai chi sono"
   },
   "D": {
    "clef": "C-1",
    "key_signature": "bBE",
    "time_signature": "c/",
    "voice": "S",
    "pae": "4-/=12/2-4-''F/DF'2B+/4BFB''D/CF2C+/4C'F''CE/DF4.D{6CD}/4EG",
    "notes": "| rest q | rest x12 bars | rest h  rest q  F5 q | D5 q  F5 q  Bb4 h~ | Bb4 q  F4 q  Bb4 q  D5 q | C5 q  F5 q  C5 h~ | C5 q  F4 q  C5 q  Eb5 q | D5 q  F5 q  D5 q.  C5 s  D5 s | Eb5 q  G5 q |",
    "text": "Le belle che s'accendono"
   }
  }
 }
]\`\`\`

Do not use any tools at all. Reply with only the JSON array of answers (one object per item), nothing else.
