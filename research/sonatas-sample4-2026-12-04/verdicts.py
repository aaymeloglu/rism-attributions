"""Hand verdicts on the fourth sonatas sample's leads, 4 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    # confirmed, new
    ("450030110", "Pleyel", C, "secure", "new",
     "'Sonata II' of these three sonatas for piano four hands (incipit 1.1.1, Allegro moderato) is the first movement of "
     "Pleyel's C major quintet BenP 273: it matches the first violin of the Warsaw parts (RISM 1001097081) for 20 notes, rhythm "
     "included, and seven more attributed copies agree. A keyboard arrangement of the quintet; who made it is not known."),
    ("702000451", "Chiabrano", C, "name-only", "new",
     "The Allegro (incipit 1.1.1) of this violin sonata matches the Allegro of the sonata 'Del Signore Chabran' in another "
     "Brussels manuscript (RISM 704004012, B-Bc 5661/5, 'Sonata 5.') for all 15 notes, rhythm included, and the anonymous "
     "record's third movement is a Rondeau, as in that copy ('Rondau. Allegro'). The anonymous bass part is marked 'Ch.' in "
     "its corner, which the record notes but does not resolve. The "
     "attributed copy names only 'Chabran'; RISM identifies him as Carlo Giuseppe Valentino Chiabrano, and the reference "
     "works reached do not settle which of the Chiabrano brothers wrote the violin sonatas published as Chabran's."),
    ("704002071", "Mascitti", C, "secure", "new",
     "The Adagio of 'Sonata sexta' (incipit 1.1.1) matches the Adagio of the sonata 'Decima Terza Di Michele' in Harvard's "
     "Mascitti manuscript (RISM 101353) for 14 notes; the Harvard copy dots one pair of eighths. The Harvard record encodes "
     "only that movement, so the other four (incipits 1.2.1 to 1.5.1) cannot be compared. The Harvard caption says only "
     "'Di Michele'; RISM gives the composer as Mascitti, ascertained, in a volume of 69 violin sonatas."),
    ("850613683", "Rossi", C, "secure", "new",
     "The andante of this Vatican 'Sonata Per Cembalo' (incipit 1.1.1, about 1790) matches the Andantino of the 'Sonata "
     "p[er] Cimbalo dell'Abb[at]e de Rossi' in Brussels (RISM 701003218) for 18 notes, the rests and 32nd-note turns included; "
     "the Brussels copy has two sixteenths where this copy has two eighths. The "
     "Brussels copy names only the 'Abbate de Rossi'; RISM identifies him as Lorenzo de Rossi."),
    ("850624601", "Marcello", C, "secure", "new",
     "This incomplete organ piece (incipit 1.1.1) is the Presto in 12/8 of Benedetto Marcello's G minor harpsichord sonata "
     "SelM C736a: it matches incipit 1.3.1, the Presto, of the Salzburg copy (RISM 659003667, Sonata 7 of 18) for 17 notes, "
     "rhythm included. The anonymous copy writes one flat for the key, the Salzburg copy two."),
    ("852034216", "Vento", C, "secure", "new",
     "The opening Andante (incipit 1.1.1) of the third of these six Montecassino sonatas (6-E-1/8c) matches Vento's F major "
     "sonata for harpsichord and violin: 'Sonata Terza' in Los Angeles (RISM 125681) for 19 notes, and two Montecassino "
     "copies, 'Sonata Quinta ... Del Sig.r D. Matthias Vento' (RISM 852028174) and 'Son. 3.' (RISM 852029912), which "
     "cross-reference each other but not this copy. The copies differ in a few note values of the turns."),
    ("137868", "Valentini", C, "secure", "new",
     "This cello 'airia' in A major (incipit 1.1.1) is the Allegro (incipit 1.2.1) of 'Allettamento Quarto', Valentini's op. "
     "8 no. 4 in B major (RISM 212003617, the 1714 print in Dresden), a ninth lower: three bars agree "
     "with the rests, the anonymous incipit writing two of the repeated-note groups as triplets. Who arranged the violin "
     "movement for cello, and when, the record does not say."),
    ("702000704", "Corelli", C, "secure", "new",
     "The organ part of 'Sonata Secunda' in a Leuven set of twelve (incipit 1.1.1, Adagio) matches the bass of Corelli's op. 2 "
     "no. 2 in D minor, MarC 2.2 ('Sonata 2 In Opera 2.da Corelli', RISM 900001905, New Haven, headed Allemanda. Allegro) "
     "for all 12 notes of that incipit, rhythm included; the Leuven part continues. Only the bass can be "
     "compared: Leuven's two other parts are missing and New Haven has only the bass. Op. 2 is also a set of twelve. RISM's title says D minor; both "
     "parts are written without a key signature, an older notation."),
    ("469409518", "Tartini", C, "uncertain", "new",
     "This untitled G major movement for two treble instruments (incipit 1.1.1) matches the Allegro (incipit 1.2.1) of "
     "'Duetto III' for two violas in the Sing-Akademie (RISM 469397003), a fifth lower there, for 15 notes with the ties and "
     "rests. RISM gives that duet to Tartini only as alleged, and it is not in Brainard's catalogue."),
    ("851002425", "Cattenacci", C, "secure", "new",
     "The organ piece (incipit 1.1.1) matches the 'Offertorio', the fourth of six organ sonatas 'per l'Offertorio Del P. "
     "Gian Domenico Cattenacci Minore Osservante' at Montecassino (RISM 852035157), for 11 notes, rest and rhythm included, "
     "encoded in 4/2 here (the record gives the original sign as cut time) and cut time there. RISM dates the anonymous copy 1750-1799; Cattenacci, a Milanese Franciscan "
     "organist who published Sonate d'organo in Milan in 1791-1792, died about 1800 (RISM's '1800c+'), so the date fits."),
    # confirmed, uncertain or already documented
    ("850684964", "Pleyel", C, "uncertain", "new",
     "The Allegro in 6/8 of this Sonatine (incipit 1.1.1) is the Rondeau (incipit 1.3.1) of Pleyel's G major quartet BenP "
     "332, matching the Paris print by Imbault (RISM 1001352164, its Dresden copy) for all six bars of the anonymous incipit, rhythm included, one grace note apart; 27 more sources under Pleyel agree. "
     "One of them, Warsaw M.R.0440 (RISM 1001089378), qualifies the attribution as alleged, the rest do not. A keyboard "
     "arrangement of the rondo; two Wrocław 'Sonatina II' arrangements by André "
     "for two flutes and for two bassoons, catalogued under Compilations (RISM 301000880, 301000582; BenP 515/1 and "
     "332/3), and a Leipzig ballet pasticcio (RISM 201007209) also have it."),
    ("1001069600", "Pleyel", C, "work-only", "anonymous-record",
     "The theme of these variations headed 'Sonata' (incipit 1.1.1) is the Romance (incipit 1.2.1) of a Pleyel trio print "
     "(RISM 1001352998, which cites BenP 383, 357 and 322), the same tune at the same pitch. The anonymous record already names Pleyel for the "
     "theme from two other copies and says its four variations differ from theirs; one comparator (RISM 400013626) gives "
     "Pleyel as doubtful. This identifies the theme, not the variations."),
    ("212001926", "Leclair", C, "secure", "anonymous-record",
     "The second movement (incipit 1.2.1) matches the Allemanda of the Dresden copy of Leclair's sonata op. 1 no. 7 (RISM "
     "212001656) through the end of its incipit, rhythm included. The anonymous record's 2019 note already says so and that the other movements are "
     "anonymous; the Largo (incipit 1.3.1) does not match that sonata's Aria."),
    ("450031917", "Lapis", C, "secure", "comparator-record",
     "The first movement of 'Sonata 3' (incipit 1.1.1) matches a Lapis Vivace in Beuerberg (RISM 1001298685) for 16 notes "
     "and an untitled Munich copy (RISM 450058410); the Munich record already cites this source as its concordance."),
    ("700008505", "Lapis", C, "secure", "comparator-record",
     "The Allegro, Andante and Vivace of this Brussels sonata (incipits 1.1.1, 1.2.1, 1.4.1) match Lapis movements in the "
     "Beuerberg manuscript headed 'Sonate di Santo Lapis' (RISM 1001298937, incipits 1.1.1 and 1.2.1; RISM 1001298921, "
     "incipit 1.1.1, Vivace), rhythm included. Both Beuerberg records already cite this source. In the Vivace Brussels has four even sixteenths where Beuerberg has a triplet and an eighth."),
    ("469223300", "Hasse", C, "uncertain", "anonymous-record",
     "The anonymous record already says this quartet is based on Hasse's F major sonata for oboe, bassoon, violin and cello "
     "(D-B Mus.ms. 9630, RISM 452020540): the Largo (incipit 1.1.1) matches it for 18 notes a major third higher. The Allegro non "
     "molto and Allegretto (incipits 1.2.1, 1.3.1) match incipits 1.2.1 and 1.4.1 (Allegretto ma un poco) of a Hasse "
     "concerto in Dresden (RISM 270000427). The record adds that the Largo departs from the sonata later and that the arranger is unknown. One comparator (RISM 1001081907) gives Hasse only conjecturally, and cites a Handel attribution for its E minor trio."),
    # probable
    ("250000622", "Asplmayr", P, "secure", "new",
     "The Presto (incipit 1.5.1) of this seven-movement 'Sonata pour le Clavecin e Violon' matches the Sinfonia (incipit "
     "1.1.1) of an Asplmayr ballet in Hamburg (RISM 451501571, RieA deest) an octave lower for all four bars, rhythm included. "
     "None of the other encoded incipits matches (the Trio has no notes encoded), so the sonata may be a compilation; this identifies one movement. "
     "RISM's title says D major, while the opening Largo (incipit 1.1.1) has one flat."),
    ("850711545", "Paisiello", P, "secure", "new",
     "This violin 'allegro' in C (incipit 1.1.1) matches the sinfonia of Paisiello's I giuochi d'Agrigento (RobP 1.84) a "
     "tone lower, in the Parma score (RISM 850777969) and seven more records: a held tonic and a falling arpeggio twice, then "
     "a turn, 13 notes counting the copies' grace note. The anonymous copy has even eighths for the dotted figure, and a half note in its third bar where the copies have a grace note. "
     "The opening is a stock fanfare, so it stays probable."),
    ("850022612", "Naumann", U, "secure", "new",
     "The first movement of this keyboard sonata (incipit 1.1.1) matches the sinfonia of Naumann's Elisa (RISM 1001179515, "
     "Dresden) a fourth lower for three bars, rhythm included, with three more copies agreeing: a falling broken triad in "
     "dotted figures and repeated eighths. The first violin of the aria 'Mentre fra lacci suoi' in Prague (RISM 551006355, "
     "anonymous there) has the same three bars a minor third higher; a keyboard arrangement in another record (RISM "
     "551005501) gives that aria to Süssmayr's opera Il Musulmano in Napoli (RISM's standard title Il turco in Italia). Nothing encoded here chooses between them. RISM's "
     "title says C major for this sonata."),
    ("852035218", "Koželuh", C, "secure", "new",
     "This 'Rondò. Poco adagio' for harpsichord with violin (incipit 1.1.1, the bass) matches the violone part (incipit "
     "1.1.2) of the 'Rondo. Poco Adagio' of Koželuh's E flat keyboard concerto PosK IV:11 (RISM 455020098, Munich) for "
     "four bars, 14 notes, the rests included. An anonymous Donaueschingen harpsichord part, 'Divertimento pour "
     "Clavi=cembalo. Rondo et Allegro' (RISM 450014418), has the same bass under 'Rondeaux. Poco adagio' and then, after "
     "36 bars' rest, the concerto's solo entry (incipit 1.1.3 of the Munich copy), so the bass belongs to that rondo. The "
     "tune of the Montecassino copy is not encoded."),
    ("112874", "Pleyel", C, "secure", "new",
     "The Sonatina (incipit 1.1.1) is the Rondo of Pleyel's C major quartet BenP 346, its finale: it has the tune of "
     "incipit 1.3.1 of the Lille quartet print (RISM 1001352385, 'Rondo Allegro non troppo') at the same pitch for four "
     "bars, the opening grace-note turn included, the Sonatina dotting the long notes where the quartet rests and dropping "
     "the second turn. The lead's comparator, no. 4 (incipit 1.4.1) of Bisch's 'Pieces d'Harmonie tirés des Oeuvres de "
     "M|r Pleyel' (André, RISM 551004920), has the same tune a tone apart as written; a Wrocław partita series under "
     "Pleyel (RISM 301000650) lists BenP 346/3 fourth among its pieces in the same order. RISM dates the Austin "
     "manuscript's parent 1700-1749, which its other contents make too early."),
    # unresolved
    ("451509488", "Purcell, Daniel", U, "uncertain", "new",
     "The bass of this flute sonata's Adagio (incipit 1.1.1), C-D-C-D-E-C-E-F-D-G in 3/2, is a minor third higher than "
     "the incipit of an A major sonata under 'Purcell' in London (RISM 806933995), which RISM labels vl but which lies in "
     "the bass register, so is probably the bass. The last six half notes agree exactly; the first bar differs in rhythm."),
    ("851003021", "Naumann", U, "secure", "new",
     "The organ 'Suonata allegra' (incipit 1.1.1) follows the pitches of the first violin of Naumann's autograph offertory 'Angelus Domini descendit' "
     "(RISM 1001179873) a fourth lower for 18 notes, but at another pace: the anonymous copy states the falling turn "
     "figure twice a bar, the motet once. A sequence this common needs more."),
    ("851002919", "Colla", U, "name-only", "new",
     "The 'Suonata à Concerto per org.' (incipit 1.1.1) has the same three bars of alternating C and B flat on full organ as "
     "a 'Concerto p. Organo pieno' under 'Colla' in the same Milan collection (RISM 851003192); the second encoded lines differ, F-C-F-A here and F-E-F-E there. The figure is "
     "stock, and RISM's heading 'Colla, Composer' names no identifiable person."),
    # rejected
    ("212001926", "Festa", R, "", "",
     "Nine notes agree from the start with a sacred piece in 3/4 by a composer born after this 1710-1730 copy"),
    ("400227414", "Kalliwoda", R, "", "", "The contour agrees only offset, with a D minor concerto in common time against an organ Allegro in 6/8"),
    ("450018220", "Lasso", R, "", "", "A keyboard Andante in 3/4 against a psalm motet in whole notes; only eight notes agree"),
    ("453011487", "Jomelli", R, "", "", "The contour agrees only offset, in common time against 3/4, with an aria arrangement whose Jommelli attribution is doubtful"),
    ("550402111", "Giordani", R, "", "", "The contour agrees only offset with a soprano line in an opera, in another metre"),
    ("550504046", "Cianchettini", R, "", "", "A waltz in 3/4 against an aria in 9/8; pitches agree only in a broken chord"),
    ("550504046", "Strauß", R, "", "", "A repeated-note opening against a galop under a name that identifies no one"),
    ("650008381", "Singer", R, "", "", "A keyboard bass agrees offset with a motet bass in another metre and rhythm"),
    ("850625276", "Bamberg", U, "secure", "new",
     "After the alto's repeated Gs, the alto of 'Christus kommt her aus den Vätern' under Bamberg (RISM 450109924, "
     "incipit 1.1.2) has 13 notes that this organ piece (incipit 1.1.1) has a fifth higher from its first note, mostly at "
     "twice the alto's values; the opening rhythm and the end differ. Possibly the same melody, too little to say whose."),
    ("852034178", "Pittrich", R, "", "", "Repeated eighths against a dotted mass figure; the pitches agree for twelve notes in another rhythm, then part"),
    ("851003181", "Ferrari", R, "", "",
     "A rising and falling scale with a turn agrees offset, in another metre and key: a formula"),
    ("840028510", "Kindermann", C, "work-only", "new",
     "This sonata 'à 2 violin' (incipit 1.1.1), which the record says is on the contredanse 'La moutarde', has the same "
     "four bars, rhythm included (cut time here, common time there), as the Canzon seconda 'Sopra: Aria Francesa' under Kindermann in Munich (RISM "
     "1001392496): both set the same French tune. This identifies the tune of the Munich canzona as 'La moutarde', not "
     "the composer of the Paris setting, which the encoded incipit cannot tell apart from Kindermann's canzona."),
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
