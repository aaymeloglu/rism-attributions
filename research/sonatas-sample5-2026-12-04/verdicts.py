"""Hand verdicts on the fifth sonatas sample's leads, 4 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    # confirmed, new
    ("1001035825", "Cirri", C, "secure", "new",
     "No. 1 of this anonymous London print of twelve keyboard sonatas (Welcker; incipit 1.1.1, 3/8) matches the opening of "
     "Sonata I of Ignazio Cirri's op. 1 organ sonatas (RISM 1001281527, the Dresden copy of the print) for all 12 notes of "
     "both incipits, rhythm and tie included. Only the first sonata of the London print is encoded."),
    ("1001081498", "Himmel", C, "secure", "new",
     "This violin part, headed 'I. SONATE' in a Kozłówka print (incipit 1.1.1, 'All[egr]o con foco'), matches the violin "
     "part of Himmel's 'Grand Sonate avec Violon et Violoncelle' in Munich (RISM 450056936, Allegro con foco) for all 12 "
     "notes of the Munich incipit, the rests and the scale from E included; the Kozłówka incipit runs on for another bar."),
    ("1001305438", "Koželuh", C, "secure", "new",
     "This Madrid 'Sonata para clave o forte Piano' (incipit 1.1.1, Allegro con brio) is Koželuh's D major sonata PosK "
     "XII:10: it matches the Dresden copy (RISM 211010112) for 21 notes, rhythm included, and three more attributed copies "
     "agree. The Dresden copy adds a grace note."),
    ("201001730", "Steibelt", C, "secure", "new",
     "This Leipzig 'Sonatina' (incipit 1.1.1, Grazioso, 6/8) matches 'Sonatina IV' of Steibelt's op. 86 (RISM 1001092816, the "
     "Dresden copy of the print) for 21 notes, rhythm included. The Leipzig record describes the piece as two eight-bar "
     "halves, so it may be only the opening section of Steibelt's movement."),
    ("400112674", "Vanhal", C, "secure", "new",
     "'Sonate II' in this Sarnen book for piano four hands is Vanhal's second sonata for four hands in Dresden (RISM "
     "1001168982, WeiV 12a.20): the primo of the opening Adagio (incipit 1.1.1, 12 notes) and of the second Adagio and the "
     "finale (incipits 1.3.1 and 1.4.1, 10 and 13 notes) match the Dresden incipits 1.1.1, 1.2.1 and 1.3.1, rhythm "
     "included. Dresden encodes its first movement as 'Adagio Allegro' under one incipit, so the Sarnen Allegro (1.2.1) "
     "has no counterpart there. A second copy (RISM 900009668) agrees."),
    ("700008118", "Mascitti", C, "secure", "new",
     "This Brussels violin sonata's Andante (incipit 1.1.1, 3/4) matches the Largo of Sonata 9 in Vienna's Mascitti "
     "manuscript of fifteen sonatas (RISM 600236340) for the first 12 notes, and then for two of the next three: Vienna "
     "opens with a sixteenth rather than an eighth, ties the C over the fourth bar where Brussels repeats it, and has C "
     "where Brussels has a second B flat."),
    ("806251914", "Corelli", C, "secure", "new",
     "'A new Sonnata', the first violin part dated 10 May 1693 in this London manuscript, is Corelli's B minor trio sonata "
     "op. 3 no. 4 (printed 1689) a tone lower, in A minor: its Largo, 'Canzona', Adagio and Presto (incipits 1.1.1 to "
     "1.4.1) match the Largo, Vivace, Adagio and Presto of the first violin in the Dresden copy of op. 3 (RISM 1001222610, "
     "incipits 1.1.1 to 1.4.1) for 19, 9, 9 and 20 notes, rhythm included; in the Largo one sixteenth differs. The London "
     "copy writes the Adagio in 3, Dresden in 3/8."),
    ("852035224", "Brengeri", C, "secure", "new",
     "This Montecassino 'Sonata per Cembalo con Violino Obligato' in E flat (incipit 1.1.1, Allegro comodo) matches the "
     "Allegro comodo of 'V Sonata per Cembalo, e Violino Obligato del Sig.r Luigi Brengeri' in the same library (RISM "
     "852016058, I-MC 1-C-17/18) for all 17 notes of the anonymous incipit, rhythm included. Both copies are on paper of "
     "the same size, 22.5 x 29.5 cm."),
    # confirmed, already documented
    ("469435400", "Pfeiffer", C, "disputed", "anonymous-record",
     "The anonymous record already gives the concordance: the Hamburg copy D-Hs M B/1685:13 (RISM 450015035), whose four "
     "movements match these four (incipits 1.1.1 to 1.4.1) for 11, 15, 8 and 5 notes. That copy's title page names "
     "Handel, with Graun crossed out; RISM gives it to Johann Pfeiffer as a conjecture, and it is HWV Anh. B 439 and "
     "GraunWV D:XV:149."),
    # probable
    ("450202326", "Pleyel", P, "secure", "new",
     "The 'Andante maestoso' of this Eichstätt violin duet (incipit 1.1.1, G major) is Pleyel's Hymne à la liberté, BenP "
     "705, a fifth higher: its first 10 notes match the voice of the Augsburg copy of the song (RISM 1001010484, incipit "
     "1.1.1, Maestoso, C major), the duet writing out the hymn's appoggiatura, and five more copies of the hymn agree. An "
     "arrangement of a vocal work for two violins; who made it is not known."),
    # rejected
    ("137659", "Gluck", R, "", "",
     "One note at an offset: this Berkeley violin sonata's bass (incipit 1.1.1, 12/8) against the first violin of an "
     "excerpt from Ipermestra (RISM 400110720, incipit 1.1.2, 3/4), a vocal work."),
    ("220039357", "Auberlen", R, "", "",
     "One or two notes at an offset: the bassoon's Andantino and Menuetto (incipits 1.2.1, 1.3.1) against the keyboard of "
     "the song 'An den Mond' (RISM 1001010474, incipit 1.1.1), a vocal work in another key and metre."),
    ("240411", "Duntz", R, "", "",
     "The local search's lead: the Allegro assai of this Salem violin duet (incipit 1.3.1) and the first violin of the "
     "Tutti of Duntz's cantata 'Die Starken bedürfen des Arztes nicht' (RISM 450109916, incipit 1.1.1, Vivace), a vocal "
     "work, both break the D major triad upward twice and then step down from B, the cantata at half the values; a stock "
     "figure, and the cantata's next bar goes on in figures the duet does not have."),
    ("455025933", "Hübner", R, "", "",
     "One note at an offset: an organ Larghetto in C (incipit 1.1.1) against the soprano of the sacred piece 'Solches ist "
     "eine Weise in Israel' (RISM 303000577), a vocal work in F."),
    ("500500385", "Just", R, "", "",
     "One note at an offset: this Cres sonatina's Allegretto in 3/4 (incipit 1.1.1) against an F major Allegro molto in "
     "2/4 (RISM 211020210)."),
    ("800262849", "Zelter", R, "", "",
     "A D major broken chord in quarters and eighths (incipit 1.1.1) has the same intervals as the A major triplet "
     "arpeggio of Zelter's song 'Wiedersehen' (RISM 452518041), a vocal work, in other values; and Zelter was born after "
     "Francis Withy, whose hand this Oxford copy is in, had died."),
    ("806928833", "Perissone", R, "", "",
     "One note at an offset: a viol Allemande (incipit 1.2.1) against the tenor of a sixteenth-century madrigal (RISM "
     "1001064304), a vocal work."),
    ("840028509", "Lazzarini", R, "", "",
     "A repeated note and its neighbours: this E minor Grave (incipit 1.1.1) against the soprano of a mass (RISM "
     "850624057), a vocal work, in other values."),
    ("850023613", "Zumsteeg", R, "", "",
     "An accompaniment figure: broken chords in eighths after eight bars' rest in this violin part (incipit 1.1.1, E flat) "
     "against the cello of Zumsteeg's Romanze (RISM 1001023016, incipit 1.1.2, F major), a vocal work."),
    ("850671330", "Zwing", R, "", "",
     "The same ten pitches a fourth apart, a rising triad and a turn back to the third, but in another rhythm and with "
     "the bar lines in other places: this C major keyboard opening (incipit 1.1.1) begins on the beat in eighths, the "
     "song 'An mein Klavier' (RISM 1001222267, a vocal work) with a dotted upbeat and quarters. A commonplace."),
    ("850694373", "Opletal", R, "", "",
     "A sequence at an offset: a stepwise figure repeated a step lower in this C major sonatina (incipit 1.1.1) against "
     "the same kind of sequence, from another point, in a D major écossaise (RISM 551002390)."),
]

if __name__ == "__main__":
    v = Verdicts("sonatas")
    for anon, comp, verdict, attribution, prior, note in ROWS:
        if verdict == R:
            v.reject(anon, comp, note)
        else:
            v.set(anon, comp, verdict, note, attribution=attribution, prior=prior)
    v.save()
    print("left:", [(e["anon"], e["composer"]) for e in v.todo()])
