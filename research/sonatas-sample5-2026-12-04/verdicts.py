"""Hand verdicts on the fifth sonatas sample's leads, 4 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    # confirmed, new
    ("1001035825", "Cirri", C, "secure", "new",
     "No. 1 of this anonymous London print of twelve keyboard sonatas (probably Welcker's: RISM gives '[London, Peter "
     "Welcker?]'; incipit 1.1.1, 3/8) matches the opening of "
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
     "has no counterpart there. A second copy, at New Haven (RISM 900009668, WeiV 12a.20), agrees in all three. Two anonymous "
     "items of one Oberbüren manuscript, CH-OB MS 4, are also this sonata: an Adagio in F (RISM 400227407) has all 16 "
     "notes of the Sarnen second Adagio and an Allegro in C (RISM 400227408) all 13 of its finale."),
    ("700008118", "Mascitti", C, "secure", "new",
     "This Brussels violin sonata is Mascitti's op. 2 no. 9. Its Andante (incipit 1.1.1, 3/4) matches the Largo of Sonata 9 "
     "in Vienna's Mascitti manuscript of fifteen sonatas (RISM 600236340) for the first 12 notes, and then for two of the "
     "next three: Vienna opens with a sixteenth rather than an eighth, ties the C over the fourth bar where Brussels "
     "repeats it, and has C where Brussels has a second B flat. A Rostock copy, 'SONATA. IX.' in a manuscript of "
     "Mascitti's 'Opera Seconda' (RISM 1001152605, D-ROu Mus. Saec. XVII.18-29), agrees in more: its bass (1.1.2) is "
     "the Brussels bass (1.1.2) through its last note, and its Gavotta (1.4.1) is the Brussels Gavotte (1.2.1) through "
     "its last note, each differing only in a tie. The Brussels Air (1.3.1) shares the first and third bars of the "
     "Rostock Sarabanta (1.3.1) and differs between them. The search had not returned the Rostock copy."),
    ("806251914", "Corelli", C, "secure", "new",
     "'A new Sonnata', the first violin part dated 10 May 1693 in this London manuscript, is Corelli's B minor trio sonata "
     "op. 3 no. 4 (printed 1689) a tone lower, in A minor: all four encoded openings, its Largo, 'Canzona', Adagio and "
     "Presto (incipits 1.1.1 to 1.4.1), match the Largo, Vivace, Adagio and Presto of the first violin in the Dresden copy "
     "of op. 3 (RISM 1001222610, incipits 1.1.1 to 1.4.1). The London incipits have 19, 9, 9 and 19 notes. The Canzona "
     "and Adagio agree throughout; the Largo and Presto agree in 18 of 19, rhythm included. In the Largo the eighth "
     "note is A where Dresden has C sharp, and the rest after it is an eighth where Dresden has a quarter; in the "
     "Presto the fifteenth note is B in both copies, so not transposed. The London copy writes the Adagio in 3, Dresden "
     "in 3/8. The local search's hits under J. S. Bach on the Canzona include BWV 579 (RISM 200020988), titled 'Fuge über "
     "ein Thema von Corelli' (MarC 3.4/2), a fugue on this movement's subject."),
    ("852035224", "Brengeri", C, "secure", "new",
     "This Montecassino 'Sonata per Cembalo con Violino Obligato' in E flat (incipit 1.1.1, Allegro comodo) matches the "
     "Allegro comodo of 'V Sonata per Cembalo, e Violino Obligato del Sig.r Luigi Brengeri' in the same library (RISM "
     "852016058, I-MC 1-C-17/18) for all 17 notes of the anonymous incipit, rhythm included. Both copies are on paper of "
     "the same size, 22.5 x 29.5 cm."),
    # confirmed, already documented
    ("469435400", "Pfeiffer", C, "disputed", "anonymous-record",
     "The anonymous record already gives the concordance: the Hamburg copy D-Hs M B/1685:13 (RISM 450015035), whose four "
     "movements match these four (incipits 1.1.1 to 1.4.1) for 11, 15, 8 and 5 notes; the Hamburg finale's five notes "
     "are only the opening turn, which a blind reader could not decide on, so the finale is not counted. That copy's title page names "
     "Handel, with Graun crossed out; RISM gives it to Johann Pfeiffer as a conjecture, and it is HWV Anh. B 439 and "
     "GraunWV D:XV:149."),
    # probable
    ("450202326", "Pleyel", P, "secure", "new",
     "The 'Andante maestoso' of this Eichstätt violin duet (incipit 1.1.1, G major) is Pleyel's Hymne à la liberté, BenP "
     "705, a fifth higher: its first 10 notes match the voice of the Ulm copy of the song (Stadtarchiv Ulm, D-Ua H Wagner "
     "12, headed 'Chant'; RISM 1001010484, incipit 1.1.1, Maestoso, C major), the duet writing out the hymn's appoggiatura, and five more copies of the hymn agree. An "
     "arrangement of a vocal work for two violins; who made it is not known."),
    # rejected
    ("137659", "Gluck", R, "", "",
     "Same pitches, other music: all 10 notes of this Berkeley violin sonata's bass (incipit 1.1.1, Adagio, 12/8), F "
     "sharp, G, A, three A's an octave down, then G, F sharp, E, D, are, two octaves lower, the first violin of an excerpt "
     "from Ipermestra (RISM 400110720, incipit 1.1.2, 3/4) from its second note; but the bass moves in eighths where the "
     "violin holds half notes, a falling D major line both, in a vocal work."),
    ("220039357", "Auberlen", R, "", "",
     "Shared steps in other rhythms: the bassoon's Andantino and Menuetto (incipits 1.2.1, 1.3.1) share eight and ten "
     "pitches, grace notes aside, with the keyboard of the song 'An den Mond' (RISM 1001010474, incipit 1.1.1), but the "
     "song's dotted quarters and 32nd-note turns are not the Andantino's sixteenths or the Menuetto's quarter-note steps "
     "and rests; a vocal work in another key."),
    ("240411", "Duntz", R, "", "",
     "The local search's lead: the Allegro assai of this Salem violin duet (incipit 1.3.1) and the first violin of the "
     "Tutti of Duntz's cantata 'Die Starken bedürfen des Arztes nicht' (RISM 450109916, incipit 1.1.1, Vivace), a vocal "
     "work, both break the D major triad upward twice and then step down from B, the cantata at half the values. All 13 "
     "notes of the duet's incipit occur in the cantata (and in a second copy, RISM 450111710), but within them the duet "
     "holds B across a tie where the cantata starts a 32nd-note turn on B. A stock figure."),
    ("455025933", "Hübner", R, "", "",
     "Same pitches, other rhythm: an organ Larghetto in C (incipit 1.1.1) shares nine successive pitches (repeated notes "
     "counted once), transposed, "
     "with the soprano of the sacred piece 'Solches ist eine Weise in Israel' (RISM 303000577), a vocal work in F, but "
     "the organ runs in sixteenths where the voice holds quarters and halves between rests."),
    ("500500385", "Just", U, "secure", "new",
     "Eleven notes in diminution: this Cres sonatina's C major Allegretto in 3/4 (incipit 1.1.1: G, C, E, then D, C sharp, "
     "D, E, D, then G, D, F) is notes 6 to 16 of the F major Allegro molto in 2/4 of a Dresden sonata under Just (RISM "
     "211020210, 1.1.1), which has them a fourth higher and at a quarter of the values, chromatic turn and leap included, "
     "after an opening turn of 32nd notes the Cres copy does not have. The Dresden incipit then lengthens the phrase end, rests and ends "
     "on B flat. One part of each and a metre that differs; relationship open."),
    ("800262849", "Zelter", R, "", "",
     "A D major broken chord in quarters, eighths and sixteenths (incipit 1.1.1) has the same intervals as the A major triplet "
     "arpeggio of Zelter's song 'Wiedersehen' (RISM 452518041), a vocal work, in other values; and Zelter was born after "
     "Francis Withy, whose hand this Oxford copy is in, had died."),
    ("806928833", "Perissone", R, "", "",
     "Same pitches, other rhythm: all nine notes of a viol Allemande (incipit 1.2.1) occur, a fourth higher, in the tenor "
     "of the seconda parte of a sixteenth-century madrigal (RISM 1001064304, incipit 1.2.1), a vocal work, but in "
     "semibreves, minims and semiminims against the Allemande's eighths and dotted quarter."),
    ("840028509", "Lazzarini", R, "", "",
     "A repeated note and its neighbours: this E minor Grave (incipit 1.1.1) shares eight pitches (repeated notes counted "
     "once), transposed, with "
     "the soprano of a mass (RISM 850624057), a vocal work, in other values, and the two then diverge."),
    ("850023613", "Zumsteeg", R, "", "",
     "An accompaniment figure: broken chords in eighths after eight bars' rest in this violin part (incipit 1.1.1, E flat) "
     "against the cello of Zumsteeg's Romanze (RISM 1001023016, incipit 1.1.2, F major), a vocal work."),
    ("850671330", "Zwing", R, "", "",
     "The same ten pitches a fourth apart, a rising triad and a turn back to the third, but in another rhythm and with "
     "the bar lines in other places: this C major keyboard opening (incipit 1.1.1) begins on the beat in eighths, the "
     "song 'An mein Klavier' (RISM 1001222267, a vocal work) with a dotted upbeat and quarters. A commonplace."),
    ("850694373", "Opletal", U, "secure", "new",
     "Fifteen notes a tone apart: this C major sonatina in 2/4 (incipit 1.1.1: C, D, E, E, D, C, D, E, F, F, E, D, D, C, "
     "B) is notes 7 to 21 of Opletal's D major écossaise in 2/4 (Prague, RISM 551002390, 1.1.1), a tone higher with the "
     "same spacing, after the écossaise has stated the figure once; the pickup, two bars and the next downbeat agree, then the "
     "cadences differ. A stepwise sequence and the opening of one part of each; relationship open."),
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
