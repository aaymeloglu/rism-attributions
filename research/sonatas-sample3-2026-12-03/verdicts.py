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
     "minuetto') through the end of the Berlin incipits, rhythm and grace notes included. The viola d'amore part (incipit "
     "1.1.1) cannot be compared: the Berlin record encodes no second part. The Dessau collection (RISM 1001084099) was listed by "
     "Geiger (1997) as an autograph of Friedrich Schneider; RISM rejects that, since one of its sonatas is dated 2 May 1778, "
     "and calls the manuscript a possible autograph. Who wrote it, and who arranged the sonata for this scoring, is open."),
    ("1001084451", "Schiatti", R, "", "",
     "A harpsichord movement in 2/4 shares only a sequence of falling broken chords with a symphony minuet in 3/4, offset"),
    ("1001059086", "Zoppis", U, "uncertain", "new",
     "All 14 notes of the Adagio (incipit 1.2.1) follow the tenor (incipit 1.1.2) of an arrangement of the aria 'In cruce et "
     "tormentis' from Zoppis's Il sacrificio d'Abramo (RISM 551000997, Prague) a minor third higher, counting the aria's two "
     "grace notes, but with other note values and rests: a repeated note and a filled-in third, then the same a third higher, "
     "too common to decide without more. The Prague cover also names Brixi."),
    ("1001295732", "Bononcini", R, "", "",
     "The continuo line in whole and half notes shares nine pitches with a soprano aria that moves in quarters and sixteenths, then parts"),
    ("1001359346", "Hauptmann", R, "", "", "Only a short figure agrees, offset, with a sacred chorus in another metre"),
    ("119780", "Schiassi", C, "disputed", "new",
     "The violin part, headed 'Sonata 10', has the opening of the solo violin concerto printed as Schiassi's op. 1 no. 6 "
     "(Amsterdam, Le Cène, about 1724; VeiI Sch6): it matches the Dresden parts (RISM 212002629) for 15 notes with the same "
     "rhythm and grace notes, and the two other Dresden copies (RISM 212002630, 212002631) agree. RISM's title says B flat "
     "major and the part has two flats, while the Dresden parts have one flat and write the E flat in; the pitches are the "
     "same. All three Dresden copies name 'Graun' (the parts on their cover labels, the score in a later hand) without saying "
     "which brother; RISM links Johann Gottlieb Graun, as misattributed or alleged. Henzel lists the concerto as GraunWV "
     "Cv:XIII:158, the class for works ascribed only to 'Graun' in insufficiently authenticated sources, not among the "
     "misattributions, so the composer is disputed between Schiassi and Graun."),
    ("450106317", "Heinichen", U, "secure", "new",
     "The whole nine-note Air incipit (1.2.1) occurs inside the movement 'Amoros e sostenuto' (incipit 1.5.1) of Heinichen's "
     "autograph Cantata al Sepolcro di nostro Signore (RISM 212006455, Dresden) in another key, the first six notes as quarters "
     "in both and the closing dotted figure at twice the written values. It is a short cadential phrase from the middle of "
     "that movement, so it needs more."),
    ("452515978", "Diabelli", P, "secure", "new",
     "This lone secondo part (incipit 1.1.1) matches the secondo of Diabelli's D major sonata for piano four hands op. 33 "
     "(WAD 283; RISM 450057083, Munich, incipit 1.1.2) through the end of that incipit, 13 notes with the rests and 32nd-note "
     "runs. The match is accompaniment only, a flourish and repeated quarter notes on the second and third beats; the primo, "
     "which has the tune, is missing."),
    ("456004230", "Bühler", R, "", "", "No incipit agrees beyond a repeated-note figure"),
    ("650009020", "Fischer", R, "", "",
     "Only a three-note neighbour figure in sequence agrees, offset, with a fugue subject in another metre"),
    ("700008112", "Tollett", R, "", "",
     "A bass line in 2/4 shares 12 of 14 notes, offset and with other note values, with a treble part in cut time, then parts"),
    ("705000920", "Purcell, Daniel", C, "secure", "new",
     "The 'Trumpet Sonata, for Pallas' (incipit 1.1.1) is Daniel Purcell's sonata 'ffor a Trumpett or Hautboy, 2 Violins, Tenor "
     "and Basse ... Mr D Purcell' (RISM 806238739, London): its first violin enters after three bars' rest with all 23 notes "
     "of the trumpet's first two bars, rhythm included. The Adagio and the Allegro (incipits 1.2.1, 1.3.1) cannot be compared, "
     "because the London record encodes only the opening. The caption points to the trumpet sonata for Pallas in Purcell's "
     "setting of Congreve's The Judgment of Paris, which the ITG Journal (1981) lists and a scan of Purcell's printed score "
     "captions 'Trumpet Sonata for Pallas'; the London record does not say whether its sonata is that piece."),
    ("840026928", "Edelmann", C, "secure", "new",
     "The untitled keyboard piece (incipit 1.1.1) matches the opening of Edelmann's D major sonata BenE 1.5 in two Paris "
     "copies (RISM 840024474, 'Sonata 5.a Du même', and 840024480), 15 notes with the same rhythm and grace notes, the last "
     "grace note D sharp there and D here. A Copenhagen copy (RISM 150204649, BenE 1.5) and an arranged excerpt in Lucerne "
     "(RISM 410003688) agree with a G natural in the descent. The anonymous record calls it an unidentified work in "
     "classical style."),
    ("850001637", "Nicolai", R, "", "",
     "Ten notes agree, offset, with a violin part of a cantata, with other note values"),
    ("850022140", "Franzaroli", C, "secure", "comparator-record",
     "The 'All'elevazione III' (incipit 1.1.1) is the opening of Franzaroli's Elevazione in Pastorale dated 1755 (RISM 500500407, "
     "Cres): the Cres copy states its first bar three times, this copy twice, and both continue F sharp, D, E, D, C sharp, all "
     "11 notes here agreeing in rhythm except a dotted E-D figure where Cres has even eighths. The Cres record already notes "
     "an identical incipit in I-Rc 2278, the manuscript this piece is in."),
    ("850604535", "Clementi", P, "secure", "new",
     "The Presto (incipit 1.1.1) is the opening of Clementi's C major sonata op. 2 no. 2 (TysC 2/2), all 12 notes with the "
     "same rhythm, as in the Œuvres de Clementi print (RISM 1001075314) and three more copies (RISM 1001100902, 600171845, "
     "840026629). The record lists four more movements, not encoded: Marcia, Polonese, 'Rondo?. Moderato' and an untitled "
     "one in common time, while op. 2 no. 2 has only a Rondo spiritoso after the Presto, and the Paris copy (RISM 840026629) "
     "joins this Presto to another sonata's finale. So the Presto is Clementi's; the sonata as a whole is probably a "
     "compilation around it."),
    ("850608597", "Cardon", C, "secure", "new",
     "The E flat major piece (incipit 1.1.1) matches the Allegro (incipit 1.3.1) of the harp sonatas op. 9 by 'M:r Cardon Fils' "
     "(RISM 124729, Louisville): the same pitches through the drop of two octaves, the rising run, the turn and the repeated "
     "ending, 15 notes counting a grace-note B flat that Louisville writes out as a 32nd. Some note values and a rest differ, "
     "and the anonymous incipit's first bar holds four beats of 2/4, a barring slip. The Louisville record is titled B flat "
     "major, but that incipit has three flats: Parisi's catalogue describes the volume as two separate pieces, in B flat and "
     "E flat."),
    ("850637966", "Magnus", R, "", "",
     "Eleven notes of a held-note and repeated-note opening agree with a vocal aria after its pickup, in other note values; an "
     "anonymous march (RISM 552001982) has the same pitches in a closer rhythm, so the figure is common"),
    ("850666937", "Boccherini", P, "secure", "new",
     "The one-bar incipit (1.1.1) of this 'Sonata per Pianoforte con accompagnamento di Violino' matches the opening of "
     "Boccherini's C major sonata for keyboard and violin GerB 26 through its end, rhythm included, in seven attributed "
     "copies, among them Einsiedeln (RISM 400007249) and Berlin (RISM 452004155). That bar is a rising triad and a scale in "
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
