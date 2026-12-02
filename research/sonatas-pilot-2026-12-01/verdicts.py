"""Hand verdicts on the sonatas sample's leads, 1 December 2026 (applied with tools/verdict.py).
The Schröter lead (850023629) already has its verdict from the concertos."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, R = "confirmed", "probable", "rejected"
ROWS = [
    ("400014453", "Edelmann", C, "secure", "new",
     "The keyboard Allegro moderato (incipit 1.1.1) matches the violin part of Edelmann's D major sonata (RISM 150204649, BenE 1.5) "
     "and three other copies over 15 pitches, ornaments and rhythm included."),
    ("500000639", "Schulthesius", C, "secure", "new",
     "The Allegro (incipit 1.1.1) matches the Allegro moderato of Schulthesius's D major sonata in Dubrovnik (RISM 500001189) and "
     "two other copies over 13 pitches, rhythm and grace note included."),
    ("806933997", "Finger", C, "secure", "new",
     "The opening (incipit 1.1.1) matches the Grave of a D minor sonata under Finger (RISM 130258, the seventeenth sonata of a "
     "Rochester collection whose table of contents names him), a minor third lower, rhythm included."),
    ("850508958", "Zipoli", C, "secure", "new",
     "The Allegro (incipit 1.1.1), headed 'Gavotta', matches a B minor piece under Zipoli in London (RISM 800226456) note for note "
     "over 24 pitches, rhythm included. The London caption calls it a Corrente, but other Zipoli copies place it as the Gavotta of "
     "the B minor suite in his Sonate d'intavolatura (1716)."),
    ("859000310", "Cimarosa", C, "secure", "new",
     "The organ Allegro maestoso (incipit 1.1.1) is the Terzetto 'Germe di illustri eroi' from Cimarosa's Gli Orazi ed i Curiazi, "
     "a vocal number: it matches "
     "the first violin of a Dresden arrangement of it (RISM 1001301320) and other copies over 13 pitches, rhythm included."),
    ("400112628", "Vschejanski", C, "uncertain", "comparator-record",
     "All three movements match Bratislava sonatinas under Vschejanski (RISM 1001360461), rhythm included, the Allegretto against "
     "its incipit 1.4.1; RISM gives that copy to him only as alleged, and its record already cites this one."),
    ("1001374305", "Favart", P, "work-only", "new",
     "The cello's Allegro commodo (incipit 1.2.1) is the air 'J'ai des droits sur sa personne' of Le coq de village (incipit 1.22.1 "
     "of RISM 1001238574, a vocal number), in halved note values; Favart wrote the play, and its airs were vaudeville tunes, so the "
     "match names the tune, not a composer. The other movements do not match."),
    ("450065091", "Vivaldi", P, "secure", "anonymous-record",
     "The Siciliana (incipit 1.3.1) is the Largo of Vivaldi's violin sonata RV 810 (RISM 212000254) over 18 pitches, rhythm "
     "included; the other movements do not match it, and the anonymous record already gives the sonata as RV 806/3."),
    ("850001597", "Cimarosa", P, "secure", "new",
     "The organ Allegro spiritoso (incipit 1.1.1) has the opening of the sinfonia of Cimarosa's Giannina e Bernardone (RISM 270001301 "
     "and five other copies), rhythm included, but only one figure, played twice."),
    ("850609966", "Corelli", P, "secure", "new",
     "The first viola's figure (incipit 1.1.1) is the violin's Allegro (incipit 1.3.1) of Corelli's sonata op. 5 no. 6 (RISM "
     "1001016226, MarC 5.6, and five other copies) a fourth higher, rhythm included: probably an arrangement, but the agreement is "
     "a broken-chord figure."),
    ("854004313", "Händel", P, "secure", "new",
     "The organ Larghetto (incipit 1.1.1) matches an organ arrangement from Handel's concerto grosso HWV 323 in the same collection "
     "(RISM 854003803), rhythm included, but over 8 pitches only."),
    ("114679", "Weiske", R, "", "", "Only a broken chord agrees, with a chorus"),
    ("137661", "Schmidt", R, "", "", "No incipit agrees beyond a fragment"),
    ("451509361", "Schuster", R, "", "", "Only a rising sequence of repeated notes agrees, in another metre and tempo"),
    ("455032331", "Schmidt, Johann", R, "", "", "Only turn figures agree, offset, with a duet in another metre"),
    ("500000639", "Sancho", R, "", "", "Only a scale figure agrees, offset, with a hornpipe"),
    ("600025809", "Leibl", R, "", "", "Only a short arpeggio agrees, with a mass"),
    ("704002074", "Galuppi", R, "", "", "Only a short line agrees, in another metre and rhythm, with an air"),
    ("850019475", "Jerusalem", R, "", "", "Only a short fragment agrees"),
]

if __name__ == "__main__":
    v = Verdicts("sonatas")
    for anon, comp, verdict, attribution, prior, note in ROWS:
        if verdict == R:
            v.reject(anon, comp, note)
        else:
            v.set(anon, comp, verdict, note, attribution=attribution, prior=prior)
    v.save()
