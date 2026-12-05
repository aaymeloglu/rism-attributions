"""Hand verdicts on the eighth sonatas sample's leads, 5 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
CHELLERI = "Chelleri, Fortunato (1690-1757)"
ROWS = [
    # confirmed, new
    ("1001311590", "Chelleri", C, "secure", "new",
     "This Matlock harpsichord 'Sonata | p[er] il | Cembalo.' (A major) is the 'Sonata. | I | per il Cembalo' of a "
     "Chelleri print of keyboard pieces, [1725-1750] (RISM 212001827; D-Dl Mus.2414.T.1, S-L Engelhart 28), in all three "
     "encoded movements. The opening (incipit 1.1.1) has the first 16 of the print's 17 notes, with an added grace "
     "note and the fifth note, a quarter in the print, split into two eighths (E, G sharp); the Allegro in 6/8 (1.2.1), "
     "encoded in chords, has all 10 notes of the print's Giga (1.2.1) in its upper voice; the Menuet (1.3.1) has all 13 "
     "notes of the print's Menuet (1.3.1). A Longleat copy headed 'Sonata [...] Del Sig|re. Kelleri' (RISM 806930430, GB-WMl Music "
     "Manuscript 13, G major) has the same three movements a tone lower: 17 notes of the Menuet agree. RISM already "
     "links this copy to an anonymous New York Allmand (RISM 107116) with the same opening; neither names a composer. "
     "An anonymous set of variations in Lübeck (RISM 452012760, D-LÜh Mus. N 2403) has the Menuet as its theme, "
     "17 notes with a trill added; this Matlock copy's Menuet also has variations. Vavoulis's edition of Chelleri's "
     "keyboard music (2000) prints the sonata as Sonata No. 1 in A major ([Allemanda], Giga, Menuet), with a Stockholm "
     "'Minuetto del Signor Kelleri' among its sources."),
    ("1001311590", "Keller", C, "uncertain", "new",
     "The same sonata as the Chelleri verdict: a Beuron organ book's 'Sonata. 1.' (RISM 1001323260, D-BEU Mus-Ms 150, "
     "A major) agrees with this copy in all three movements, the Menuet (incipit 1.3.1) for all 17 notes, and the Giga "
     "(1.2.1) and opening (1.1.1) with the print's readings. RISM's heading names Heinrich Michael Keller (1638-1710) as "
     "Alleged; the music is Chelleri's 'Sonata I' in the Dresden print (RISM 212001827), and the Longleat copy's "
     "'Kelleri' shows how Chelleri's name could be read as Keller: La Laurencie's inventory of the Blancheton "
     "collection (1930) gives Keller, Cheler, Kellery and Kelleri as spellings of Chelleri's name. The heading is "
     "probably wrong, and the reviewed composer is Chelleri.", CHELLERI),
    ("250003510", "Pleyel", C, "secure", "new",
     "'Sonate. 33' of a Halle keyboard book (incipit 1.1.1, Andante, B flat major) is the Andante of Pleyel's "
     "'Sonatatine. IV.' in Leipzig (RISM 201005264, D-LEm PM 8270, BenP 577, a keyboard arrangement, incipit 1.1.1): "
     "all 22 notes agree, rhythm included."),
    ("400187605", "Pleyel", C, "secure", "new",
     "This two-movement Basel 'Sonatina' is the Pleyel 'Sonata III.' of a Saarbrücken manuscript (RISM 1001124541, "
     "D-SAAsm B III-23a, BenP 331/2 and BenP 135/4), a keyboard arrangement of the Adagio of the quartet BenP 331 and "
     "the Rondo of the symphony BenP 135. The Adagio ma non troppo (incipit 1.1.1) has the 9 notes of Saarbrücken's "
     "(1.1.1) and of the quartet's first violin (RISM 1001050496, incipit 1.2.1); the Rondo Allegro (1.2.1) has the 15 "
     "notes of Saarbrücken's Rondo (1.2.1) and of an Ulm 'Sonatina' (RISM 1001006837, incipit 1.1.1), rhythm included. "
     "The same Basel book has the Saarbrücken set's 'Sonata I.' (RISM 400187603). Other copies of both movements "
     "came up as decoys in the blind round or as search hits. The Adagio is in an Oberbüren book of 'Leichte Stücke | "
     "für Anfänger' marked 'Ma: Jos: Bossart:', which RISM heads Johannes Baptista Bossart (RISM 400185542), and in a "
     "Christiansfeld hymn, 'Kommt dem Herrn Dankopfer zu bringen', headed Mankell as Conjectural (RISM 150201890): "
     "adaptations under other names, not rival claims to the quartet. The Rondo is in two Wrocław 'Sonatina V' "
     "arrangements (RISM 301000585, 301000883) and in a 'Gavotte aus dem Ballet: Die Tanzsucht, von Jadin' (RISM "
     "553004182, with Pleyel cross-referenced as Ascertained). The Saarbrücken copy names Johann André as arranger."),
    ("410006822", "Gyrowetz", C, "secure", "new",
     "The three incipits of this Fribourg '3. | Sonata.' (pp. 14-18) are movements of two of Gyrowetz's sonatas in a "
     "Prague manuscript (CZ-Pu 59 R 348). The Allegro moderato in E flat (incipit 1.1.1) is the opening of 'Sonata "
     "III.' (RISM 550401543, incipit 1.1.1), 12 notes (Prague ties the last B flat, 11); the same movement is in a "
     "Munich 'Sonata | III | pour le | Clavecin' (RISM 450056865) and a Dresden arrangement (RISM 211020216). The "
     "G major Allegro mod:to (1.2.1) is the finale of 'Sonata I.' (RISM 550401541, incipit 1.3.1, Allegro moderato), 9 "
     "notes and three grace notes, one of them C for D; the Largetto (1.3.1), which RISM says is incomplete, is that "
     "sonata's Larghetto (1.2.1), all 19 notes and the grace notes."),
    ("450032076", "Schmoll", C, "secure", "new",
     "This Rheda violin part (incipit 1.1.1, Allegro, F major; 'other parts probably missing') is the violin part of "
     "Schmoll's 'Sonata III | per il Cembalo. Violino | è | Violoncello.' in Frankfurt (RISM 455004364, D-F Mus Hs 1937, "
     "incipit 1.1.1): all 12 notes agree, rhythm included, through the bar's rest that ends the Rheda incipit."),
    ("451509360", "Schickhardt", C, "secure", "new",
     "No. 58 of a Wolfenbüttel book of flute pieces, an Allemanda (incipit 1.1.1, C major), is the Allemande. Allegro "
     "of a Schickhardt trio in Schwerin (RISM 240004041, D-SWl Mus.4878, flute 1, incipit 1.1.1): all 13 notes agree, "
     "the second C entering half a beat later (dotted quarter and eighth for two quarters)."),
    ("451509529", "Finger", C, "secure", "new",
     "No. 119 of a Wolfenbüttel book of woodwind pieces (incipit 1.1.1, G major, 3/4) is the Grave of Finger's "
     "'Troisieme Sonnate' in Rochester (RISM 130244, US-R M1490.B113, incipit 1.1.1): all 11 notes agree, rhythm "
     "included. A London violin copy marked 'Finger' (RISM 806934022, GB-Lbl Add. 31466) has the same 11 notes a minor "
     "third lower, in E major."),
    ("500000640", "Schulthesius", C, "secure", "new",
     "The second of three Omiš sonatas for harpsichord and violin (incipit 1.1.1, Andantino, A major) opens like the "
     "second of Schulthesius's 'Tre Sonate per il | Piano forte o pure il Cembalo | Con l'accompagnamento | D'un "
     "Violino obbligato ... Opera I' in Montecassino (RISM 852034706, I-MC 6-F-19/11b, incipit 1.1.1, Andante "
     "espressivo; parent RISM 852034704): 14 notes agree, rhythm included, with one grace note E for G sharp, before "
     "Omiš has E where Montecassino has D. Both copies have a Rondo second (Omiš 1.2.1); Montecassino lists its "
     "'Rondò. Allegro' without notes."),
    ("500230725", "Pleyel", C, "secure", "new",
     "'No.9: VII Sonatina' of a Zagreb collection (incipit 1.1.1, Gracioso, G major) is a Pleyel keyboard arrangement "
     "printed as 'No. 6' (RISM 1001353673, BenP 309/iiia), as 'Lesson XIV' (RISM 1001353718) and as 'Sonatina I' "
     "(RISM 1001353659): all 20 notes and the grace notes agree, rhythm included. RISM dates the Zagreb collection "
     "c. 1780 but dates its Pleyel variations (RISM 500185365) c. 1800, and already gives another of its items to "
     "Pleyel (RISM 500230741, BenP 133/2, also checked against Vanhal's catalogue, where it is not found), so the "
     "c. 1780 date is probably too early."),
    ("500230730", "Pleyel", C, "secure", "new",
     "This Allegretto in the same Zagreb collection (incipit 1.1.1, D major) is the keyboard arrangement of the "
     "Allegretto of the Pleyel quartet BenP 312, printed as 'No. 3' (RISM 1001353670, BenP 312/ii) and copied in "
     "Sandomierz (RISM 1001069902, BenP 312/2): all 11 notes and the three grace notes agree, rhythm included. An "
     "anonymous Sandomierz 'Anda[n]tino | Cum | Variazion pour le | Clavecin | M|r Pleyel' (RISM 1001065742) has the "
     "same notes; the tune opens an Eichstätt song headed 'Liebesb. 38' (RISM 450302868, 'Liebesbund'), a fourth "
     "lower, and an anonymous Brussels organ piece in F (RISM 704000909)."),
    ("500230735", "Pleyel", C, "secure", "new",
     "This Andantino in the same Zagreb collection (incipit 1.1.1, C major) is a Pleyel keyboard arrangement in a "
     "Saarbrücken manuscript (RISM 1001126779, incipit 1.1.1; RISM gives BenP 501/2 for this movement and BenP 128/3 "
     "for the manuscript's minuet), also printed as 'No. 8' "
     "(RISM 1001353649) and copied in Halle as 'Sonatino V.' (RISM 220032615): all 15 notes and the grace notes agree, "
     "rhythm included. A Gotha 'Sonata. V.' (RISM 240009457) and a suite of Pleyel pieces in Brussels (RISM 700007234, "
     "'No.8. Andantino') have it too."),
    ("551002892", "Haslinger", C, "secure", "new",
     "'Sonatina I' of a Prague keyboard book (c. 1830) is the first of Tobias Haslinger's 'sehr leichter angenehmer "
     "SONATINEN' in his *Musikalischer Jugendfreund* (RISM 1001192142, [1812-1814]) in both movements: the Allegro "
     "Mod[era]to (incipit 1.1.1) has all 16 notes of 'SONATINA N|r|o 1. Allegro moderato.' (1.1.2), and the Rondo. "
     "Allegretto (1.2.1) the 16 notes of the print's 'RONDO. Allegretto.' (1.1.3), rhythm included. Another print of "
     "the sonatina (RISM 1001297662) agrees."),
    ("700009638", "Honauer", C, "secure", "new",
     "'Sonata | V' of six keyboard sonatas in a Brussels manuscript (incipit 1.1.1, Allegro moderato, D major) is the "
     "'Sonata V.' of a Brussels Conservatoire copy headed Honauer (RISM 705000469, B-Bc 14042, incipit 1.1.1): all 14 "
     "notes agree, rhythm included. The Conservatoire copy belongs to 'Six | Sonates | pour le | Clavecin. | composées "
     "par | Mr. Leontzi Honaüer. | Livre Premier.' (RISM 705000464) and lists the Siciliana and Allegro assai "
     "(Brussels 1.2.1, 1.3.1) without notes."),
    ("800247909", "Paisiello", C, "secure", "new",
     "This one-movement sonata for violin and piano in a British Library volume (incipit 1.1.1, D minor) is "
     "Paisiello's capriccio RobP 8.14/36, in Hamburg 'Capriccio | Per Il Fortepiano | Composto | Dal Sig:r Paisiello' "
     "(RISM 450016231, incipit 1.1.1, Moderato), in Cambridge 'La partenza della gran duchessa :. per cembalo e "
     "violino' (RISM 806294034) and in Rome (RISM 853000490): all 10 notes, two rising arpeggios each held on C sharp "
     "for a bar, agree in every copy. The second keyboard incipit (1.1.2) is the right-hand entry of Paisiello copies "
     "in Kyiv and Brescia (RISM 320500117, 850010740, incipit 1.1.1): a bar's rest, then B flat, A, G after a quarter "
     "rest, twice, landing on A where they land on F. Squire's catalogue of the King's Music Library (1929) has an "
     "anonymous 'Sonata in one movement (\'Les Adieux de Madame.\'), for violin and pianoforte', which fits this "
     "copy, though the snippet does not show the shelfmark it is filed under."),
    ("850667212", "Rinck", C, "secure", "new",
     "This Naples organ sonata (incipit 1.1.1, D major) opens like Rinck's sonata 'ex D#. 5.' in Brixen (Bressanone; "
     "RISM 650009155, I-BREd DKA M 1290, incipit 1.1.1), which the copy marks 'opus 38' (RISM: the 21 Orgelstücke, "
     "Breitkopf & Härtel 1816): all 14 notes agree, rhythm included, C natural too."),
    ("850778383", "Rauzzini", C, "secure", "new",
     "The first of the 'VI | Sonate | per | Cimbalo, e | Con accompagnam.to di Violino' in Parma (incipit 1.1.1, "
     "Allegro, C major) is 'SONATA | I.' of a Rauzzini print (RISM 1001378867, [after 1771], incipit 1.1.1): all 11 notes "
     "agree, rhythm included; the print adds three grace notes. A Stams 'Sonata 1ma per il Clavi cembalo Con "
     "Violino obligato. Del Sigre Raucini.' (RISM 650006901, keyboard incipit 1.1.2) agrees too."),
    ("1001035489", "Wilms", C, "disputed", "new",
     "'Sonata I' of an anonymous print of two keyboard sonatas at Einsiedeln (incipit 1.1.1, Allegro, D major) is the "
     "'Sonate puer[!] le Piano=Forte accompagned dum[!] flute obligat composes | pan[!] Wilms.' in Mainz (RISM "
     "1001039530, D-MZmi Zugangsnummer 16 N 53, incipit 1.1.1, Wilms as Ascertained): all 10 notes and the three grace "
     "notes agree, rhythm included. The print's parent record (RISM 992004481, A/I AN 2613) gives Steibelt as "
     "Doubtful, so the print has been tied to another composer."),
    ("400061334", "Ruge", C, "disputed", "new",
     "The first flute part of this Sion sonata (incipit 1.1.1, Posato assai, C major, 3/8) is the Posato assai of "
     "Filippo Ruge's flute duet 'Sonata 5.' in Copenhagen (RISM 150206460, DK-Kk mu 6211.1240, incipit 1.1.1): all 13 "
     "notes of the Copenhagen incipit agree, rhythm included. The 'Divertimento à due Flauti Traversi | Del Sig: "
     "Filippo Ruge' in Udine (RISM 850001811) and a Karlsruhe duet (RISM 453002343) have the first 12. The Karlsruhe "
     "record says the movement is also in a flute duet attributed to 'Ferrari' (D-KA Mus. Hs. 132) and cross-references "
     "Domenico Ferrari as Conjectural; that Ferrari duet (RISM 453002094, 'Del Sige: Ferrari', second flute only) "
     "cross-references Ruge in turn. A second composer is named, so the attribution is disputed."),
    # probable
    ("250011013", "Manfredini", P, "disputed", "new",
     "The Andante (incipit 1.2.1, F major) of this Gotha harpsichord sonata has, a tone higher, the voice of an 'Aria "
     "de Passione', 'O Jesu amate', copied in Breslau in 1767 'Authore Manfredini' (RISM 300514150, PL-Wu RM 4669, "
     "incipit 1.2.1, Aria. Andantino, 2/4): all 13 notes agree, rhythm and rests included, the sonata adding two grace "
     "notes. A vocal number and one movement of three, and the rising figure is a common one, so the match is "
     "probable. The aria's copy gives only the surname ('dell Sigl W: Manfredini'), and a later pencil note on the "
     "Gotha copy reads 'von Felice', which RISM gives as a conjectural cross-reference to Alessandro Felici."),
    # unresolved
    ("1001054404", "Häußler", U, "disputed", "new",
     "The pitches of the Adagio (incipit 1.1.1, F major, 3/4), a Berlin trio arrangement that Rust thought close to "
     "Mozart, are, a tone lower, those of the opening of Ernst Häußler's song 'Ein Geist der auf zur Gottheit strebt' "
     "(RISM 455000933, autograph, Adagio espressivo, 2/4; the piano incipit, in E flat though RISM's heading says E "
     "major) for nine notes, before the turns differ; the song moves in 2/4, halving the second and third beats of "
     "each bar of the Adagio. A shared melody in other metres; RISM's "
     "parent record says the Berlin pieces were copied from the Royal Library. The anonymous record cross-references "
     "Mozart and J. S. Bach, after Rust's remarks."),
    ("119787", "Tartini", U, "secure", "new",
     "The Allegro of this Berkeley violin sonata (incipit 1.1.1, 2/4, B flat major) has, a semitone higher, 17 "
     "pitches, the first two bars and the next downbeat, of the finale of Tartini's A major concerto D. 109 in the same library (RISM 138813, "
     "US-BEm Italian MS 934, incipit 1.3.1, Allegro, common time), but where the concerto holds the fifth note for a "
     "quarter and ends each bar with two sixteenths, the sonata runs in even eighths. A pedal-note figure; the "
     "sonata's bass part is missing."),
    ("451009660", "Fränzl", U, "secure", "new",
     "'L'invito all'ottobrata' in a Roman collection of 'Suonatine più usati Del Basso Popolo di Roma' (c. 1846; "
     "incipit 1.1.1, Allegretto, 6/8, E minor) has the pitches of the theme of the Finale All[egr]o agitato of a "
     "Ferdinand Fränzl trio in Dresden (RISM 1001039760, incipit 1.3.1, 2/4), all 14 notes an octave apart, in another "
     "metre and rhythm: "
     "the trio's sixteenth-eighth pattern against the tune's even eighths. A popular Roman tune may lie behind both."),
    ("552002017", "Gasparini", U, "secure", "new",
     "The Andante of the fifth of six Prague trios, headed 'V.' (incipit 1.1.1, C major, first violin), has the pitches "
     "of the whole two-bar incipit of a Quirino Gasparini sonata in Brussels (RISM 700000997, B-Bc 6595 (1), incipit "
     "1.1.1), 11 notes with the upbeat, but in eighths where Brussels has triplets, and with an eighth's rest for a "
     "quarter's. The Brussels incipit stops there, so the match cannot be followed further. RISM heads trios I-IV of the "
     "set Quirino Gasparini as Conjectural (with Francesco Gasparini cross-referenced on no. I) and leaves V and VI "
     "anonymous."),
    ("900005077", "Vanhal", R, "", "",
     "A stock descending sequence: the Allegro (incipit 1.2.1, D major) of this New Haven sonata for four hands has, a "
     "major third higher, the 11 notes that open the finale of Vanhal's B flat symphony BryVa B|b1 (RISM 1001015461, "
     "incipit 1.5.1; also RISM 551007462), but the same 11 notes, rest first, open a verset by Knecht (RISM 454012814) "
     "and a chorale prelude by Ernst Ludwig Gerber (RISM 700001776), and the symphony moves elsewhere at the next note. "
     "The sonata's other three incipits do not match the symphony's movements."),
    # rejected
    ("212001721", "Köhler", R, "", "",
     "Twelve pitches a fifth apart in other values: the second movement's falling figure (incipit 1.2.1, 3/4, with a "
     "run of 32nds) against the quarter-note tune of a recorder trio by Siegfried Köhler (1927-1984; RISM 290001274, "
     "incipit 1.1.1, Fröhlich) after its upbeat; RISM dates the violin "
     "sonatas 1715-1725."),
    ("212001966", "Haydn", R, "", "",
     "Ten pitches a semitone apart, broken by rests: the Adagio (incipit 1.3.1, common time) against the soprano of the "
     "Benedictus of Haydn's Mass Hob. XXII:10 (RISM 1001258225, incipit 1.5.2, 2/4) from its eighth note, after twelve "
     "bars' rest; RISM dates the violin sonata 1710-1740."),
    ("240007624", "Telemann", R, "", "",
     "Twelve pitches deep in a run: the flute's quarter-note line in 3/2 (incipit 1.3.1) against the tenor of a "
     "Telemann cantata chorus in 6/8 (RISM 1001005169, incipit 1.3.1) from its fiftieth note, inside its sixteenth "
     "runs."),
    ("400213935", "Caldara", R, "", "",
     "Twelve pitches of a stepwise line in other values: the keyboard Allegro's opening (incipit 1.1.1, G A F E F G A | "
     "A G F E E, a dotted quarter then sixteenths and eighths) against the alto of a Caldara Kyrie (RISM 550267257, "
     "incipit 1.1.2), which reaches the same notes an octave lower after a rising C, E, through a tied half note and "
     "eighths in a Largo."),
    ("453003023", "Bach, Carl Philipp", R, "", "",
     "A falling and rising scale in other values: the flute Presto in alla breve (incipit 1.1.1: a half note G, then "
     "eighths) against a canon in 2/4 (RISM 652000300, incipit 1.1.1: a quarter, then sixteenths and dotted figures): "
     "12 notes in exact diminution at first, then the canon's dotted figures, and the lines part, the canon going on C, "
     "D, F sharp where the Presto has G, B, D."),
    ("455016418", "Donizetti", R, "", "",
     "No incipit agrees: neither encoded movement matched. RISM dates the book 1797-1801 from its dedicatee's "
     "marriage, when Donizetti (born 1797) was a child."),
    ("600091389", "Kzeilh", U, "secure", "new",
     "The flute's Thema con Variazioni (incipit 1.3.1, G major) has, a major third higher, the first 12 pitches of "
     "Greggiati's 1815 organ arrangement of a Kzeilh quintet (RISM 850602473, incipit 1.1.1, Allegro, E flat): D | G G "
     "A | G F sharp D | C C D | C B, in quarters, where the arrangement rests on the second beat and turns A, G and D, "
     "C into grace notes. The same tune in two rhythms, perhaps a popular theme; no other movement compared."),
    ("650012510", "Clérambault", R, "", "",
     "Fourteen pitches in other values: the violin 'Sonata' between the Gloria and the Credo (incipit 1.5.1, 4/2, eighths and quarters) "
     "against a motet in triple time (RISM 452009905, incipit 1.1.1), whose rising scale ends on a half note; RISM's "
     "Clérambault heading there is Conjectural."),
    ("650012510", "Guglielmi", R, "", "",
     "One note at an offset in each window: the Mass's sonatas and vocal openings (incipits 1.1.1, 1.3.1, 1.4.1, 1.5.1, "
     "1.6.1, 1.7.1) against numbers of Guglielmi's *Il poeta di campagna* (RISM 270001142, 858000034); one window, the "
     "violin 'Sonata' 1.7.1 against a tenor (270001142, incipit 1.40.2), has ten notes a fourth apart, on a repeated "
     "triad, in other values."),
    ("850711544", "Carulli", U, "secure", "new",
     "The guitar sonata's opening (incipit 1.1.1, A major, 3/4), falling arpeggios in dotted pairs, A A E E C sharp C "
     "sharp | F sharp F sharp D D, has all 10 notes and their rhythm, a third higher, in two copies of a Carulli minuet "
     "in C (RISM 850022302, 850604790), and a fourth higher in a Carulli guitar duet in D (RISM 850026586). The incipit stops after two bars, "
     "and the figure is a common one, so the match cannot be followed further."),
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
