"""Hand verdicts on the 67 local-search leads, 1 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U = "confirmed", "probable", "unresolved"
V = {
    "symphonies": [
        ("1001035005", "Vallotti", U, "secure", "new",
         "The Symphonia (incipit 1.1.1) has, a tone lower, the pitches and rhythm of the instrumental opening (incipit 1.1.1) of "
         "Vallotti's responsory Si quaeris miracula (RISM 850017816): repeated quavers, then a falling semiquaver scale, rising a step "
         "each bar. It is a common sequence, and the Adagio (incipit 1.2.1) does not match; relationship open."),
        ("180000002", "Schulz", C, "name-only", "comparator-record",
         "The Allegro (incipit 1.1.1) matches the Allegro of RISM 190007052 (S-HÄ) over its two encoded bars, rhythm included, in "
         "common time against alla breve. RISM gives both attributed copies to 'Schulz' only conjecturally, a bare surname read from "
         "'Schiultz [?]', and the record of RISM 240007348 already notes this Hague copy."),
        ("190001898", "Brioschi", C, "secure", "new",
         "The Allegro (incipit 1.1.1) matches the Allegro of Brioschi's E-flat symphony in Darmstadt (RISM 450001788) and Venice "
         "(RISM 850011973) for two bars, rhythm included; in the third bar the anonymous copy has D-C where they repeat E-C. RISM files "
         "the anonymous copy under Quartets, but its title reads 'Sinfonia a deux violons, viola et basso', like the Darmstadt copy."),
        ("212002057", "Schmid", "rejected", "", "",
         "Only a rising scale to repeated top notes agrees, with an aria (incipit 1.5.1 of RISM 550268407)"),
        ("300257520", "Haydn, Michael", C, "secure", "new",
         "The Grave (incipit 1.1.1) matches the Grave of the Sondershausen symphony (RISM 280002398) over 20 pitches, rhythm "
         "included: Michael Haydn's Symphony no. 27 in B-flat (MH 358, Perger 18, Salzburg 1784), whose first movement opens with "
         "a Grave. Hoboken listed it as I:B-flat1 among symphonies attributed to Joseph Haydn."),
                ("302002418", "Pleyel", C, "secure", "new",
         "The second-violin incipits of three movements agree with Pleyel's D major symphony, rhythm included: the Andantino grazioso "
         "(incipit 1.2.1) and the Rondo (incipit 1.4.1) with RISM 1001234538 (PL-Osem), and the tremolo opening of the Allegro molto "
         "(incipit 1.1.1) with incipit 1.1.2 of RISM 454501386 (BenP 133). The Rondo's fourth bar ends E-F where the Osieczna copy has E-G."),
        ("400014399", "Rosetti", "rejected", "", "",
         "Only a broken-chord figure agrees, in another metre, with a finale (incipit 1.3.1 of RISM 650002265)"),
        ("600094112", "Benedetti", "rejected", "", "",
         "Only a falling scale with a turn agrees, in another metre and rhythm, with a vocal piece"),
        ("800261848", "Cambini", P, "secure", "new",
         "The principal violin's Allegro (incipit 1.1.1) matches the first violin of Cambini's E major symphonie concertante (RISM "
         "250000116, D-WRl) for four bars, rhythm included, but those bars are two held notes, one arpeggiated bar and its repeat, and "
         "the anonymous encoding stops before the comparator goes further."),
        ("850007656", "Cotti", C, "secure", "new",
         "The Allegro con brio (incipit 1.1.1) matches the Sinfonia (incipit 1.1.1) of Cotti's untitled opera score in the same library "
         "(RISM 850007033, I-Tf 3 I 2-8) over four bars, rhythm included; the symphony is probably that opera's sinfonia."),
        ("850779373", "Boieldieu", C, "secure", "new",
         "The Andante (incipit 1.1.1) is the slow opening of the overture to Boieldieu's Le Calife de Bagdad, matching piano "
         "arrangements (RISM 1001039528 and others) over 13 pitches, rhythm included."),
        ("850779443", "Boieldieu", C, "secure", "new",
         "The Andantino (incipit 1.1.1) is the slow opening of the overture to Boieldieu's Le Calife de Bagdad, matching piano "
         "arrangements (RISM 1001039528 and others) over 13 pitches, rhythm included."),
    ],
    "concertos": [
        ("190001687", "Habermann", P, "name-only", "new",
         "The oboe's opening (incipit 1.1.1) matches the Fresco (incipit 1.1.2) of the Easter aria Victoriam cantate under 'Habermann' "
         "(RISM 300512488) over two bars, rhythm included, and the bass soloist sings the same opening an octave lower at his entry "
         "(incipit 1.1.1, after 24 bars' rest): a contrafactum or a borrowing either way. 'Habermann' is a bare surname in RISM."),
        ("190001694", "Hertel", "rejected", "", "",
         "Only one bar of a decorated F major chord, repeated, agrees, and the comparator is a Grave"),
        ("190001705", "Stölzel", C, "name-only", "new",
         "The Allegro (incipit 1.1.1) matches the Gdańsk B minor concerto under 'Stölzel' (RISM 302002414) over 23 pitches, rhythm "
         "included. The anonymous copy is a concerto for two flutes listed in Gronefeld's flute-concerto catalogue (GroF 1558); "
         "'Stölzel' is a bare surname in RISM."),
        ("190001712", "Kunzen", U, "secure", "new",
         "The first violin's broken-chord motif and its repetition (incipit 1.1.1) agree, displaced by half a bar, with the opening of "
         "Kunzen's D major symphony in Schwerin (RISM 240002949); that encoding stops before the anonymous copy's continuation, so the "
         "relationship is open."),
        ("212003239", "Pisendel", C, "uncertain", "anonymous-record",
         "The Adagio and the Allegro (incipits 1.1.1 and 1.2.1) match the Dresden concerto PW Anh. 4:e1 (RISM 212003237) for two bars "
         "each, rhythm included. The anonymous record already carries that catalogue number and cross-references Pisendel as alleged; "
         "RISM gives the attributed copy to him only conjecturally."),
        ("212003556", "Suhl", C, "disputed", "anonymous-record",
         "All three movements (incipits 1.1.1, 1.2.1 and 1.3.1) match the Schwerin concerto under Suhl (RISM 240004855), rhythm "
         "included. The anonymous copy's key signature has two flats for its E-flat major title, an older notation. Its record already "
         "cross-references Suhl and Exaudet as alleged composers, and the Schwerin copy cross-references Exaudet."),
        ("212003560", "Daffner", "rejected", "", "",
         "Only stock figures agree: scale runs, and a broken-triad sequence with an organ cadence"),
        ("212003561", "Ariosti", "rejected", "", "", "Only an octave-leap figure in an aria's continuo agrees"),
                ("450029536", "Graupner", "rejected", "", "", "Only a broken C major chord agrees, in another metre, with a cantata"),
        ("455026472", "Cramer", C, "secure", "new",
         "The clarinet's entry in the Allegro brillante (incipit 1.1.1) matches Cramer's Concertino for clarinet (Breitkopf & Härtel, "
         "RISM 1001322986) over five bars, rhythm included: the chromatic rise from E-flat and the dotted arpeggio. The title "
         "'Concertino pour le Clarinette' names only the genre, not Cramer's setting."),
                ("212003416", "Graupner", "rejected", "", "", "Only a rising broken chord agrees, in another metre, with a cantata"),
        ("212003585", "Graupner", "rejected", "", "", "Only a rising broken chord agrees, in another metre, with a cantata"),
        ("212003586", "Graupner", "rejected", "", "", "Only a rising broken chord agrees, in another metre, with a cantata"),
        ("453002969", "Jommelli", P, "secure", "new",
         "The first violin of the Largo (incipit 1.1.1) is, rhythm and rests included, that of the Larghetto in Karlsruhe excerpts "
         "from Jommelli's Sofonisba in the same library (RISM 453002190) over four bars; the flutes are encoded in different parts, so "
         "they are not compared. Whether the concerto arranges the opera or the reverse is open."),
        ("453011454", "Telemann", "rejected", "", "",
         "Only a one-bar minor-key motif and its repeat agree, with a cantata movement in another tempo, and the lines then diverge"),
        ("806549976", "Faitelli", "rejected", "", "", "Only a repeated neighbour-and-octave figure agrees, with a motet"),
        ("806549979", "Valentine", C, "secure", "new",
         "The Adagio of 'Concerto V' (incipit 1.1.1) matches the Adagio of Valentine's concerto grosso in G, no. 5 of a set in "
         "Uppsala (RISM 190025921), over two bars and 21 pitches, rhythm included."),
    ],
    "operas": [
        ("1001051209", "Crisanti", C, "work-only", "new",
         "The song's tune (incipit 1.1.1) is the theme, barred in 3/8 rather than 2/4, of Crisanti's ten variations 'sul tema de "
         "Carciofolari' (incipit 1.1.1 of RISM 850010163). Crisanti wrote the variations, not the tune, so the match names the tune, "
         "not its composer."),
        ("1001055468", "Auletta", C, "secure", "new",
         "The violin opening (incipit 1.1.1) matches Air no. 3 (incipit 1.3.1) of the Dresden score of Le Maître de musique (RISM "
         "270002421), a tone lower there, rhythm included; the voice (incipit 1.1.2) enters differently. 'Ha un gusto da stordire' is "
         "Lauretta's aria in Act I, scene 1 of Auletta's Orazio, which the Paris Il maestro di musica (1752) took over; older catalogues "
         "give it to Pergolesi with that pasticcio, but Walker (1952) assigns it to Auletta, followed by Zedler and others (2023)."),
        ("1001238494", "Martini", C, "uncertain", "title-names-work",
         "The air (incipit 1.1.1) is the Rondo no. 3 'Singt und tanzt in bunten Reihen' in the Dresden score of the German version of "
         "Le droit du seigneur (incipit 1.4.2 of RISM 270003084), transposed, rhythm included; the title already names the opera. The "
         "anonymous record says the melody is not in the score of Martini's opera, so the German version may have taken it from "
         "elsewhere, and whose tune it is stays open."),
        ("106434", "Abos", C, "secure", "new",
         "'Vedrai con tuo periglio' (incipits 1.1.1 and 1.1.2) matches the aria in Dresden excerpts from Abos's Alessandro nell'Indie "
         "(RISM 212008310) in the violin and the voice, rhythm included; a Hamburg copy (RISM 451513308) dates it 1750, for Caffarelli. "
         "A contrafactum under Manna's name (RISM 300000819) has the same music; RISM marks that attribution as misattributed. "
         "Metastasio's libretto was set by many composers; this is Abos's setting."),
        ("125945", "Duni", C, "work-only", "new",
         "This 'Air of a French Opera' for harpsichord, 'Fillettes folettes' (incipit 1.1.1), is ariette no. 2 of Favart's Ninette à "
         "la cour (1755), matching a hurdy-gurdy arrangement from it (RISM 119622) a fourth lower, rhythm included; the words differ "
         "only as variants ('Fillettes jeunettes' there, 'Fillettes folettes' as in the 1755 Ariettes print). Ninette à la cour was a "
         "pasticcio of Italian ariettes, which Duni at most arranged (Sonneck 1921), so the match names the number, not its composer."),
        ("142251", "Bertoni", C, "secure", "new",
         "The aria 'Per quel paterno amplesso' (incipit 1.2.1) matches the aria in excerpts from Bertoni's Artaserse (incipit 1.2.1 of "
         "RISM 1001010189, HolB 11/8) over 20 pitches, rhythm included; another copy (RISM 850003121) dates it spring 1776, for "
         "Pacchierotti. Metastasio's Artaserse was set by many composers; this is Bertoni's setting."),
        ("122421", "Mondonville", C, "secure", "new",
         "The air 'De tous les coeurs' (incipit 1.1.1) from Le Trompeur trompé has, under different words, the music of the ariette "
         "'Du dieu des coeurs on adore' from Mondonville's Titon et l'Aurore (RISM 120162 and other copies), in 2/4 against 2/2, rhythm "
         "included: a parody of Mondonville's ariette. Le Trompeur trompé is Vadé's opéra comique (Foire Saint-Germain, 1754), "
         "whose printed libretto appears to name 'Du Dieu des coeurs' as the air's tune."),
        ("150203660", "Grétry", C, "secure", "title-names-work",
         "This 'Entree til Zemire og Azor' (incipit 1.1.1) is the minuet Air des génies from Grétry's Zémire et Azor: it matches the "
         "flute's Menuetto (incipit 1.3.1 of RISM 551006877) and other arrangements, a third higher and in 3/8 against 3/4, rhythm "
         "otherwise included. The title already names the opera."),
        ("225003985", "Terradellas", C, "uncertain", "comparator-record",
         "The aria 'Per pietà bell'idol mio' (incipits 1.1.1 and 1.1.2) matches the first violin (incipit 1.1.1) of Dresden excerpts "
         "under Terradellas (RISM 1001249998) and of RISM 212008604, rhythm included, a semitone higher. RISM gives 212008604 to "
         "Terradellas only conjecturally; its record says the aria is not in the libretto of his 1744 Artaserse and its opera is not "
         "identified, and it already cites this Leipzig copy, which is captioned only 'Aria' (Ezio is RISM's catalogue title)."),
        ("301004761", "Wolf", C, "secure", "title-names-work",
         "Both incipits (1.1.1, and 1.1.2, 'Du kleines Haus wo stille Freude') match the aria in other arrangements from Wolf's Die "
         "treuen Köhler (RISM 301005983, 455036983 and others), rhythm included; the title already names the opera."),
        ("450028817", "Rossini", C, "secure", "new",
         "The piano piece (incipit 1.1.1) matches a Terzetto (incipit 1.9.1 of RISM 650009607) and other piano arrangements from "
         "Rossini's Il barbiere di Siviglia (RISM 408001471), a fifth higher and in 2/4 against common time, rhythm included. The title "
         "names the opera, which Paisiello also set; this is Rossini's setting."),
        ("402002076", "Monsigny", C, "secure", "title-names-work",
         "The air (incipit 1.1.1) matches an arrangement from Monsigny's Le roi et le fermier (RISM 1001236392) and the entr'acte of "
         "Act 2 in scores (RISM 270002588, 840002266) over 14 pitches, rhythm included: a fourth above the arrangement and a tone below "
         "the scores. The title already names the opera."),
        ("452505019", "Winter", C, "secure", "new",
         "The aria (incipits 1.1.1 and 1.1.2) matches an aria in Winter's scores of Das unterbrochene Opferfest in Dresden (incipit "
         "1.11.1 of RISM 270001398) and Leipzig (incipit 1.12.1 of RISM 201004817), rhythm included, and a Salve regina contrafactum "
         "under different words (RISM 1001166428). The Hamburg copy was an insert in the parts of Tuček's Rübezahl (1804)."),
        ("452516171", "Kreutzer", C, "secure", "anonymous-record",
         "The potpourri's Allegro (incipit 1.1.1) is the Quintet no. 5 'Halt, Verwegner' from Kreutzer's Das Nachtlager in Granada "
         "(incipit 1.6.1 of RISM 550280345, a piano arrangement) over 22 pitches, rhythm included; the anonymous record already "
         "carries the catalogue number KWV 1130."),
        ("452600128", "Grétry", P, "secure", "new",
         "Only the number headed 'L'opéra comique. Marche' (incipit 1.8.1) matches: it is the march from Grétry's Le Huron (incipit "
         "1.1.1 of RISM 806930468, a harp arrangement), a semitone lower, rhythm included. Les Étrennes has numbers headed La Tragédie, "
         "La Comédie, L'opéra comique, Le Drame and Le Vaudeville; this one quotes Grétry, and the rest is not identified."),
        ("454600234", "Fischer", C, "disputed", "new",
         "The aria 'Ecco ritorna la primavera' (incipits 1.1.1 and 1.1.2) has the tune of Fischer's minuet: it matches 'Fisher's "
         "minuet' (incipit 1.1.1 of RISM 900005251) and the Rondeau of a Fischer concerto (RISM 400196147) over 17 pitches, rhythm "
         "included. The anonymous copy is captioned as an aria from Semiramis by 'Venturino', and RISM cross-references Venturo "
         "Rocchetti conjecturally; which way the borrowing went is open. The tune was widely used: the blind re-read also found it in "
         "quartets under Davaux (RISM 550266415, 553014778), a keyboard piece under Holzmann (RISM 651003032) and a trio naming Fischer "
         "(RISM 400196010)."),
        ("550282794", "Hasse", C, "secure", "new",
         "This contrafactum 'Exsultet dies clara' (incipits 1.1.1 and 1.1.2) is the aria 'Tempeste il mar minaccia' from Hasse's Il "
         "trionfo di Clelia, under different words: it matches the partial autograph in Dresden (incipits 1.15.1 and 1.15.2 of RISM "
         "270000773) over 28 pitches, rhythm included. Metastasio's libretto was set by several composers; this is Hasse's setting."),
        ("550403008", "Galuppi", C, "disputed", "anonymous-record",
         "This contrafactum 'O stellae bellae' (incipits 1.1.1 and 1.1.2) is, under different words, the aria 'Se belle tanto siete' "
         "from Sirbace in a Paris copy under Galuppi (incipit 1.1.1 of RISM 840016260), rhythm included. Another contrafactum (RISM "
         "551000779) is under Galuppi with a cross-reference to Hasse, and the anonymous record already cross-references both."),
        ("551001145", "Vinci", P, "secure", "anonymous-record",
         "The motet's Symphonia (incipit 1.1.1) is the Introduzione of Vinci's Alessandro nell'Indie (Rome 1729; RISM 850009216) over "
         "19 pitches, rhythm included; the aria (incipit 1.3.1) does not match. The anonymous record already cross-references Vinci."),
        ("600258873", "Chapelle", C, "secure", "new",
         "This instrumental arrangement (incipit 1.1.1) is the romance 'Toujours de tes rigueurs' from Chapelle's L'heureux dépit "
         "(incipit 1.1.1 of RISM 400066343), a tone higher, rhythm included."),
        ("703003367", "Varischino", C, "secure", "title-names-work",
         "The aria 'Bella se ben tu cerchi' (incipit 1.1.1) matches the aria in the Venice excerpts from Varischino's L'Odoacre (RISM "
         "850025593) over 13 pitches, rhythm included; the title already names the opera."),
        ("703003427", "Freschi", C, "secure", "new",
         "The aria 'Fuggir voglio il dio d'amor' (incipit 1.1.1) matches the aria in the Modena excerpts from Freschi's Olimpia "
         "vendicata (RISM 850013797, ZanF 9/9), a fifth higher, rhythm included. Olimpia vendicata was set by Freschi (Venice, 1681 or 1682) and "
         "by Alessandro Scarlatti (Naples 1685); the aria's text is in both librettos, and the music matches Freschi's setting."),
        ("703004386", "Auletta", C, "shared", "title-names-work",
         "The opening Allegro and an aria (incipits 1.1.1 and 1.1.2) match Il maestro di musica in Munich (incipits 1.1.1 and 1.1.3 of "
         "RISM 1001382064, PayP 148), rhythm included, the aria under different words (French 'Ah quel martire' against Italian 'Oh che "
         "sproposito'). The title already names the work, the French version of the pasticcio Il maestro di musica, built on Auletta's "
         "Orazio and long given to Pergolesi, as the Munich title page does."),
        ("800070158", "Arne", C, "secure", "title-names-work",
         "'Let not rage thy bosom firing' (incipit 1.1.1) is the air from Arne's Artaxerxes (incipit 1.28.1 of RISM 990001624, an "
         "arrangement in print), rhythm included; the title already names the opera."),
        ("806930495", "Audinot", C, "shared", "title-names-work",
         "The duet 'Tu vois ton serin dans sa cage' (incipit 1.1.1) matches the duet in Brussels excerpts from Le Tonnelier under "
         "Audinot (incipit 1.1.2 of RISM 700010052), in D major against E major, rhythm included; the title already names the opera. "
         "Le Tonnelier drew on several hands (another of its airs here is under Leone), so this duet's own composer is not settled."),
        ("850007974", "Piccinni", C, "secure", "new",
         "The duet 'Pare appunto un amorino' (incipit 1.1.1) is the duet from Piccinni's Le contadine bizzarre: it matches the bassoon "
         "part, which carries a voice line (incipit 1.1.2 of RISM 1001264536), in a Dresden wind arrangement of it, rhythm included."),
        ("850739282", "Pollarolo", C, "secure", "new",
         "The tenor aria 'Stelle rigide' (incipit 1.1.2) matches the aria (incipit 1.1.1) in Naples excerpts from Pollarolo's Il "
         "Roderico (RISM 850746701) over 13 pitches, rhythm included, the words differing only in spelling; the title names the opera, "
         "and this is Pollarolo's setting."),
        ("850817530", "Giordani", C, "uncertain", "anonymous-record",
         "The aria 'D'un cor che teme vicino danno' (incipit 1.1.1) matches the copy of it in the same library under Giuseppe "
         "Giordani (incipit 1.1.2 of RISM 850814061), rhythm included. Both records are tentative: that copy is itself untitled and "
         "its record calls the attribution to Giordani's Nicomede uncertain, and the anonymous record, identified from the libretto, "
         "cross-references Giordani conjecturally."),
        ("850013811", "Sartorio", C, "secure", "title-names-work",
         "The aria 'Se d'altri voi sarete' (incipit 1.1.1) matches the aria in the Venice excerpts from Sartorio's I duo tiranni al "
         "soglio (RISM 850025318) over 15 pitches, rhythm included; the title already names the opera."),
        ("850013823", "Varischino", C, "secure", "title-names-work",
         "The aria 'Bella se ben tu cerchi' (incipit 1.1.1) matches the aria in the Venice excerpts from Varischino's L'Odoacre (RISM "
         "850025593) over 13 pitches, rhythm included; the title already names the opera."),
        ("850013831", "Agostini", C, "uncertain", "title-names-work",
         "The aria 'Ho nel sen la gelosia' (incipit 1.1.1) matches the aria in the Modena excerpts from Il ratto delle Sabine (RISM "
         "850013682) over 16 pitches, rhythm included, barred in 6/4 against 3/4; RISM gives that copy to Agostini only conjecturally, "
         "and the title already names the opera."),
        ("850814842", "Borghi", C, "disputed", "new",
         "The aria 'Deh quel pianto a me celate' (incipit 1.2.2) matches the aria 'Deh qual pianto a me celate' in Milan, 'cantata dal "
         "Sig.r Rubinelli, del Sig.r Giovanni Battista Borghi' (incipit 1.2.1 of RISM 851000310), over 12 pitches, rhythm included, the "
         "words differing in one letter. The anonymous copy is catalogued as excerpts from Giuseppe Giordani's Nicomede (Genoa 1790, "
         "with Rubinelli), and its record cross-references Giordani conjecturally; the aria may have travelled with the singer, so "
         "whose it is stays open. Its first incipit is encoded without a key signature, hence the mismatch with RISM's title key of F major."),
        ("850815864", "Andreozzi", U, "secure", "new",
         "'Del mio sen la pena amara' (incipit 1.1.1) has, under different words, the dotted declamation and rising line of the aria "
         "'Se pietà l'affanno mio' in a print from Andreozzi's Sofronia ed Olindo (incipit 1.2.1 of RISM 991012767) over 13 pitches; "
         "the anonymous copy is a number from an opera Giulio Sabino, so the relationship is open."),
        ("850816623", "Tarchi", C, "secure", "new",
         "'Se il ciel l'abbandona' (incipit 1.1.1), Voadice's aria from an Act 2 that RISM places, probably, in an opera Giulio Sabino, "
         "matches the aria 'Se il ciel m'abbandona' headed 'Del Sig. Tarchi' (RISM 110355), a semitone higher, rhythm included. Giulio "
         "Sabino was set by Sarti (Venice 1781), Cherubini (London 1786) and Tarchi (Turin 1790)."),
    ],
    "overtures": [
        ("1001042466", "Krommer", "rejected", "", "", "Only a repeated octave figure agrees, in another metre, with a minuet"),
                ("400007374", "Herbain", "rejected", "", "", "Only a falling scale agrees, with a song"),
        ("451026203", "Lortzing", P, "secure", "new",
         "The Allegro furioso (incipit 1.1.1) matches Lortzing's autograph 'Entre-Act Schlacht Ouvertüre' for Graf Benjowski in the "
         "same library (incipit 1.1.1 of RISM 451502186, LoWV deest), triplets included, but that encoding is one bar and half its "
         "repetition; the shared title, tempo and Detmold provenance support it. 'Schlacht-Ouverture' is a generic title, a battle "
         "overture, not one particular setting, so the find is new."),
        ("850012899", "Jommelli", C, "secure", "new",
         "The Allegro spiritoso (incipit 1.1.1) matches the overture of Jommelli's Caio Mario (RISM 451014611, HelN 149) and other "
         "copies over 14 pitches, rhythm included; the Münster copy begins with a grace note."),
    ],
}

if __name__ == "__main__":
    for genre, rows in V.items():
        v = Verdicts(genre)
        for anon, comp, verdict, attribution, prior, note in rows:
            if verdict == "rejected":
                v.reject(anon, comp, note)
            else:
                v.set(anon, comp, verdict, note, attribution=attribution, prior=prior)
        v.save()
        print(genre, len(rows))
