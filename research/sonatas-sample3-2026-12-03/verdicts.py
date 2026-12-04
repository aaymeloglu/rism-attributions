"""Hand verdicts on the third sonatas sample's leads, 3 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    ("1001084737", "Rust", C, "secure", "new",
     "The harpsichord part of this 'Sonata à Cembalo colla Viola d'Amore' is Rust's D major sonata CzaR 31 (RISM 452502891, "
     "Berlin): its first incipit (1.1.2) matches that copy's Allegro non molto (incipit 1.1.1) for all 24 notes, and the Andante "
     "pastorale (incipit 1.2.1) and the untitled 3/4 movement (incipit 1.3.1) match its incipits 1.2.1 and 1.3.1 ('Tempo di "
     "minuetto') through the end of the Berlin incipits, rhythm and grace notes included. "
     "The viola d'amore part (incipit 1.1.1) has no counterpart in the Berlin copy. The anonymous record calls the manuscript a "
     "possible autograph and cites Friedrich Schneider's own work list as 'SchneiderS 1799, deest?', so the cataloguer "
     "suspected an early work by Schneider; the music is Rust's, and the Dessau manuscript is at most a copy or arrangement "
     "of it in another hand."),
    ("1001084451", "Schiatti", R, "", "",
     "A harpsichord movement in 2/4 shares only a sequence of falling broken chords with a symphony minuet in 3/4, offset"),
    ("1001059086", "Zoppis", R, "", "",
     "Only a repeated note and a falling third, then the same a third higher, agree with a tenor aria, in half notes where the "
     "sonatina has dotted figures"),
    ("1001295732", "Bononcini", R, "", "",
     "The continuo line in whole and half notes shares nine pitches with a soprano aria in sixteenths, then parts"),
    ("1001359346", "Hauptmann", R, "", "", "Only a short figure agrees, offset, with a sacred chorus in another metre"),
    ("119780", "Schiassi", C, "disputed", "new",
     "The violin part, headed 'Sonata 10', has the opening of the solo violin concerto printed as Schiassi's op. 1 no. 6 "
     "(Amsterdam, Le Cène, about 1724; VeiI Sch6): it matches the Dresden parts (RISM 212002629) for 15 notes with the same "
     "rhythm and grace notes, and the two other Dresden copies (RISM 212002630, 212002631) agree. RISM's title says B flat "
     "major and the part has two flats, while the Dresden parts have one flat and write the E flat in; the pitches are the "
     "same. All three Dresden copies name 'Graun' (the parts on their cover labels, the score in a later hand), which RISM "
     "marks as misattributed and as alleged. Henzel lists the concerto as GraunWV Cv:XIII:158, the class for works ascribed "
     "only to 'Graun' in insufficiently authenticated sources, not among the misattributions, so the composer is disputed "
     "between Schiassi and Johann Gottlieb Graun."),
    ("450106317", "Heinichen", R, "", "",
     "Nine pitches agree from the middle of a cantata movement in another key, with a different rhythm"),
    ("452515978", "Diabelli", P, "secure", "new",
     "This lone secondo part (incipit 1.1.1) matches the secondo of Diabelli's D major sonata for piano four hands op. 33 "
     "(WAD 283; RISM 450057083, Munich, incipit 1.1.2) through the end of that incipit, rests and 32nd-note runs included. "
     "The match is accompaniment only, a unison flourish and off-beat chords; the primo, which has the tune, is missing."),
    ("456004230", "Bühler", R, "", "", "No incipit agrees beyond a repeated-note figure"),
    ("650009020", "Fischer", R, "", "",
     "Only a three-note neighbour figure in sequence agrees, offset, with a fugue subject in another metre"),
    ("700008112", "Tollett", R, "", "", "A bass line in 2/4 shares a short contour, offset, with a treble part in common time"),
    ("705000920", "Purcell, Daniel", C, "secure", "new",
     "The 'Trumpet Sonata, for Pallas' (incipit 1.1.1) is Daniel Purcell's sonata 'ffor a Trumpett or Hautboy, 2 Violins, Tenor "
     "and Basse ... Mr D Purcell' (RISM 806238739, London): its first violin enters after three bars' rest with all 23 notes "
     "of the trumpet's first two bars, rhythm included. The Adagio and the Allegro (incipits 1.2.1, 1.3.1) cannot be compared, because the "
     "London record encodes only the opening. The caption points to the trumpet sonata for Pallas in Purcell's setting "
     "of Congreve's The Judgment of Paris (1701), which the ITG Journal (1981) lists and Purcell's printed score captions "
     "'Trumpet Sonata for Pallas'; whether the London sonata is that piece is not stated in its record."),
    ("840026928", "Edelmann", C, "secure", "new",
     "The untitled keyboard piece (incipit 1.1.1) matches the opening of Edelmann's D major sonata BenE 1.5, 15 notes with the "
     "same rhythm and grace notes, in four attributed copies: Paris AC P-1050 (RISM 840024474, 'Sonata 5.a Du même'), "
     "Paris D-3832 (RISM 840024480), Copenhagen (RISM 150204649) and Lucerne (RISM 410003688). The anonymous record calls it "
     "an unidentified work in classical style."),
    ("850001637", "Nicolai", R, "", "",
     "Nine pitches agree, offset, with a violin part of a cantata, in another metre and rhythm"),
    ("850022140", "Franzaroli", P, "secure", "comparator-record",
     "The 'All'elevazione III' (incipit 1.1.1) matches the opening of Franzaroli's Elevazione in Pastorale dated 1755 "
     "(RISM 500500407, Cres) note for note, rhythm included; the Cres copy states its first bar three times, this copy twice. "
     "That is two bars of a pastoral figure, too short to confirm. The Cres record already notes an identical incipit in I-Rc "
     "2278, the manuscript this piece is in."),
    ("850604535", "Clementi", C, "secure", "new",
     "The Presto (incipit 1.1.1) is the opening of Clementi's C major sonata op. 2 no. 2 (TysC 2/2), note for note through "
     "the end of the incipit, rhythm included; it matches the Œuvres de Clementi print (RISM 1001075314) and three more "
     "copies (RISM 1001100902, 600171845, 840026629)."),
    ("850608597", "Cardon", C, "secure", "new",
     "The E flat major Allegro (incipit 1.1.1) matches the Allegro (incipit 1.3.1) of the harp sonatas op. 9 by 'M:r Cardon "
     "Fils' (RISM 124729, Louisville), the same 14 pitches, with two figures written differently: G and B flat as two "
     "eighths against a dotted eighth and a sixteenth, and a grace-note B flat against a written-out 32nd. The anonymous "
     "incipit's first bar holds three beats of 2/4, a barring slip. The Louisville record is titled B flat major, but that incipit "
     "has three flats: Parisi's catalogue describes the volume as two separate pieces, in B flat and E flat."),
    ("850637966", "Magnus", R, "", "", "Seven pitches, a held note and a repeated-note cadence, agree with a vocal aria"),
    ("850666937", "Boccherini", P, "secure", "new",
     "The one-bar incipit (1.1.1) of this 'Sonata per Pianoforte con accompagnamento di Violino' matches the opening of "
     "Boccherini's C major sonata for keyboard and violin GerB 26 (RISM 400007249, Einsiedeln, and three more copies, "
     "RISM 451021291, 452004155, 452004634) through its end, rhythm included. That bar is a rising triad and a scale in "
     "broken octaves, too common to confirm the work on its own. GerB 26 is op. 5 no. 2, in Boccherini's own catalogue; the "
     "anonymous copy's finale is headed Allegro, Gérard's Allegretto."),
    ("850777193", "Giuliani", R, "", "",
     "The shared opening is the Folia theme, which the Giuliani variations take as their subject; it identifies the tune, "
     "not a composer"),
    ("850777547", "Rauzzini", C, "secure", "new",
     "The Allegro (incipit 1.1.1) of this 'Sonata III ... per Cimbalo, e con accompagnam.to di Violino' matches the "
     "'Sonata III. per il Cembalo obligato è Violino ... dal Signor Rauzini' in Langenburg (RISM 450034610, owned in 1781) "
     "and the third sonata of his op. 1 as printed by Sieber in Paris (RISM 1001378873): all 13 notes, with the same rhythm; both attributed copies add grace notes."),
    ("851002370", "Terzi", C, "secure", "comparator-record",
     "The Allegro (incipit 1.1.1) matches the Allegro headed 'Del Sig: Antonio Terzi' in Reutte (RISM 650012578) "
     "for all 23 notes, rhythm included. The Reutte record already lists this copy as another anonymous copy."),
]

if __name__ == "__main__":
    v = Verdicts("sonatas")
    for anon, comp, verdict, attribution, prior, note in ROWS:
        if verdict == R:
            v.reject(anon, comp, note)
        else:
            v.set(anon, comp, verdict, note, attribution=attribution, prior=prior)
    v.save()
