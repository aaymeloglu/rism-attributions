"""Hand verdicts on the seventh sonatas sample's leads, 4 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    # confirmed, new
    ("1001355327", "Jommelli", C, "secure", "new",
     "'SONATA IV' of a London print of eight sonatas for two violins or flutes 'from the Selected Manuscripts of Several "
     "Eminent Italian Composers' (Longman, [1767-1776]; RISM 1001355283) is the G major trio of a Stuttgart manuscript "
     "headed 'Trio à due Violini col Basso | Del Sig:r Nicola Jomella' (RISM 1001358821, D-Sl Cod. mus. II 2° 320, "
     "Ascertained). The print's Allegro (incipit 1.1.1) has the 14 notes of the manuscript's Allegro (1.2.1), the second "
     "half of bar 2 written as a trilled dotted eighth and two 32nds where Stuttgart has an appoggiatura, an eighth and "
     "two sixteenths; the Rondeau. Allegro (1.3.1) matches the Allegro (1.3.1) for all 16 notes, rhythm included. The "
     "Larghetto (1.2.1), which comes first in Stuttgart (1.1.1), opens with the same figure, differently ornamented and "
     "with C natural for C sharp; it is not counted."),
    ("136770", "Bassani", C, "secure", "new",
     "This continuo part, 'Sonata: 7' among the manuscript additions to a Los Angeles copy of Purcell's 'Sonnata's of "
     "III parts' (incipit 1.1.1, Allegro, A major), rests four bars and then enters with the subject that opens the "
     "first violin of Bassani's A major 'Sonata 7.ma' (HasB 5/7; RISM 110089, US-Cu MS 959, and RISM 121160, US-AAu "
     "M312.4.B32, both incipit 1.1.1): the first 12 notes agree, rhythm included, until the bass cadences on a quarter "
     "note where the violin runs on. The attributed copies encode only the first violin, so this is a fugal entry of "
     "the same subject in the bass, and the sonata number agrees. RISM's key, A major, is written with two sharps in "
     "the anonymous part and in the Chicago copy (a three-sharp signature in the Ann Arbor copy), an older notation of "
     "the key, not a different one."),
    ("141670", "Brühl", C, "secure", "new",
     "'Sonata 4' in a Boston keyboard convolute (incipit 1.1.1, Allegro, E minor) is 'Sonata IV.' of the six harpsichord "
     "sonatas 'du Comte de Brühl de Martinskirch' in Dresden (RISM 211020220, D-Dl Mus.3719-T-1, incipit 1.1.1): all 18 "
     "notes and both grace notes agree, rhythm included."),
    ("400219252", "Giordani", C, "secure", "new",
     "The keyboard part of this incomplete Engelberg quartet for flute, violin and keyboard, 'Son. III:' (incipit "
     "1.1.1, C major), is the opening of Tommaso Giordani's C major quartet, 'Sonata III.' in Weimar (RISM 250001099, "
     "D-WRgs 32/465, violin, 'Brillante', incipit 1.1.1): all 19 notes agree, rhythm included. Two more attributed "
     "copies agree: a print in which it is 'SONATA V.' (RISM 1001329604) and an Austin manuscript (RISM 112267)."),
    ("450202298", "Weigl", C, "secure", "new",
     "'No: 3' of 'Variettes Amusantes', a volume of 40 violin duets in Eichstätt (incipit 1.1.1, Agitato) is the Agitato that is "
     "no. 4 of a piano potpourri on Joseph Weigl's opera Die Schweizer Familie (Vienna, Thadé Weigl, 1810; RISM "
     "551004895, incipit 1.4.1): all 12 notes and the grace note agree, rhythm included. Two neighbouring anonymous "
     "duets in the same volume open like the potpourri's nos. 1 and 3 (RISM 450202296, 450202297), so the set arranges "
     "numbers from the opera. The match identifies the music as Weigl's, not who arranged the duets. RISM's title "
     "key, E major, does not fit the incipit, which has one sharp and is in E minor, as is the potpourri's number. RISM "
     "dates the volume 1785-1795, before the opera (1809); it names the copyist Zink and other hands, and three "
     "consecutive duets following the potpourri's numbers point to a later entry, so that date is in question."),
    ("702000330", "Montanari", C, "secure", "new",
     "'Sonata 2:da' of a Leuven collection of trio sonatas (incipit 1.1.1, Allegro, D major) is the sonata a 3 'del "
     "Sig:r Ant.o Montanari' in Manchester (RISM 806549996, GB-Mp Ms. 580Ct51, incipit 1.1.1): all 13 notes agree, "
     "rhythm included, the opening quarter notes and rests and the turn figures after the change of metre (Leuven "
     "bars the opening in alla breve, Manchester in shorter bars)."),
    ("806250936", "Tessarini", C, "secure", "new",
     "'Sonata 1st' for treble and bass in William Wordsworth's music book of 1771 (London) is Tessarini's B flat violin "
     "sonata 'Sonata II' in Brussels (RISM 700009583, B-Br Ms II 4329 Mus) in all four encoded movements: the Largo "
     "(incipit 1.1.1) for all 9 notes of the Brussels incipit (London repeats the B that Brussels ties over the bar), "
     "the Vivace (1.2.1) for 20, the Andante (1.3.1) for 19 and the Allegro (1.4.1) for 12, each against the incipit of "
     "the same number, rhythm included. A Lotti aria returned by the search shares only the final Allegro's opening "
     "scale."),
    ("850694377", "Cimarosa", C, "secure", "new",
     "'Sonata Prima' of four anonymous harpsichord sonatas from San Severo (I-SSVcap Ms 464, incipit 1.1.1, G major) is "
     "the third of the 'Sonate per Organo Del Sig.r D. Domenico Cimarosa' in the same library (RISM 850692222, Ms "
     "457@3, incipit 1.1.1): all 21 notes agree, rhythm included. The other three sonatas of Ms 464 open like nos. 9, 11 "
     "and 2 of Ms 457 (RISM 850692709, 850692878, 850692221); they are outside this sample."),
    # confirmed, new, qualified
    ("400187603", "Pleyel", C, "uncertain", "new",
     "This two-movement 'Sonatina' in a Basel keyboard book is the Pleyel 'Sonata I.' of a D-SAAsm manuscript (RISM "
     "1001124530, B III-23a), an arrangement of the second movement of the quartet BenP 337 and the third of BenP 332: "
     "the Amoroso (incipit 1.1.1) matches the Amoroso (1.1.1) for all 15 notes and the grace note, and the Rondo (1.2.1) "
     "the Rondo (1.2.1) for all 13 notes and both grace notes, rhythm included (that copy encodes the third bar without "
     "separate values). Three quartet copies have the Amoroso as 'Amoroso con sordini', and the rondo has more copies, "
     "one of which, Warsaw M.R.0440 (RISM 1001089378), qualifies the attribution as alleged; the rest do not. The blind "
     "reader also read as the same an anonymous Sarnen keyboard copy of the Amoroso (RISM 408004228), and the rondo in "
     "a Leipzig ballet pasticcio (RISM 201007209) and two André arrangements catalogued under Compilations (RISM "
     "301000880, 301000582), all noted with an earlier Pleyel match (850684964)."),
    ("704002075", "Corelli", C, "uncertain", "new",
     "'Sonata dexima' of a Brussels book of fourteen sonatas (incipit 1.1.1, Allegro, F major) is the second of '6 "
     "Sonate' in Uppsala (RISM 190006333, S-Uu Instr. mus. i hs. 2:1, incipit 1.2.1), which RISM gives to Corelli as "
     "conjectural, not in Marx's catalogue (MarC deest): all 12 notes agree, rhythm included. 'Sonatte nonna' of the "
     "same Brussels book (RISM 704002074) opens like the Uppsala set's first sonata (incipit 1.1.1), one pitch apart, so "
     "the Brussels book has the first two Uppsala sonatas in order. The attribution is only conjectural."),
    ("851000021", "Chiabrano", C, "name-only", "new",
     "This Milan violin sonata (incipit 1.1.1, Allegro, B flat) is the sonata 'Del Signore Scabrange' in Brussels, "
     "'Sonata 4' (RISM 704004011, B-Bc 5661/3, incipit 1.1.1): all 14 notes agree, rhythm included; the Brussels "
     "record notes a second copy there (5661/4) headed 'Del Signor Chabran'. Both copies name only Chabran; RISM "
     "identifies him as Carlo Giuseppe Valentino Chiabrano. Another anonymous Brussels copy, marked 'Ch.' in its corner "
     "(RISM 702000434, B-Bc 73128), has the same opening, read as the same in the blind round."),
    ("851002254", "Colla", C, "name-only", "new",
     "An unfinished organ sonata in a Milan keyboard collection (incipit 1.1.1, Allegro, B flat) is a harpsichord sonata "
     "of a book in the same private library titled 'Suonate p. il Cembalo 1781 Colla 1798' (RISM 851003185, "
     "I-Mdemicheli MSS.Mus 50, incipit 1.1.1): all 14 notes of the anonymous incipit agree, rhythm included. RISM "
     "heads the book's other sonatas only 'Colla', an unidentified composer. The same book holds three Galuppi sonatas "
     "(RISM 851003183, 851003186, 851003187; two with Torrefranca numbers), so 'Colla' on its title page may name the "
     "owner or copyist rather than the composer."),
    ("852031788", "Ozi", C, "uncertain", "new",
     "This 'Air de Telemaque' for harpsichord (incipit 1.1.1, Grazioso, G major) is no. 6 of Ozi's 'Nouvelle suite de "
     "pièces d'harmonie' no. 22 (RISM 1001381972, part of 1001381960), headed 'Air de danse de la Toison d'or', in its "
     "first clarinet a minor third higher (incipit 1.1.1): all 12 notes agree, rhythm and the grace note included. RISM's "
     "heading on that copy is Ozi, who arranged the suite ('Airs et Ariettes d'Opera ... Arrangées ... par M. Ozi'); the "
     "air is from Vogel's La Toison d'or (1786), which RISM cross-references there, and a Lille catalogue of 1839 lists "
     "music from Vogel's Toison d'or 'intercalée dans le ballet de Télémaque' (Gardel, 1790), which accounts for this "
     "copy's title. The composer of the air rests on the suite's heading and that catalogue, not on a Vogel copy.",
     "Vogel, Johann Christoph (1758-1788)"),
    # confirmed, already documented
    ("240007632", "Körn", C, "name-only", "anonymous-record",
     "The anonymous record already says this Schwerin flute sonata is in Berlin Mus.ms. 11826/102 under 'Körn' and "
     "that no such composer could be traced. The Andante (incipit 1.1.1) matches that copy's only incipit (RISM "
     "452025492, 1.1.1) for all 15 notes, rhythm included; its other movements are not encoded there."),
    ("400112629", "Vschejanski", C, "uncertain", "comparator-record",
     "The Bratislava 'Sonatina III' (RISM 1001360462, SK-BRj HJ 235), headed Philipp Vschejanski as alleged, already "
     "cites this Sarnen copy. All four movements agree: the Cadenza (incipit 1.1.1) for 13 notes, the Marcia (1.2.1) for "
     "all 17 notes of the Bratislava incipit, the Rondo (1.4.1) for 17 and the grace note, each against the incipit of "
     "the same number, and the Andante gratioso (1.3.1) has the same 12 notes, though Bratislava's incipit is headed "
     "2/4 and adds a grace note."),
    ("650006532", "Hoffmeister", C, "disputed", "anonymous-record",
     "'N.ro 3. in D.' of three Stams flute duets titled 'Del Sig.re Hoffmeister et Pleyel', which RISM leaves anonymous "
     "because they are in neither composer's catalogue, has two movements of Hoffmeister's 'TRIO IV.' in C for two "
     "violins and cello (print, RISM 1001064606), a tone higher: the Menuetto (incipit 1.2.1) matches the Menuetto "
     "(1.2.1) for all 16 notes and the Rondo Allegro (1.5.1) the Rondo Allegro (1.4.1) for 11, rhythm included. The "
     "duet's Marche Vivace (1.1.1) and Adagio (1.4.1) differ from the trio's Allegro and Poco Adagio, so the rest of the "
     "duet, and its title's pairing of two composers, are not settled by this."),
    # unresolved
    ("119777", "Ristori", U, "secure", "new",
     "The opening of this Berkeley violin sonata, 'Sonata 7' (incipit 1.1.1, Allegro, B flat), has a minor third higher the 11 "
     "notes and rhythm of the first violin of an aria in Ristori's Cleonice (Dresden autograph, 1718; RISM 211010394, "
     "incipit 1.47.1): a rising line in repeated eighths, a stock opening. The violin rests where the aria goes on, and "
     "the sonata's incipit ends there; one incipit, nothing further to compare."),
    ("650006784", "Galuppi", U, "disputed", "new",
     "The Rondo Allegro of this Stams sonata (incipit 1.3.1, 6/8, D major) has the 11 pitches, a fourth higher, of "
     "'Ne' giorni tuoi felici', the duet from Galuppi's L'Olimpiade (RISM 106436, incipit 1.1.2, and four more copies), "
     "with the appoggiaturas written out as eighths, in 6/8 against the duet's alla breve. A rondo on the duet's tune, "
     "or the common falling figure of both; the sonata's other three incipits do not match it. One Basel copy of the duet "
     "(RISM 400006551) is headed 'Del Sig.r Carlo Monza'."),
    ("469490000", "Hamel", U, "name-only", "new",
     "The Allegretto of this Berlin trio (incipit 1.1.1, 3/4, C major) has a tone lower the pitch line of the Andante of "
     "a Prague divertimento headed 'Hamel' (RISM 551006415, incipit 1.7.1): the first bar agrees in rhythm, then the "
     "divertimento ornaments the same line with sixteenths where the trio has dotted eighths and quarters. Same tune "
     "or a shared formula; 'Hamel' is not an identifiable composer, and the trio's record cross-references C. P. E. "
     "Bach."),
    ("500500390", "Poißl", U, "secure", "new",
     "The Andante of this Križevci keyboard sonata (incipit 1.1.1, 2/4, G major) has a fourth lower the 16 pitches of "
     "the flute in the 'Qui tollis' Larghetto of Poißl's E flat Mass in Dresden (RISM 1001182803, incipit 1.3.1, 3/4): "
     "the dotted second and fourth bars agree, but the turn on the first beat is four sixteenths in the sonata and two "
     "grace notes before quarters in the Mass, and the metres differ. The same melody recast, or a shared figure."),
    ("850019468", "Bühler", U, "secure", "new",
     "This Rome organ sonata's Allegro (incipit 1.1.1, 3/8, C major) has the pitches of the opening of Franz Bühler's "
     "hymn 'Jesu dulcis memoria' (print, RISM 400108836, incipit 1.1.1, 2/4), E E D D C, a turn and C, then E E D, one "
     "D short at the cadence, in another metre and rhythm (even eighths and sixteenths against a dotted eighth and two "
     "32nds). A stepwise descent; the same tune, or a coincidence."),
    # rejected
    ("190015675", "Zelenka", R, "", "",
     "Eight pitches only, at an offset: the gamba's first bars (incipit 1.1.1, alla breve) against the soprano of an "
     "Agnus Dei (RISM 1001000582, incipit 1.6.2) in 3/4, in other values."),
    ("212002083", "Luparini", R, "", "",
     "No incipit agrees on comparison: RISM's search returned this trio's Adagio first violin (incipit 1.2.2), seven "
     "notes of repeated sixteenths, against the repeated sixteenths of a Luparini Alma redemptoris mater (RISM "
     "1001218980)."),
    ("390000049", "Candotti", R, "", "",
     "Repeated Cs: seven notes of an organ sonata copied about 1783-1790 against a Kyrie by Candotti, who was born in "
     "1809 (RISM 850039976), in other values."),
    ("455032325", "Grimm", R, "", "",
     "The Adagio's cello line in half and quarter notes (incipit 1.2.1, 3/4) against the dotted figures of a Larghetto "
     "in 3/8 (RISM 220010216), from its third note: same pitches, other rhythm."),
    ("550402114", "Glauning", R, "", "",
     "The Trio's flute line (incipit 1.3.1, 3/4) against a chorale melody in common time (RISM 450112797) from its "
     "second note: a stepwise line in other values."),
    ("550504002", "Quaglia", R, "", "",
     "A broken chord: eight notes of an E flat arpeggio (incipit 1.1.1, 2/4) against a Tantum ergo in 3/4 (RISM "
     "851002040), in other values."),
    ("600236675", "Rosetti", R, "", "",
     "Ten pitches in other values: the Adagio in common time (incipit 1.1.1) against the bassoon's 6/8 Rondo of a "
     "Rosetti concerto (RISM 240003743, MurR C69), neighbour-note figures."),
    ("650006532", "Pleyel", R, "", "",
     "Six pitches at an offset: the Trio (incipit 1.3.1) against a broken-chord Menuetto of a Pleyel symphony (RISM "
     "1001377180). Two of this duet's movements are Hoffmeister's (see that verdict)."),
    ("702000332", "Stössel", R, "", "",
     "Five notes: a falling fifth and repeated eighths (incipit 1.1.1, 3/4) against an organ part in common time "
     "(RISM 454501265)."),
    ("703004024", "Rathgeber", R, "", "",
     "Scales: the organ's falling and rising sixteenths (incipit 1.1.1, common time) against the scales of a Gloria's "
     "'Et in terra pax' in 3/4 (RISM 1001035881), which begins with repeated notes."),
    ("850605938", "Sacchini", R, "", "",
     "Seven pitches at an offset: the harp's dotted figures in 2/4 (incipit 1.1.1) against the broken chords of a 6/8 "
     "Andante in a Sacchini trio (RISM 1001391191)."),
    ("850608797", "Zelter", R, "", "",
     "Nine pitches from the eighth note of a singing exercise (RISM 452522539, a scale and repeated notes) against the "
     "keyboard quartet's dotted opening (incipit 1.1.1), in other values."),
]

if __name__ == "__main__":
    v = Verdicts("sonatas")
    for anon, comp, verdict, attribution, prior, note, *rest in ROWS:
        if verdict == R:
            v.reject(anon, comp, note)
        else:
            v.set(anon, comp, verdict, note, attribution=attribution, prior=prior, identity=rest[0] if rest else "")
    v.save()
    print("left:", [(e["anon"], e["composer"]) for e in v.todo()])
