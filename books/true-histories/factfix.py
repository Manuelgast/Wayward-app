"""Fact-check corrections of 10-12 (independent check against Snow 1855, the Cholera Inquiry Committee report 1855,
York's report, Whitehead 1854/1867, The Times 27-09-1854, the Board of Health committee 1855 and the Vasa Museum).
Applies exact text replacements to the source files once; every replacement must match exactly once (or already be done)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ['en_sections.py', 'en_trim.py', 'nl_sections.py', 'extras.py', 'seal09.py', 'build.py']
src = {f: open(os.path.join(HERE, f)).read() for f in FILES}

R = [
 # 1. flocculent particles: seen over the next two days, not that evening (Snow 1855)
 ("Then, looking closer, he sees it: small white specks, drifting, flocculent, like snow in a paperweight.",
  "He will come back tomorrow, and the day after, and look again, because one clean glass proves nothing."),
 ("Dan kijkt hij beter en ziet het: kleine witte vlokjes, zwevend, als sneeuw in een presse-papier.",
  "Hij komt morgen terug, en overmorgen, om opnieuw te kijken, want één schoon glas bewijst niets."),
 ("On the evening of 3 September Snow examined water from the Broad Street pump. At first he found so little impurity that he hesitated; on closer inspection he saw ‘small white, flocculent particles’.",
  "On the evening of 3 September Snow examined water from the Broad Street pump and found so little impurity that he hesitated to draw a conclusion. Over the next two days he saw it vary, with ‘small white, flocculent particles’ visible on close inspection."),
 ("Op de avond van 3 september onderzocht Snow water uit de pomp in Broad Street. Eerst vond hij zo weinig vervuiling dat hij aarzelde; bij nadere inspectie zag hij ‘kleine witte, vlokkige deeltjes’.",
  "Op de avond van 3 september onderzocht Snow water uit de pomp in Broad Street en vond zo weinig vervuiling dat hij aarzelde om een conclusie te trekken. In de twee dagen daarna zag hij het wisselen, met bij nauwkeurig kijken ‘kleine witte, vlokkige deeltjes’."),
 ("\"Small white specks, drifting.\", \"Kleine witte vlokjes, zwevend.\"", "\"Clean. Almost too clean.\", \"Schoon. Bijna te schoon.\""),
 ("At first it looked so clean that he hesitated. On closer inspection he saw ‘small white, flocculent particles’.",
  "It looked so clean that he hesitated. Over the next two days he looked again and saw it vary, with ‘small white, flocculent particles’."),
 ("Eerst zag het er zo schoon uit dat hij aarzelde. Bij nadere inspectie zag hij ‘kleine witte, vlokkige deeltjes’.",
  "Het zag er zo schoon uit dat hij aarzelde. In de twee dagen daarna keek hij opnieuw en zag hij het wisselen, met ‘kleine witte, vlokkige deeltjes’."),
 # 2. the parish's own inquiry agreed with Snow; only the Board of Health's committee kept to bad air
 ("official inquiries still blamed bad air. The handle was put back. Snow died in 1858.",
  "parish’s own inquiry agreed with Snow, but the Board of Health’s committee still blamed bad air. The handle was put back. Snow died in 1858."),
 ("De officiële onderzoeken gaven nog steeds de kwade lucht de schuld. De zwengel werd teruggezet. Snow stierf in 1858.",
  "Het eigen onderzoek van de parochie gaf Snow gelijk, maar de commissie van de Gezondheidsraad gaf nog steeds de kwade lucht de schuld. De zwengel werd teruggezet. Snow stierf in 1858."),
 # 5. York measured from the side of the house drain to the outside of the well's brickwork
 ("Mr York runs his tape from the inside of the cesspool to the inside of the well.",
  "Mr York runs his tape from the side of the house drain, beside the cesspool, to the outside of the well’s brickwork."),
 ("Meneer York trekt zijn meetlint van de binnenkant van de beerput naar de binnenkant van de put.",
  "Meneer York trekt zijn meetlint van de zijkant van de huisafvoer, naast de beerput, naar de buitenkant van het metselwerk van de put."),
 ("Two feet eight inches, cesspool to well,", "Two feet eight inches, drain to well,"),
 ("Twee voet acht duim, van beerput tot put,", "Twee voet acht duim, van afvoer tot put,"),
 # 6. Whitehead's own words (pamphlet, October 1854)
 ("Afterwards, on the church steps, he tells you what surprises him. He had always read that a great pestilence turns people wild. He has seen none of it: only people nursing their neighbours. As to the cause, he has no reason to doubt what every doctor says: something in the air of these streets.",
  "Afterwards, on the church steps, he says there has been no panic at all. The people are standing by one another, nursing their neighbours. As to the cause, he will not guess, except that something in the air this year favours a plague, and the filth and crowding of these streets do the rest."),
 ("Na afloop, op de kerktrap, vertelt hij wat hem verbaast. Hij had altijd gelezen dat een grote pestilentie mensen wild maakt. Hij heeft er niets van gezien: alleen mensen die hun buren verplegen. Over de oorzaak twijfelt hij niet aan wat elke dokter zegt: iets in de lucht van deze straten.",
  "Na afloop, op de kerktrap, zegt hij dat er helemaal geen paniek is. De mensen staan elkaar bij en verplegen hun buren. Naar de oorzaak wil hij niet raden, behalve dat er dit jaar iets in de lucht hangt dat een plaag in de hand werkt, en dat het vuil en de drukte van deze straten de rest doen."),
 ("He later wrote that he had expected panic and found none, and that he then had no reason to doubt the prevailing belief in bad air.",
  "In a pamphlet that autumn he wrote, ‘Panic there was none’, and that ‘the people stood by one another’. He blamed an atmosphere ‘favourable to the production of a most formidable plague’, made worse by filth and overcrowding."),
 ("Later schreef hij dat hij paniek had verwacht en die niet zag, en dat hij toen geen reden had om te twijfelen aan het heersende idee van kwade lucht.",
  "In een pamflet dat najaar schreef hij: ‘Paniek was er niet’, en dat ‘de mensen elkaar bijstonden’. Hij gaf de schuld aan een atmosfeer die ‘gunstig was voor het ontstaan van een zeer geduchte plaag’, verergerd door vuil en overbevolking."),
 # 7. no street meeting between Snow and Whitehead; he heard of the theory second-hand
 ("He is also honest enough to notice things that do not fit. Why so many in this house, and none in that? Why are the brewery men untouched? He turns these over at night like stones in a pocket. Then on Wednesday a quiet doctor stops him in the street and asks, very politely, about the water.",
  "You are less certain. Why so many in this house, and none in that? Why are the brewery men untouched? You turn these over at night like stones in a pocket. Then you hear that a quiet doctor has been going from door to door, asking about the water. The curate is sure a careful inquiry would prove him wrong."),
 ("Maar hij is ook eerlijk genoeg om dingen te zien die niet kloppen. Waarom zoveel in dit huis, en niemand in dat? Waarom blijven de brouwers ongedeerd? ’s Avonds draait hij die vragen om als steentjes in een zak. Dan houdt woensdag een stille dokter hem op straat staande en vraagt hem, heel beleefd, naar het water.",
  "Jij bent minder zeker. Waarom zoveel in dit huis, en niemand in dat? Waarom blijven de brouwers ongedeerd? ’s Avonds draai jij die vragen om als steentjes in een zak. Dan hoor je dat een stille dokter langs de deuren gaat en vraagt naar het water. De hulppredikant weet zeker dat een zorgvuldig onderzoek hem ongelijk zal geven."),
 # 8. the series line and the notes: the history is real, the story is not
 ("Everything in this book really happened, in the order it happened, to the people it happened to. Only you were made up.",
  "The outbreak, its places, dates and numbers, and what the real people are recorded as doing, are true. You, and everyone listed under ‘Made up’, were invented."),
 ("Alles in dit boek is echt gebeurd, in de volgorde waarin het gebeurde, met de mensen bij wie het gebeurde. Alleen jij was verzonnen.",
  "De uitbraak, de plekken, data en aantallen, en wat de echte mensen volgens de bronnen deden, zijn echt. Jij, en iedereen onder ‘Verzonnen’, is bedacht."),
 ("Everything in this book happened. Only you were made up.", "The history in this book is real. Only your story was made up."),
 ("Alles in dit boek is echt gebeurd. Alleen jij was verzonnen.", "De geschiedenis in dit boek is echt. Alleen jouw verhaal was verzonnen."),
 ("Everything in this sealed story really happened. Only you, Brita and her children were made up.",
  "The ship, the test, the sinking and the inquest are real. You, Brita and her children were made up."),
 ("Alles in dit verzegelde verhaal is echt gebeurd. Alleen jij, Brita en haar kinderen waren verzonnen.",
  "Het schip, de proef, het zinken en het onderzoek zijn echt. Jij, Brita en haar kinderen zijn verzonnen."),
 ("Everything here really happened. Only you are made up.", "The history here is real. Only your story is made up."),
 ("Alles hierin is echt gebeurd. Alleen jij bent verzonnen.", "De geschiedenis hierin is echt. Alleen jouw verhaal is verzonnen."),
 ("It all really happened. Only you are made up.", "The history is real. Only your story is made up."),
 ("Het is allemaal echt gebeurd. Alleen jij bent verzonnen.", "De geschiedenis is echt. Alleen jouw verhaal is verzonnen."),
 # 9. Snow took a little wine from about 1845
 ("after a doctor who never drank a drop of alcohol in his life.", "after a doctor who campaigned for temperance."),
 ("naar een dokter die zijn hele leven geen druppel alcohol dronk.", "naar een dokter die campagne voerde tegen drankgebruik."),
 # 10/11. Vasa: three runs (inquest record); no source for Blasieholmen
 ("Which side the runners started from, and exactly how many runs they made, are not recorded. The museum says ‘a few’.",
  "Which side the runners started from is not recorded. The inquest record says they ran three times, and she heeled one plank, then two, then three."),
 ("Sources differ on where exactly she sank (‘near Beckholmen’ or ‘off Blasieholmen’) and on the number of dead, usually given as about thirty.",
  "The exact number of dead is not known; it is usually given as about thirty."),
 # 12. the plague-field and 'filthy and undrained' words were the Commission chairman's, at its special court
 ("Newspapers first blamed the outbreak on new sewer works near an old plague burial ground. The Commission of Sewers found only three deaths inside the old field, and reported that the disease was ‘totally unconnected with the plague field’.",
  "Many people first blamed new sewer works near an old plague burial ground. Presenting its engineer’s report, the chairman of the Commission of Sewers said there had been only three deaths inside the old field, and that the disease was ‘totally unconnected with the plague field’."),
 ("Kranten gaven de uitbraak eerst de schuld aan nieuwe riolering bij een oude pestbegraafplaats. De Rioolcommissie vond maar drie doden binnen het oude veld en meldde dat de ziekte ‘totaal niets met het pestveld te maken had’.",
  "Veel mensen gaven eerst de schuld aan nieuwe riolering bij een oude pestbegraafplaats. Bij het rapport van haar ingenieur zei de voorzitter van de Rioolcommissie dat er maar drie doden binnen het oude veld waren gevallen, en dat de ziekte ‘totaal niets met het pestveld te maken had’."),
 ("and by nine a newspaper has already decided what. The Sewers office dug drains near the old Pest Field last winter, it says, and let the plague out of the ground.",
  "and by Monday half of it has decided why. The Sewers office dug drains near the old Pest Field last winter, people say, and let the plague out of the ground."),
 ("en om negen uur heeft een krant al besloten wat. Het Rioolbureau heeft afgelopen winter afvoeren gegraven bij het oude Pestveld, schrijft hij, en daarmee de pest uit de grond gelaten.",
  "en tegen maandag weet de halve stad ook al waarom. Het Rioolbureau heeft afgelopen winter afvoeren gegraven bij het oude Pestveld, zeggen ze, en daarmee de pest uit de grond gelaten."),
 ("Three weeks later the Commission of Sewers publishes its own report. The sewers are clean, it says, and the disease was",
  "Three weeks later the Commission of Sewers hears its engineer’s report. The sewers are clean, says the chairman, and the disease was"),
 ("Drie weken later publiceert de Rioolcommissie haar eigen rapport. De riolen zijn schoon, staat erin, en de ziekte had",
  "Drie weken later bespreekt de Rioolcommissie het rapport van haar ingenieur. De riolen zijn schoon, zegt de voorzitter, en de ziekte had"),
 ("The Commission likes it so much that it goes into the report. The disease, the report says, was caused by",
  "The Commission likes it so much that it hangs beside the engineer’s report. The disease, says the chairman, was caused by"),
 ("De Commissie vindt het zo mooi dat het in het rapport komt. De ziekte, staat in het rapport, kwam door",
  "De Commissie vindt het zo mooi dat hij naast het rapport van de ingenieur komt te hangen. De ziekte, zegt de voorzitter, kwam door"),
 ("Its report blamed ‘the filthy and undrained state of the houses’", "Its chairman blamed ‘the filthy and undrained state of the houses’"),
 ("Het rapport gaf de schuld aan ‘de vuile en ongedraineerde staat van de huizen’", "De voorzitter gaf de schuld aan ‘de vuile en ongedraineerde staat van de huizen’"),
 # 17. only part of Soho stands on the Pest Field
 ("Soho was built over ground where plague dead had been buried in the 1660s. When cholera struck, newspapers blamed new sewer works for disturbing the old pit. The Commission of Sewers found three deaths inside the old field and concluded the disease was",
  "Part of Soho, around Marshall Street, was built over the old Pest Field, where plague dead were buried in 1665–66. When cholera struck, many blamed new sewer works for disturbing the old pit. The chairman of the Commission of Sewers said there had been three deaths inside the old field and that the disease was"),
 ("Soho werd gebouwd op grond waar in de jaren 1660 pestdoden waren begraven. Toen de cholera toesloeg, gaven kranten de schuld aan nieuwe riolering die de oude kuil zou hebben verstoord. De Rioolcommissie vond drie doden binnen het oude veld en concludeerde dat de ziekte",
  "Een deel van Soho, rond Marshall Street, werd gebouwd op het oude Pestveld, waar in 1665–66 pestdoden werden begraven. Toen de cholera toesloeg, gaven velen de schuld aan nieuwe riolering die de oude kuil zou hebben verstoord. De voorzitter van de Rioolcommissie zei dat er drie doden binnen het oude veld waren gevallen en dat de ziekte"),
 # 13. the Board of Health's Committee for Scientific Inquiries, not its inspectors
 ("The Board of Health’s inspectors make their own inquiry, and consider the doctor’s idea about the water. ‘After careful inquiry,’ they write,",
  "A committee of the Board of Health makes its own scientific inquiry, and considers the doctor’s idea about the water. ‘After careful inquiry,’ it writes,"),
 ("De inspecteurs van de Gezondheidsraad doen hun eigen onderzoek en overwegen het idee van de dokter over het water. ‘Na zorgvuldig onderzoek,’ schrijven ze,",
  "Een commissie van de Gezondheidsraad doet een eigen wetenschappelijk onderzoek en overweegt het idee van de dokter over het water. ‘Na zorgvuldig onderzoek,’ schrijft ze,"),
 ("The Board of Health’s medical inspectors rejected Snow’s explanation:", "The Board of Health’s Committee for Scientific Inquiries rejected Snow’s explanation:"),
 ("De medische inspecteurs van de Gezondheidsraad wezen Snows verklaring af:", "De Commissie voor Wetenschappelijk Onderzoek van de Gezondheidsraad wees Snows verklaring af:"),
 ("which has inspectors for exactly this sort of thing,", "which has a committee for exactly this sort of thing,"),
 ("die voor precies dit soort dingen inspecteurs heeft,", "die voor precies dit soort dingen een commissie heeft,"),
 ("The inspectors make their own inquiry. They study the houses, the air, the drains and the doctor’s notion about the water. ‘After careful inquiry,’ they write,",
  "The committee makes its own inquiry. It studies the houses, the air, the drains and the doctor’s notion about the water. ‘After careful inquiry,’ it writes,"),
 ("De inspecteurs doen hun eigen onderzoek. Ze bestuderen de huizen, de lucht, de afvoeren en het idee van de dokter over het water. ‘Na zorgvuldig onderzoek,’ schrijven ze,",
  "De commissie doet een eigen onderzoek. Ze bestudeert de huizen, de lucht, de afvoeren en het idee van de dokter over het water. ‘Na zorgvuldig onderzoek,’ schrijft ze,"),
 ("The Board of Health’s inspectors rejected Snow’s water theory in 1855;", "The Board of Health’s Committee for Scientific Inquiries rejected Snow’s water theory in 1855;"),
 ("De inspecteurs van de Gezondheidsraad wezen Snows watertheorie in 1855 af;", "De Commissie voor Wetenschappelijk Onderzoek van de Gezondheidsraad wees Snows watertheorie in 1855 af;"),
 ("\"title\": \"The Inspectors\"", "\"title\": \"The Committee\""),
 ("\"title\": \"De inspecteurs\"", "\"title\": \"De commissie\""),
 # 14. the baby at No. 40: taken ill on 28 August, the likely source (an inference, not a record)
 ("a five-month-old girl at No. 40, the first to fall ill, who died on the second of September.",
  "a five-month-old girl at No. 40, taken ill on the twenty-eighth of August, just before the outbreak, who died on the second of September."),
 ("een meisje van vijf maanden op nummer 40, de eerste die ziek werd, gestorven op twee september.",
  "een meisje van vijf maanden op nummer 40, ziek geworden op achtentwintig augustus, vlak voor de uitbraak, gestorven op twee september."),
 ("found the first case: a five-month-old girl at 40 Broad Street, whose mother had emptied her soiled water into the cesspool at the front of the house.",
  "found a five-month-old girl at 40 Broad Street, taken ill on 28 August, just before the outbreak, whose mother had emptied her soiled water into the cesspool at the front of the house. He came to see her as its likely source."),
 ("vond het eerste geval: een meisje van vijf maanden op Broad Street nr. 40, wier moeder het vuile water in de beerput aan de voorkant van het huis gooide.",
  "vond een meisje van vijf maanden op Broad Street nr. 40, ziek geworden op 28 augustus, vlak voor de uitbraak, wier moeder het vuile water in de beerput aan de voorkant van het huis gooide. Hij ging haar zien als de waarschijnlijke bron."),
 ("found the first case: a five-month-old girl at 40 Broad Street. The cesspool in front of the house leaked into the well, less than three feet away.",
  "found a five-month-old girl at 40 Broad Street who fell ill on 28 August, just before the outbreak, and came to see her as its likely source. The surveyor found the drain and cesspool in front of the house leaking into the well, 2 feet 8 inches away."),
 # 15. what the 1855 dig found vs. Whitehead's later argument
 ("In the spring, when they open the ground at No. 40, they find out what it stopped. The young policeman’s illness, on the very day the handle came off, went into the same leaking cesspool as his daughter’s, a yard from the well.",
  "In the spring, when they open the ground at No. 40, the curate works out what it may have stopped. The young policeman fell ill on the very day the handle came off, and his illness, the curate will argue, went into the same leaking cesspool as his daughter’s, a yard from the well."),
 ("In het voorjaar, als ze de grond bij nummer 40 openmaken, ontdekken ze wat hij tegenhield. De ziekte van de jonge politieagent, op precies de dag dat de zwengel eraf ging, verdween in dezelfde lekkende beerput als die van zijn dochter, een meter van de put.",
  "In het voorjaar, als ze de grond bij nummer 40 openmaken, bedenkt de hulppredikant wat hij misschien heeft tegengehouden. De jonge politieagent werd ziek op precies de dag dat de zwengel eraf ging, en zijn ziekte, zal de hulppredikant betogen, verdween in dezelfde lekkende beerput als die van zijn dochter, een meter van de put."),
 ("But on that same day the father at No. 40 fell ill, and his illness went into the same leaking cesspool. Whitehead believed the missing handle prevented a second outbreak. (Snow, 1855; Chave, 1958.)",
  "But on that same day the father at No. 40 fell ill. Whitehead later argued that his illness went into the same leaking cesspool, and that the missing handle probably prevented a second outbreak. (Snow, 1855; Whitehead, 1867.)"),
 ("Maar diezelfde dag werd de vader op nummer 40 ziek, en zijn ziekte belandde in dezelfde lekkende beerput. Whitehead geloofde dat de verdwenen zwengel een tweede uitbraak voorkwam. (Snow, 1855; Chave, 1958.)",
  "Maar diezelfde dag werd de vader op nummer 40 ziek. Whitehead betoogde later dat zijn ziekte in dezelfde lekkende beerput belandde, en dat de verdwenen zwengel waarschijnlijk een tweede uitbraak voorkwam. (Snow, 1855; Whitehead, 1867.)"),
 # 16. 'at their own homes', not 'all over London'
 ("They died in their own homes all over London, which is why", "They died in their own homes, which is why"),
 ("Ze stierven thuis, verspreid over heel Londen, en daarom", "Ze stierven thuis, ieder in een eigen huis, en daarom"),
 ("each in their own home, scattered across London.", "each at their own home."),
 ("elk in hun eigen huis, verspreid over Londen.", "elk in hun eigen huis."),
 # 18. Snow's words to Whitehead
 ("The doctor once told the curate that neither of them might live to see his idea accepted, and that his name might be forgotten when it was. It was not.",
  "The doctor once told the curate that they might not live to see the day when great outbreaks of cholera were a thing of the past, and that his name might be forgotten when it came. It was not."),
 ("De dokter zei ooit tegen de hulppredikant dat ze allebei misschien niet zouden meemaken dat zijn idee werd aanvaard, en dat zijn naam dan misschien vergeten zou zijn. Dat was hij niet.",
  "De dokter zei ooit tegen de hulppredikant dat ze misschien niet zouden meemaken dat grote cholera-uitbraken tot het verleden behoorden, en dat zijn naam dan misschien vergeten zou zijn. Dat was hij niet."),
 # 20. minor
 ("Seventy men work here.", "More than seventy men work here."),
 ("Er werken hier zeventig man.", "Er werken hier meer dan zeventig man."),
 ("because it was colder and tasted better.", "because they preferred its water."),
 ("omdat het water kouder was en lekkerder smaakte.", "omdat ze dit water lekkerder vonden."),
 ("Snow called it one of the most conclusive cases of all.", "Snow called it perhaps the most conclusive of all."),
 ("since Friday noon.", "since Friday afternoon."),
 ("The quiet doctor comes in once, orders a glass, drinks it, and smiles at you", "The quiet doctor comes in once, reads the label for a long time, and smiles at you"),
 ("De stille dokter komt één keer binnen, bestelt een glas, drinkt het, en glimlacht naar je", "De stille dokter komt één keer binnen, leest lang het etiket, en glimlacht naar je"),
 ("Historians dispute it, so she is not in this book.", "The story rests on a single letter by Elizabeth Gaskell and is disputed, so she is not in this book."),
 ("Historici betwisten dat, dus zij staat niet in dit boek.", "Het verhaal steunt op één brief van Elizabeth Gaskell en is omstreden, dus zij staat niet in dit boek."),
 # Vasa
 ("His assistant, Hein Jacobsson, completed her", "Another Dutch shipwright, Hein Jacobsson, completed her"),
 ("Zijn assistent Hein Jacobsson bouwde haar af", "Een andere Nederlandse scheepsbouwer, Hein Jacobsson, bouwde haar af"),
 ("Runs: a few", "Runs: three"),
 ("Rondes: een paar.", "Rondes: drie."),
 ("holds up his hand. Enough.", "SEE_BELOW"),
 ("a few runs she heeled so badly that the test was stopped. The ship’s master later testified",
  "SEE_BELOW"),
 ("paar keer helde ze zo ver over dat de proef werd gestaakt. De schipper verklaarde later", "SEE_BELOW"),
 ("Vaxholm, where the soldiers will come aboard.", "Vaxholm; the soldiers will join her later, at Älvsnabben."),
 ("Vaxholm, waar de soldaten aan boord komen.", "Vaxholm; de soldaten komen later aan boord, bij Älvsnabben."),
 ("In September there is an inquest at the castle. The captain swears the crew were sober and the guns were lashed; the builder blames the dead designer; the master tells them about the thirty men running.",
  "The captain is locked up before his clothes are dry, and swears the crew were sober and the guns lashed. In September there is an inquest at the castle: the builder points to the dead designer, and the master tells them about the thirty men running."),
 ("In september is er een onderzoek op het slot. De kapitein zweert dat de bemanning nuchter was en de kanonnen vastgesjord; de bouwer geeft de dode ontwerper de schuld; de schipper vertelt over de dertig man die renden.",
  "De kapitein wordt opgesloten voordat zijn kleren droog zijn, en zweert dat de bemanning nuchter was en de kanonnen vastgesjord. In september is er een onderzoek op het slot: de bouwer wijst naar de dode ontwerper, en de schipper vertelt over de dertig man die renden."),
]
# replacements that need their surrounding text (Vasa runs, distance, inquest note)
R = [r for r in R if r[1] != 'SEE_BELOW'] + [
 ("and the captain holds up his hand. Enough.", "and someone calls a halt. Enough."),
 ("After a few runs she heeled so badly that the test was stopped. The ship’s master later testified",
  "She heeled one plank, then two, then three, and the test was stopped. The ship’s master later testified"),
 ("Na een paar keer helde ze zo ver over dat de proef werd gestaakt. De schipper verklaarde later",
  "Ze helde één plank over, toen twee, toen drie, en de proef werd gestaakt. De schipper verklaarde later"),
 ("After a few runs she heeled so badly that the test was stopped. The ship’s master heard",
  "She heeled one plank, then two, then three, and the test was stopped. The ship’s master heard"),
 ("Na een paar keer helde ze zo ver over dat de proef werd gestaakt. De schipper hoorde",
  "Ze helde één plank over, toen twee, toen drie, en de proef werd gestaakt. De schipper hoorde"),
 ("The inquest began on 5 September. The captain swore the crew was sober;",
  "The captain, questioned straight after the sinking, swore the crew had been sober. At the inquest, which began on 5 September,"),
 ("They stopped after a few runs.", "They stopped after three runs."),
 ("She sank after barely a kilometre, in full view", "She sank after about 1,300 metres, in full view"),
 ("Ze zonk na nog geen kilometer, in het volle zicht", "Ze zonk na ongeveer 1300 meter, in het volle zicht"),
 ("Vasa sank after barely a kilometre, in full view of Stockholm.", "Vasa sank after about 1,300 metres, in full view of Stockholm."),
 ("Het onderzoek begon op 5 september. De kapitein zwoer dat de bemanning nuchter was;",
  "De kapitein, direct na het zinken verhoord, zwoer dat de bemanning nuchter was geweest. Bij het onderzoek, dat op 5 september begon,"),
 ("Bronnen verschillen over waar ze precies zonk (‘bij Beckholmen’ of ‘voor Blasieholmen’) en over het aantal doden, meestal ‘ongeveer dertig’.",
  "Het precieze aantal doden is niet bekend; meestal wordt ‘ongeveer dertig’ genoemd."),
 ("\"Metropolitan Commission of Sewers, report in The Times, 27 September 1854\"))",
  "\"The Times, 27 September 1854: special court of the Metropolitan Commission of Sewers\"))"),
 ("Report to the Cholera Inquiry Committee of St James’s parish (1855); UCLA John Snow site",
  "Surveyor York’s report, in the Report of the Cholera Inquiry Committee, St James’s parish (1855)"),
 ("\"E. Chave, Medical History (1958); F. Chapelle, Wellsprings (2005)\"))",
  "\"E. Chave, Medical History (1958); N. Paneth, American Journal of Public Health (1998)\"))"),
 ("   \"The baby at No. 40 and her parents were real. We have kept to what the record says about them, and named no one who is not named in it.\",\n",
  "   \"The baby at No. 40 and her parents were real. We have kept to what the record says about them, and named no one who is not named in it.\",\n   \"The coffee-shop keeper is real but her name is not recorded. That she stopped serving the water, and everything she does here beyond telling Snow about her nine customers, is invented. So are your talks with Snow and Whitehead.\",\n"),
 ("   \"Het baby’tje op nr. 40 en haar ouders bestonden echt. We houden ons aan wat de bronnen over hen zeggen, en noemen niemand bij naam die daar niet bij naam genoemd wordt.\",\n",
  "   \"Het baby’tje op nr. 40 en haar ouders bestonden echt. We houden ons aan wat de bronnen over hen zeggen, en noemen niemand bij naam die daar niet bij naam genoemd wordt.\",\n   \"De uitbaatster van het koffiehuis bestond echt, maar haar naam is niet bewaard. Dat ze stopte met het water schenken, en alles wat ze hier doet behalve Snow vertellen over haar negen klanten, is verzonnen. Net als jouw gesprekken met Snow en Whitehead.\",\n"),
 ("   \"Metropolitan Commission of Sewers, report in The Times, 27 September 1854 (Michigan State University John Snow Archive).\",\n",
  "   \"The Times, 27 September 1854: special court of the Metropolitan Commission of Sewers (Michigan State University John Snow Archive).\",\n   \"Henry Whitehead, The Cholera in Berwick Street (1854), and his recollections of 1867.\",\n   \"Report of the Cholera Inquiry Committee, St James’s parish (1855), with surveyor York’s report on No. 40 Broad Street.\",\n   \"General Board of Health, Committee for Scientific Inquiries (1855), as quoted by N. Paneth, American Journal of Public Health (1998).\",\n"),
 ('In 1855 a surveyor opened the ground in front of 40 Broad Street and found the cesspool’s brickwork decayed, less than three feet from the pump well, with ‘constant percolation’ from one to the other. The first case of the outbreak was a five-month-old girl in that house. (Report to the Cholera Inquiry Committee, 1855.)',
  'In April 1855 a surveyor opened the ground in front of 40 Broad Street. He found the house drain and the cesspool beside it decayed, with only 2 feet 8 inches between the drain and the brickwork of the pump well, and was sure of ‘constant percolation’ into the well. A five-month-old girl in that house had fallen ill on 28 August, just before the outbreak; Whitehead came to see her as its likely source. (York’s report to the Cholera Inquiry Committee, 1855.)'),
 ('In 1855 maakte een landmeter de grond voor Broad Street nr. 40 open en vond het metselwerk van de beerput vergaan, op minder dan een meter van de pompput, met ‘voortdurende doorsijpeling’ van het een naar het ander. Het eerste geval van de uitbraak was een meisje van vijf maanden in dat huis. (Rapport aan de Onderzoekscommissie Cholera, 1855.)',
  'In april 1855 maakte een landmeter de grond voor Broad Street nr. 40 open. Hij vond de huisafvoer en de beerput ernaast vergaan, met maar 2 voet 8 duim tussen de afvoer en het metselwerk van de pompput, en was zeker van ‘voortdurende doorsijpeling’ naar de put. Een meisje van vijf maanden in dat huis was op 28 augustus ziek geworden, vlak voor de uitbraak; Whitehead ging haar zien als de waarschijnlijke bron. (Rapport van York aan de Onderzoekscommissie Cholera, 1855.)'),
 ('In 1855 vond hulppredikant Henry Whitehead, die Snow wilde weerleggen, het eerste geval: een meisje van vijf maanden op Broad Street nr. 40. De beerput voor het huis lekte in de pompput, op minder dan een meter afstand.',
  'In 1855 vond hulppredikant Henry Whitehead, die Snow wilde weerleggen, een meisje van vijf maanden op Broad Street nr. 40 dat op 28 augustus ziek werd, vlak voor de uitbraak, en ging hij haar zien als de waarschijnlijke bron. De landmeter vond de afvoer en beerput voor het huis lekkend naar de put, op 2 voet 8 duim afstand.'),
 ('De Vasa zonk na nog geen kilometer, in het volle zicht van Stockholm.', 'De Vasa zonk na ongeveer 1300 meter, in het volle zicht van Stockholm.'),
]

def apply(old, new):
    hits = [f for f in FILES if src[f].count(old)]
    done = [f for f in FILES if new in src[f]]
    if not hits:
        if done: return 'already'
        return 'MISSING'
    if sum(src[f].count(old) for f in hits) != 1: return 'AMBIGUOUS %s' % hits
    f = hits[0]; src[f] = src[f].replace(old, new); return 'ok ' + f

bad = []
for old, new in R:
    r = apply(old, new)
    if not (r.startswith('ok') or r == 'already'): bad.append((r, old[:70]))
for f in FILES: open(os.path.join(HERE, f), 'w').write(src[f])
print(len(R), 'replacements;', 'problems:' if bad else 'all applied', *bad, sep='\n')
