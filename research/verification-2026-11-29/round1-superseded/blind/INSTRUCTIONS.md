# Blind incipit comparison

Each item in your batch file gives one **anonymous** musical opening (an "incipit", the first few bars of a movement, aria or part as catalogued in RISM) and up to four lettered **candidates**. For every candidate, decide whether it is the **same music** as the anonymous opening.

Any number of candidates may be the same music, including none. Do not assume one must match.

Each opening is given three ways:
- `pae` is the original Plaine & Easie code.
- `notes` is a bar-by-bar reading of the sounding pitches and durations, decoded by the Verovio music engine. Durations are w, h, q, e, s, 32nd, 64th, with a dot for a dotted note. `~` is a tie into the next note, `(g)` a grace note, and `[ ]` a chord.
- clef, key signature, time signature, voice and, for vocal music, the sung text.

Trust `notes` for pitch and rhythm. Use `pae` only to resolve doubts. Enharmonic spelling (G# vs Ab) is a guess and does not matter.

**same**: the melodic line agrees in pitch and rhythm for most of its length. Allow for:
- transposition to another key, octave or clef;
- copying differences: ornaments and grace notes, a tie versus a repeated note, a written-out versus an abbreviated figure, or one or two differing notes;
- one opening starting a few beats later than the other, such as a part entering after rests;
- the two being different parts of the same texture, but only if they clearly move together.

For vocal items, a matching text supports "same", but the music must still agree. The same text set to different music is **different**.

**different**: the two share only a generic figure, such as a scale, an arpeggio, repeated notes, a fanfare or a cadence formula. Also different: they agree for a few notes and then diverge, or the rhythm disagrees throughout.

**unsure**: genuinely undecidable from what is given, for example because one opening is too short.

Rules:
- Work only from the batch file. Do not use web search or any other tool to look anything up, and do not read any other file.
- Judge each candidate on its own evidence. Write down the pitches you compare, in your reasoning or your reason line, before you decide.

Write your answers as a JSON array to the answers file you are given, one object per item, in this format:

```json
[{"item": "T062",
  "candidates": {
    "A": {"verdict": "different", "reason": "starts on the 5th, rises; diverges at note 3"},
    "B": {"verdict": "same", "notes_agreeing": 14, "reason": "E E | E D C# ... identical pitches and rhythm a 4th lower; grace note added"}
  }}]
```

`notes_agreeing` is required for "same" verdicts. It is your count of notes that agree in pitch and rhythm.
