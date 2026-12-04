"""Hand verdicts on the sixth sonatas sample's leads, 4 December 2026 (applied with tools/verdict.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from verdict import Verdicts  # noqa: E402

C, P, U, R = "confirmed", "probable", "unresolved", "rejected"
ROWS = [
    # confirmed, new
    ("230007415", "Telemann", C, "secure", "new",
     "The 'Sonatina. dolce.' in this Leipzig keyboard book (incipit 1.1.1, 3/8) is the opening Dolce of Telemann's violin "
     "sonata TWV 41:B2 (RISM 225003139, D-LEm Becker III.12.17, incipit 1.1.1): all 18 notes of the keyboard incipit "
     "agree, rhythm and the 32nd-note turn included. The blind reader also called the same an anonymous 'Dolce' in a "
     "Donaueschingen keyboard book (RISM 450031954, D-KA Don Mus.Ms. 1017|1), which has the same three bars: another "
     "anonymous copy of the movement, outside this sample."),
    ("400196013", "Pleyel", C, "secure", "new",
     "This Basel 'Sonata I' for strings, whose parts are incomplete, is the G major quartet BenP 320 in a Prague "
     "arrangement (RISM 550506662, CZ-Pu 59 R 2231): the Adagio (incipit 1.2.1) matches the Adagio cantabile (1.2.1) for "
     "all 13 notes, grace note and rests included, and the Rondo (1.3.1) the Rondo (1.3.1) for all 9 of its notes and "
     "its rests (read 'same' in a second blind round). The opening Allegro assai (1.1.1) is an accompaniment part, mostly rests, and has no counterpart."),
    ("450025162", "Nicolai", C, "secure", "new",
     "No. 1 of this Hamburg collection of keyboard pieces and songs (incipit 1.1.1, Allegro moderato) is Valentin "
     "Nicolai's B flat sonata in Cologne (RISM 450061216, D-KNh R 645, incipit 1.1.1): all 12 notes of the Hamburg incipit "
     "agree, the opening grace note and dotted rhythm included."),
    ("452517200", "Corelli", C, "secure", "new",
     "Three pieces in this Berlin keyboard book are a keyboard arrangement of Corelli's trio sonata op. 2 no. 2 (MarC "
     "2.2) in D minor: the Adagio (incipit 1.1.1) matches the Allemanda (1.1.1) of a Berlin copy (RISM 452504371, D-B "
     "Am.B 249 (14)) for all 15 notes (one dotted sixteenth and 32nd where Berlin has two sixteenths), the Corrente (1.2.1) the Corrente (1.2.1) of a Schwerin copy (RISM 240006680) for "
     "all 9, and the Gig. (1.3.1) the Giga of the printed op. 2 (RISM 1001222498, 'SONATA II') for all 14, rhythm "
     "included. The corrente's opening is also returned under other composers; the allemanda and giga are Corelli's alone."),
    ("500230869", "Grill", C, "secure", "new",
     "The first of three Osijek sonatas for violin and harpsichord (incipit 1.1.1, Allegro, 2/4) matches the Allegro of "
     "Franz Grill's C major sonata in Warsaw (RISM 300043738, PL-Wn Mus.1356, incipit 1.1.1) for all 20 notes, rhythm "
     "included."),
    ("550265356", "Bertali", C, "secure", "new",
     "The first violin of this Kroměříž 'SONATA a 13 istrom.' of about 1670, of which five parts survive (incipit "
     "1.1.1), matches the first violin of Bertali's 'SONATA. a: 13' in the same collection (RISM 550000572, CZ-KRa A "
     "558, headed 'A: Dno: Antonio Bertali: Ao 1669', incipit 1.1.1) for all 13 notes, rhythm included. Brewer (2016) "
     "lists both, A 570 as an anonymous sonata a 13 with two cornetti and A 558 as Bertali's, without linking them."),
    ("600236737", "Fiorè", C, "secure", "new",
     "The opening Grave of this Vienna sonata from the Este collection (incipit 1.1.1, 3/2) is the Largo of Andrea "
     "Stefano Fiorè's church sinfonia op. 1 no. 3 (printed Modena, 1699) in a Berlin score headed 'Sinfonia 3.' by J. F. "
     "Agricola (RISM 469360503, D-Bsa SA 3605 (3), incipit 1.1.1): the 14 notes agree, "
     "rhythm included, except that Vienna ties the A over the bar where Berlin repeats it. Two more attributed copies "
     "agree."),
    ("704002014", "Somis", C, "modern-copy", "new",
     "This single Brussels first-violin part (incipit 1.1.1, Andante) is the first violin of G. B. Somis's trio sonata "
     "op. 5 no. 1 in D, 'Sonata I.' of a Berlin score (RISM 452510160, D-B Mus.ms. 20895, incipit 1.1.1): all 25 notes "
     "agree, rhythm included. That score was set by Maxim Husche in Berlin in 1922 from the printed op. 5 (Paris, "
     "engraved by De Gland; RISM A/I S 3945), whose title names Somis, with six sonatas of op. 8; the print itself was "
     "not compared. The Allegro (1.2.1) has no counterpart in the score's incipits."),
    ("806350659", "Hummel", C, "name-only", "new",
     "This London keyboard sonata in B flat is the Hummel sonata of a Brno copy (RISM 553013346, CZ-Bu "
     "RKPMus-0736.914), headed 'Monsieur Hummel', which RISM identifies as Johann Nepomuk Hummel; the work was not found "
     "in a Hummel catalogue: the Allegro moderato (1.1.1) matches for all 9 notes, the Andante con Variazioni (1.2.1) for all "
     "7 of the Brno incipit (Brno dots the eighths), and the Rondo (1.3.1) for all 16 of the Brno incipit, rhythm "
     "included. The Allegro's opening is also returned under other composers; the Andante and Rondo are Hummel's alone."),
    ("850508957", "Zipoli", C, "secure", "new",
     "The Largo of this Rome organ sonata (incipit 1.1.1, B minor) matches the Largo of a London keyboard piece under "
     "Zipoli (RISM 800226455, GB-Lam MS 299, incipit 1.1.1) for all 15 notes of the Rome incipit, 32nd notes and dotted "
     "rhythms included, except that Rome's G in the second bar is a sixteenth where London has an eighth. Rome's source "
     "title is 'Aria', London's 'Aria Largo'."),
    ("1001164181", "Fasch", R, "", "",
     "Seven movements and none matched: the Aria Allegro (1.2.1) shares nine pitches at an offset with the violin of a "
     "Fasch cantata (RISM 1001010878), a vocal work, in other values, and the Menuet and Aria Adagio (1.5.1, 1.6.1) share "
     "a cadential turn with the Andante of Fasch's oboe sonata FaWV N:d2 (RISM 450001902). A D minor cadence formula. "
     "The Adagio (1.1.1) is another anonymous copy's (RISM 452524073, Berlin, whose copyist cites the Rostock shelfmark) "
     "for all 12 notes; the Rostock record cites Krüger (2006) for a possible J. N. Nicolai."),
    # confirmed, qualified or work-only
    ("469388807", "Pichler", C, "name-only", "comparator-record",
     "This Berlin 'Sonata 7.' (incipit 1.1.1, Allemande) matches the Allemande of a Dresden trio sonata (RISM 212002046, "
     "D-Dl Mus.2-Q-2,5, GroT 4647-A, incipit 1.1.1) for 14 of the Berlin incipit's 15 notes, rhythm included; the last "
     "note is E where Dresden has F sharp. The Dresden record already names this copy ('D-Bsa, SA 3888, als Nr.7') as "
     "another copy of the sonata. RISM's composer heading there is only 'Pichler' (the cover label, as transcribed, "
     "names no composer), and its identification with Johann Melchior Pichler is conjectural. The concordance is already in print: Ágústsson (Studi Vivaldiani 17, 2017, p. 21, "
     "note 71), whom the Berlin record cites, names this copy beside the Dresden trio and takes the composer to be J. M. "
     "Pichler; the record itself still gives Anonymus."),
    ("551002614", "Müller", U, "work-only", "new",
     "The 'Thema con Variazioni' of this Prague sonatina (incipit 1.3.1, 2/4) has, a fourth higher, all 15 pitches of the "
     "voice of Christian Gottlieb Müller's song 'Mein Thüringen' (RISM 464131307, Müller's autograph, incipit 1.1.2), and "
     "the second variation (1.5.1) keeps them; but not its rhythm: the song's quarter and half notes are eighths here, "
     "and the song rests where the theme runs on. A blind reader called both pairs different. RISM dates the Prague "
     "copy 1800-1824, and the song, op. 25 no. 4, was printed in 1861 from this autograph: if both dates hold, the "
     "tune is older than the song. A shared tune or a coincidence; relationship open."),
    # confirmed, already documented
    ("450102537", "Kalkbrenner", C, "secure", "anonymous-record",
     "The anonymous record already gives Kalkbrenner, as a doubtful attribution (Welter's catalogue, and a later pencil "
     "'Kalkbrenner?' in the source), with Rauschelbach also suggested; RISM links the name to Friedrich Kalkbrenner (born 1785), but the music "
     "identifies his father: this Lüneburg keyboard "
     "'Sonate III' is the keyboard part of Christian Kalkbrenner's op. 2 no. 3 (print, Cassel [1784], RISM 1001155065, "
     "'SONATE 3.'), all three movements: the Allegro moderato (1.1.1) for all 21 notes of the print's incipit, three "
     "grace notes included (only Lüneburg marks the D-C sharp-B group as a triplet), the Minuetto (1.2.1) for 10 of the "
     "print's 11 (Lüneburg has E where the print has D) and the Rondo (1.3.1) for all 17, rhythm included."),
    ("850809152", "Besozzi", C, "secure", "anonymous-record",
     "The anonymous record already names Alessandro Besozzi: Nikolaus Delius took this Genoa 'Sonata pastorale' to be "
     "Dothel's arrangement of two movements by Besozzi and two by Tartini. The first two agree with the Besozzi sonata at "
     "Berkeley (RISM 135789, US-BEm Italian MS 78): the Andante (1.1.1) for all 16 notes of the Genoa incipit and the "
     "Allegretto (1.2.2) with its Allegro (1.2.1) for all 15, rhythm included."),
    # probable
    ("450202320", "Pleyel", P, "secure", "new",
     "The Allegretto vivace of this Eichstätt violin duet (incipit 1.1.1, E minor, 2/4) has all 14 notes, in rhythm, of "
     "the finale of Pleyel's F minor symphony, a semitone lower: two prints of the symphony (RISM 990050379, 990050383, "
     "BenP 138, incipit 1.4.1) agree, and an arrangement is catalogued as BenP 138/iv (RISM 1001353658). The Krzeszów "
     "parts (RISM 300500082, PL-KRZ XV-22), whose finale is headed 'Larghetto a staccato', are catalogued as BenP 321. "
     "Twelve Pleyel records agree, eleven copies (RISM 116870 and 185519 describe the same Berkeley manuscript). A two-violin arrangement of a symphony movement, "
     "in the same set of forty duets as an arrangement of Pleyel's Hymne à la liberté (RISM 450202326); who arranged it "
     "is not known. RISM's title gives E major; the incipit is encoded with one sharp and is in E minor."),
    ("550264034", "Schmelzer", P, "secure", "new",
     "Only the continuo of this Kroměříž '10. Sonata' survives (incipit 1.1.1): its 10 notes match, rhythm included, the "
     "continuo of Schmelzer's 'Sonata tubicinum' in Wolfenbüttel (RISM 1001295757, incipit 1.1.2). A bass line alone, "
     "opening with a falling fifth, then by step and fourth, and the upper parts are lost."),
    ("900010104", "Adam", P, "secure", "new",
     "This Louisville cello duet, on p. 8 of its volume and copied for only 16 bars (incipit 1.1.1), has all 18 notes, in "
     "rhythm and two octaves lower, of an Allegro vivace in Louis Adam's 'Fortepianoschule' (RISM 450066316, incipit "
     "1.3.1, which opens with an extra F sharp grace note), one of the pieces that record calls Adam's own. The material is scales, in a teaching piece, and the "
     "anonymous record compares an anonymous keyboard lesson (RISM 854005854): the same music, probably, but who "
     "borrowed from whom is open."),
    # unresolved
    ("453002334", "Chelleri", U, "secure", "new",
     "Same pitches, other rhythm: this sketchy Karlsruhe flute part (incipit 1.1.1, E minor, 2/4) and the voice of an aria "
     "in Chelleri's oratorio 'Dio sul Sinai' (RISM 212006823, incipit 1.9.1, A minor) share 12 pitches a fifth apart if "
     "the flute's appoggiaturas are sounded, but the flute's dotted figures are even eighths in the aria. An aria "
     "reworked as an instrumental piece, or a shared opening; relationship open."),
    # rejected
    ("1001034781", "Martini", R, "", "",
     "Same pitches, other rhythm and date: the violin's rising thirds in dotted pairs (incipit 1.1.1) are, from the "
     "fifth note, the even sixteenths of the violin in Martini's Beatus vir (RISM 103795), a vocal work; and this Venice "
     "print is dated 1713, when Martini was seven."),
    ("1001356722", "Bergt", R, "", "",
     "The local search's lead: the Presto (incipit 1.2.1, 2/4) and a Bergt minuet (RISM 220001079, 3/4) both rise a "
     "third, fall by step to the dominant, repeat it and then repeat the whole figure, a tone apart; but the repeated "
     "notes are two to the bar against three, in other numbers and values. The same figure opens a number in Salieri's "
     "'Il talismano' (RISM 211007206, 1.11.1, 2/4), so it is a common opening rather than evidence for Bergt; the Adagio "
     "(1.1.1) has no counterpart."),
    ("190100290", "Brescianello", R, "", "",
     "A neighbour-note figure: the flutes' Allegro (incipit 1.1.1, E minor, 2/4, eighths) against a Brescianello Adagio "
     "(RISM 212001387, incipit 1.3.1, in C minor in an E flat work, sixteenths) with the same repeated turn."),
    ("230008083", "Mikuli", R, "", "",
     "Broken chords: the flute Gigue (incipit 1.3.1) against the piano arpeggios of Mikuli's Grand Duo for violin and piano op. 26 (RISM "
     "1001155555)."),
    ("250013165", "John", R, "", "",
     "One note at the start: a keyboard Andante against a vocal duet (RISM 1001353390), with the agreement only at an "
     "offset, in other values."),
    ("400213373", "Händel", R, "", "",
     "Broken chords: a keyboard Vivace's arpeggios after rests (incipit 1.1.1) against the accompaniment of a Handel "
     "anthem trio (RISM 230003522), a vocal work."),
    ("469474804", "Turrini", R, "", "",
     "One note at the start: a minuet in 3/4 against a 2/4 concerto Vivace (RISM 340000134), with the agreement only at "
     "an offset."),
    ("702000547", "Beutel von Lattenberg", R, "", "",
     "Broken chords: the violin's C major arpeggio in quarters (incipit 1.2.1) against the sixteenth-note B major "
     "arpeggio of an étude (RISM 550504177)."),
    ("702000711", "Palestrina", R, "", "",
     "One note at the start: an organ Largo against a Palestrina motet (RISM 1001197005), a vocal work, with the "
     "agreement only at an offset."),
    ("806550172", "Mancini", R, "", "",
     "One note at the start: a violin Giga against a Mancini cantata (RISM 840029861), a vocal work, with the agreement "
     "only at an offset. Separately, the sonata's opening (1.1.1, 3/4) shares its first eight notes, in rhythm and an "
     "octave apart, with the Louree of Telemann's concerto TWV 54:F 1 (RISM 210000295, 1.3.1), then diverges: a "
     "common dance tune, perhaps."),
    ("806550177", "Brixi", R, "", "",
     "Same pitches, other rhythm: a repeated four-note sixteenth figure falling to the leading note (incipit 1.2.1) "
     "against the quarter notes of a pastoral duet (RISM 551000894), a vocal work; a common lament figure."),
    ("806935413", "Niccolò Patavino", R, "", "",
     "Same pitches, other rhythm: the violin's first nine notes (incipit 1.1.1), a stepwise line with an upper "
     "neighbour, are an octave above nine pitches of a sixteenth-century frottola (RISM 993100258), a vocal work, from "
     "its second note, in other values; a seventeenth-century sonatina, and a common line."),
    ("850676007", "Mozart", R, "", "",
     "A chromatic descent: the second violin's falling semitones in quarters and eighths (incipit 1.1.1, 3/4) against the eighths of "
     "the finale of Mozart's quintet KV 593 (RISM 400090201, 6/8)."),
    ("850712404", "Davaux", R, "", "",
     "One note at the start: an Adagio against a Davaux symphonie concertante (RISM 1001349016), with the agreement only "
     "at an offset. The same Adagio opens another anonymous sonata in the same Venice collection (RISM 850715146, Busta "
     "14.14), identical for all 11 notes of this incipit."),
    ("851003047", "Sorge", R, "", "",
     "The local search's lead: organ figuration, a rising scale and turns in sixteenths (incipit 1.1.1, common time), "
     "against the same figuration in a chorale arrangement in 3/4 (RISM 1001295109) from its third note (D after two Gs); they "
     "agree for 12 notes and diverge."),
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
