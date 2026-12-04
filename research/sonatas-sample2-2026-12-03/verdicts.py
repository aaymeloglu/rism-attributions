"""Hand verdicts on the second sonatas sample's leads, 3 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    ("1001082261", "Mozart", P, "secure", "new",
     "A violin part headed 'Sonata III' whose Rondo Allegro (incipit 1.3.1) has the rondo theme of Mozart's D major sonata "
     "KV 311 (284c): after eight bars' rest it matches the Rondo of a Leipzig copy (RISM 230006297) and other copies over 12 "
     "pitches, rhythm and both grace notes included. The other two incipits match no compared copy, including two prints of "
     "KV 311 catalogued as arrangements (RISM 1001013819, 1001241200); their headings, 'Allegro con spiritoso' and 'Andante con "
     "expressione', keys and metres agree with KV 311, so the part is probably an accompaniment to it."),
    ("1001373695", "Graun, Johann", C, "secure", "new",
     "The Allegro (incipit 1.1.1) matches the first movement of Johann Gottlieb Graun's A major trio sonata GraunWV A:XV:13 "
     "(RISM 241109, Salem) and other copies, 19 notes in the same order; two E and two B are written as eighths here and "
     "as sixteenths there."),
    ("1001375972", "Schmoll", R, "", "", "Only a short turn figure agrees, offset, in another tempo and rhythm"),
    ("119728", "Knecht", P, "secure", "new",
     "After two introductory half notes, the harp's Allegro moderato (incipit 1.1.1) follows the opening of Knecht's Fugiertes "
     "Vorspiel (RISM 1001049715, LadK II/632) and its autograph (RISM 455018063): all 17 notes with the same rhythm, starting on "
     "E flat 4 against C5 (a major sixth lower, in a key a minor third higher), the harp holding where the organ rests. The line "
     "is a sequence of three-note scale steps, and a fugal prelude in a harp sonata needs explaining, so the match is probable; "
     "it concerns this opening only."),
    ("138841", "Poelitz", R, "", "", "Only a short contour agrees, offset, with a song in another metre and rhythm"),
    ("212001950", "Santini", R, "", "",
     "Only a stock chromatic subject (a falling line to the leading note) agrees, with a motet in Santini's own copy"),
    ("212001965", "Gasparini", R, "", "",
     "The Giga shares only the opening three-note groups and the leap to E with an aria; the aria holds the E where the Giga rests, and the lines part in the third bar"),
    ("220032288", "Hirschberger", U, "secure", "new",
     "The Presto (incipit 1.3.1, 3/8) has the pitches of the violin's second to fourth bars of a C major concerto under "
     "Hirschberger (RISM 1001011305, incipit 1.1.1, 2/4): C5 C4 C5, a falling scale from C5 to D4, then E4 C4, with a rest and "
     "other note values in the concerto. A falling scale after an octave leap is common, so it needs more of either."),
    ("240007615", "Guida", R, "", "", "Only a broken chord agrees, with a cello exercise"),
    ("405000390", "Mozart", C, "secure", "new",
     "All three incipits are the violin part of Mozart's F major violin sonata KV 376 (374d), set here for flute: the Allegro "
     "(incipit 1.1.1) matches a print (RISM 1001247931) and other copies, the Andante (incipit 1.2.1) a print "
     "(RISM 1001387638), the Rondeau (incipit 1.3.1) a Munich arrangement (RISM 1001053307) and other copies, rhythm "
     "included."),
    ("450065102", "Senaill", P, "secure", "anonymous-record",
     "The flute's Allegro (incipit 1.2.1) matches the Presto (incipit 1.1.1) of an A major sonata under Senaillé (RISM 340000011, "
     "Tokyo) and a second copy, a semitone higher, over 13 pitches, rhythm included. The other incipits match nothing, so the "
     "sonata may borrow one opening rather than be his; the anonymous record already says this movement's first five bars are "
     "those of the Tokyo sonata."),
    ("451509495", "Finger", C, "secure", "new",
     "The flute's Adagio (incipit 1.1.1) matches the Adagio of a D minor sonata under Finger (RISM 130264, in the Rochester "
     "collection whose table of contents names him) note for note over 12 pitches, rhythm included."),
    ("469388824", "Pichler", C, "name-only", "anonymous-record",
     "The flute's Capriccio Allegro (incipit 1.1.1) matches the flute part (incipit 1.1.2) of the Caprice of a Dresden sonata headed "
     "only 'Pichler' (RISM 212002050), and the movements follow the same order (Caprice, Tourne, Aria adagio, Menuet with Trio, "
     "Gigue). The Dresden record takes the surname from a Paris print, VI Sonates en trio, printed under Pichler's name, of which "
     "this is the second sonata, and cross-references Johann Melchior Pichler only as conjectural. The anonymous record already "
     "cites Gronefeld's catalogue and gives Pichler, Büchler and Pückler as possible composers."),
    ("500000641", "Schulthesius", C, "secure", "new",
     "Both encoded incipits, the Moderato and the Rondo, match the first and last movements of Schulthesius's E major sonata in Munich "
     "(RISM 450058244), rhythm included; the Moderato also matches two other copies. RISM's title gives D major, but the key "
     "signature has four sharps, as in the Munich copy."),
    ("540001753", "Filippo", C, "name-only", "new",
     "The keyboard's right hand (incipit 1.1.2) matches the Spiritoso (incipit 1.1.1) of an F major sonata headed only 'Filippo' "
     "in the same Novo mesto library (RISM 540001774), rhythm included; the two lines exchange an E and a G in the third bar and "
     "otherwise agree for 25 notes. The other incipit is the left hand."),
    ("600091432", "Hofmann", U, "secure", "new",
     "The cello's Allegro (incipit 1.1.1) follows the opening of Leopold Hofmann's A major concerto (RISM 450009821, GroF 49) "
     "an octave and a fifth lower, triplet and chromatic step included, but the anonymous incipit has only 8 notes."),
    ("655000357", "Schmitt", C, "secure", "comparator-record",
     "The Allegro moderato (incipit 1.1.1) matches the Warsaw sonatina under Joseph Schmitt (RISM 1001045640) note for note, grace "
     "notes included; the Warsaw record already lists this copy as a concordance."),
    ("702000713", "Corelli", C, "secure", "new",
     "The organ's Adagio (incipit 1.1.1) is the bass of the Preludio of Corelli's sonata MarC 2.11 in a London copy (RISM "
     "806550185): all 12 notes of the London incipit agree in pitch and dotted rhythm; the key signatures differ by one flat only."),
    ("704000589", "Campioni", C, "secure", "new",
     "All three incipits match Campioni's A major trio sonata FloC 1.6 (RISM 136122, Berkeley) and a second copy, rhythm included, "
     "with the first two in the other order: the first incipit, headed 'Sonata IV.', is its Allegro (incipit 1.2.1), and the Largo "
     "andante (incipit 1.2.1) its opening Largo andante (incipit 1.1.1)."),
    ("806250937", "Bononcini", P, "secure", "new",
     "The Largo (incipit 1.3.1) has, a tone higher, the pitches of an aria from Bononcini's opera Crispo: the opening (incipit "
     "1.1.1) of an excerpt in London (RISM 806157070) and of a second copy that gives the words 'Su questa man di latte', over "
     "12 pitches. The rhythm differs: the aria's dotted figures and rests are even eighths and held notes here, and a blind "
     "reader did not call them the same. Another anonymous sonata in the same manuscript (RISM 806250940) has this Largo a fourth "
     "higher."),
    ("850001909", "Graun, Carl", R, "", "", "Only a falling scale fragment agrees, offset, with a duettino in another rhythm"),
    ("850023718", "Vento", P, "secure", "new",
     "The Allegretto (incipit 1.1.1) opens like the Allegretto of a B flat major sonata under Vento (RISM 852029931) a fourth "
     "lower: the same ornamented figure twice, grace notes included, landing on F and then on G. Here it is a three-sixteenth "
     "pickup and lands on quarter notes followed by a sixteenth rest; there it follows a sixteenth rest and lands on eighths "
     "followed by a rest. At the third statement the lines part. Each record encodes only this incipit."),
    ("850029675", "Korbmann", P, "secure", "new",
     "The first violin's Allegro (incipit 1.1.1) is identical to a Karlsruhe contredanse under Korbmann (RISM 450050884), rhythm "
     "included, but over three bars only, most of them a broken-chord figure."),
    ("850508636", "Galuppi", C, "secure", "new",
     "The organ Presto (incipit 1.1.1) is the Giga Presto (incipit 1.3.1) of Galuppi's F major sonata TorG 12 (RISM 1001223123, "
     "Dresden) note for note over 15 pitches, rhythm included."),
    ("850508956", "Zipoli", C, "secure", "new",
     "The organ Allegro (incipit 1.1.1), titled 'Corrente' in this copy, matches a B minor Allegro under Zipoli in London (RISM "
     "800226454) note for note over 23 pitches, rhythm included, and a Rome copy also titled 'Corrente' (RISM 854004005)."),
    ("852034768", "Hasse", C, "secure", "new",
     "The Allegro (incipit 1.1.1) matches a B flat major keyboard sonata under Hasse (RISM 1001391045, HocH A.47) note for note "
     "over 17 pitches, grace note and rhythm included."),
    ("859000518", "Telemann", R, "", "", "Only broken chords agree, offset, with a cantata's opening"),
]

if __name__ == "__main__":
    v = Verdicts("sonatas")
    for anon, comp, verdict, attribution, prior, note in ROWS:
        if verdict == R:
            v.reject(anon, comp, note)
        else:
            v.set(anon, comp, verdict, note, attribution=attribution, prior=prior)
    v.save()

    # The overtures Müller lead's prior (the record calls RISM 301000539 a probable concordance), found by the
    # names_composer fix, and its interval: C4 against B flat 4 is a minor seventh lower, in a key a whole tone higher.
    o = Verdicts("overtures")
    o.set("300001535", "Müller", U,
          "Same rhythm and melody for three bars as no. 6 (incipit 1.6.1) of a wind arrangement of Müller's Der alte Überall und "
          "Nirgends (RISM 301000539), starting on C4 against B flat 4 (a minor seventh lower, in a key a whole tone higher); a rising "
          "triad and neighbour-note repetitions are too common to decide without more of either. The anonymous record already calls "
          "RISM 301000539 a probable concordance.", prior="anonymous-record")
    o.save()

    # The operas compilation lead's prior: the anonymous record says "Identification based on RISM ID 270002403, 270002405".
    op = Verdicts("operas")
    op.set("1001122975", "Compilations", C, "Matches no. 10 (incipits 1.13.1 and 1.13.2, 'Einen Koffer wird man se...', same words) of the pasticcio Der Kapellmeister aus Venedig, which RISM catalogues under 'Compilations'; this identifies the number, not a composer. The anonymous record already says its identification is based on RISM 270002403 and 270002405. RISM titles the anonymous copy D major, but its first incipit has no key signature.",
           attribution='work-only', prior="anonymous-record")
    op.save()
