# Book IX extras: scenes, interludes, relic cards, puzzle, the history note, and the sealed story's scenes.
# x/y positions are % of the 9:16 picture; they are placed on the finished paintings (art QC), see positions.json.

SCENES = {  # id: (EN title, NL title)
    "pump": ("The Broad Street pump on a hot evening", "De pomp in Broad Street op een warme avond"),
    "attic": ("The draughtsman’s attic in Cambridge Street", "De zolder van de tekenaar in Cambridge Street"),
    "brewery": ("The gateway of the Lion Brewery", "De poort van de Leeuwenbrouwerij"),
    "nightcry": ("Broad Street at two in the morning", "Broad Street om twee uur ’s nachts"),
    "sewersoffice": ("The Sewers office drawing room, Greek Street", "Het tekenkantoor van het Rioolbureau, Greek Street"),
    "pestfield": ("The old Pest Field, Marshall Street", "Het oude Pestveld, Marshall Street"),
    "emptystreet": ("Broad Street, deserted", "Broad Street, verlaten"),
    "stlukes": ("The steps of St Luke’s, Berwick Street", "De trap van St Luke’s, Berwick Street"),
    "registry": ("The General Register Office, Somerset House", "Het Bureau van de Burgerlijke Stand, Somerset House"),
    "workhouse": ("The workhouse yard, Poland Street", "Het binnenplein van het werkhuis, Poland Street"),
    "capfactory": ("The percussion-cap works at No. 37", "De slaghoedjesfabriek op nr. 37"),
    "coffeeshop": ("The coffee shop by the pump", "Het koffiehuis bij de pomp"),
    "hampstead": ("West End, Hampstead", "West End, Hampstead"),
    "hospital": ("A cholera ward at the Middlesex Hospital", "Een choleraafdeling in het Middlesex Hospital"),
    "vestry": ("The Guardians’ meeting, evening", "De vergadering van het Armbestuur, ’s avonds"),
    "nohandle": ("The pump without its handle, first light", "De pomp zonder zwengel, eerste licht"),
    "excavation": ("The trench at No. 40, spring 1855", "De sleuf bij nr. 40, voorjaar 1855"),
}
SEAL_SCENES = {
    "s09cover": ("Vasa at the quay below the palace, 1628", "De Vasa aan de kade onder het paleis, 1628"),
    "s09deck": ("Thirty men running across the upper deck", "Dertig man rennen over het bovendek"),
    "s09harbour": ("Stockholm harbour at Tegelviken, the second gust", "De haven van Stockholm bij Tegelviken, de tweede windvlaag"),
}

def L(en, nl): return {"en": en, "nl": nl}

INTERLUDES = {
 "1": {"type": "rope", "lines": L(["The queue moves one jug at a time.", "Kit lets you have a go at the handle."], ["De rij schuift kan voor kan op.", "Kit laat jou even pompen."]),
       "prompt": L("Work the handle", "Pomp met de zwengel"), "done": L("Cold, sweet, and endless.", "Koud, zoet, en eindeloos.")},
 "3": {"type": "tap", "lines": L(["Dan swears the porter is good for you.", "He raps the cask to prove it is full."], ["Dan zweert dat porter goed voor je is.", "Hij klopt op het vat om te laten horen dat het vol is."]),
       "prompt": L("Knock on the cask", "Klop op het vat"), "done": L("Porter, and not a drop of water.", "Porter, en geen druppel water.")},
 "4": {"type": "lantern", "lines": L(["The old plan is brown as toast.", "One word is written larger than the rest."], ["De oude kaart is bruin als toast.", "Eén woord staat groter dan de rest."]),
       "prompt": L("Raise your lamp", "Hef je lamp"), "done": L("PEST FIELD.", "PESTVELD.")},
 "5": {"type": "knock", "lines": L(["Mr Orme’s door is shut.", "Behind it, someone is asking for water."], ["De deur van meneer Orme is dicht.", "Erachter vraagt iemand om water."]),
       "prompt": L("Knock three times", "Klop drie keer"), "done": L("“Come in. Oh, come in.”", "‘Kom binnen. O, kom binnen.’"), "knocks": 3},
 "7": {"type": "letter", "lines": L(["Mr Tench puts the order on your board.", "The ink is barely dry."], ["Meneer Tench legt de opdracht op je tafel.", "De inkt is nauwelijks droog."]),
       "prompt": L("Unfold the order", "Vouw de opdracht open"), "done": L("Every death. By Wednesday.", "Elke dode. Uiterlijk woensdag."),
       "text": L(["Plot every death in the district,", "and every grating, drain and privy."], ["Teken elke dode in de wijk in,", "en elk rooster, elke afvoer en elk privaat."]),
       "sign": "B. Tench", "addr": L("To the junior draughtsman. By Wednesday.", "Aan de jongste tekenaar. Uiterlijk woensdag."),
       "addrNamed": L("To {n}, junior draughtsman. By Wednesday.", "Aan {n}, jongste tekenaar. Uiterlijk woensdag."), "seal": {"color": "black", "mark": "S"}},
 "10": {"type": "trace", "lines": L(["The old field’s edge runs under the houses now.", "You walk it with your chain."], ["De rand van het oude veld loopt nu onder de huizen door.", "Je loopt hem af met je ketting."]),
        "prompt": L("Trace the old field", "Volg het oude veld"), "done": L("Three deaths inside. Hundreds outside.", "Drie doden erbinnen. Honderden erbuiten.")},
 "12": {"type": "hold", "lines": L(["The stair is pitch dark.", "The curate needs both hands."], ["De trap is pikdonker.", "De hulppredikant heeft beide handen nodig."]),
        "prompt": L("Hold the lamp steady", "Houd de lamp stil"), "done": L("He sits down beside them as if he had all night.", "Hij gaat bij ze zitten alsof hij de hele nacht heeft.")},
 "15": {"type": "trace", "lines": L(["Door after door down Broad Street.", "A small black mark for every one."], ["Deur na deur, Broad Street af.", "Een klein zwart streepje voor elke dode."]),
        "prompt": L("Walk the street door to door", "Loop de straat af, deur voor deur"), "done": L("Thickest at the pump.", "Het dichtst bij de pomp.")},
 "22": {"type": "turn", "lines": L(["The workhouse register is as thick as a Bible.", "The master licks his thumb."], ["Het register van het werkhuis is zo dik als een bijbel.", "De directeur likt aan zijn duim."]),
        "prompt": L("Turn the register’s pages", "Sla het register om"), "done": L("535 names. Five crosses.", "535 namen. Vijf kruisjes.")},
 "24": {"type": "tap", "lines": L(["Two tubs by the door, for anyone thirsty.", "In this heat, that was everyone."], ["Twee tonnen bij de deur, voor wie dorst heeft.", "In deze hitte was dat iedereen."]),
        "prompt": L("Lift the lid of the tub", "Til het deksel van de ton"), "done": L("Still full. Nobody drinks.", "Nog vol. Niemand drinkt.")},
 "25": {"type": "follow", "lines": L(["The cart climbs out of the smoke.", "Its lantern swings toward a white house."], ["De kar klimt de rook uit.", "Zijn lantaarn zwaait naar een wit huis."]),
        "prompt": L("Follow the cart", "Volg de kar"), "done": L("He stops, out of habit, and does not get down.", "Hij stopt uit gewoonte, en stapt niet af."),
        "seconds": 6, "keep": L("Keep your finger on the cart’s lantern", "Houd je vinger op de lantaarn van de kar")},
 "34": {"type": "hold", "lines": L(["The parish man hands you the handle.", "His mate lines up the hammer on the pin."], ["De man van de parochie geeft jou de zwengel.", "Zijn maat zet de hamer op de pen."]),
        "prompt": L("Hold the handle", "Houd de zwengel vast"), "done": L("The pin comes out. The pump is quiet.", "De pen is eruit. De pomp zwijgt.")},
 "37": {"type": "turn", "lines": L(["He holds the bottle up to the last of the light.", "The water looks perfectly clean."], ["Hij houdt de fles omhoog in het laatste licht.", "Het water ziet er volkomen schoon uit."]),
        "prompt": L("Turn the bottle to the light", "Draai de fles in het licht"), "done": L("Clean. Almost too clean.", "Schoon. Bijna te schoon.")},
 "38": {"type": "wipe", "lines": L(["Mud and old mortar between the two pits.", "Mr York wants to see the brick."], ["Modder en oude specie tussen de twee putten.", "Meneer York wil de steen zien."]),
        "prompt": L("Scrape the brickwork clean", "Krab het metselwerk schoon"), "done": L("Soft as cake. Behind it, the dark of the well.", "Zacht als cake. Daarachter het donker van de put.")},
}

SEAL_INTERLUDES = {
 "2": {"type": "hold", "lines": L(["The deck tilts like a table someone leans on.", "Thirty men grab for the rail."], ["Het dek kantelt als een tafel waar iemand op leunt.", "Dertig man grijpen naar de reling."]),
       "prompt": L("Hold on to the rail", "Houd je vast aan de reling"), "done": L("She comes back up. Slowly.", "Ze komt weer overeind. Langzaam.")},
 "6": {"type": "rope", "lines": L(["She is warped along the waterfront on ropes.", "Everybody on the quay takes a turn."], ["Ze wordt aan touwen langs de kade gewarpt.", "Iedereen op de kade trekt een stukje mee."]),
       "prompt": L("Haul on the warp", "Trek aan de tros"), "done": L("Free. The salute thunders.", "Los. Het saluut dondert.")},
 "8": {"type": "turn", "lines": L(["Your lid, hooked up against the hull.", "Your hands know how it swings."], ["Jouw luik, opgehaakt tegen de romp.", "Je handen weten hoe het draait."]),
       "prompt": L("Swing the lid shut", "Zwaai het luik dicht"), "done": L("Shut. One.", "Dicht. Eén.")},
}

def R(id, page, icon, rarity, name, riddle, lore):
    return {"id": id, "page": page, "where": "text", "icon": icon, "name": L(*name), "riddle": L(*riddle), "lore": L(*lore), "rarity": rarity}

RELICS = [
 R("sherbet", 1, "star", "common", ("Broad Street Sherbet", "Sherbet uit Broad Street"),
   ("The best water in the parish, sold by the glass with a spoon of fizz.", "Het beste water van de parochie, per glas verkocht met een lepeltje bruis."),
   ("Soho’s shops sold water from the Broad Street pump as ‘sherbet’, stirred with a little effervescing powder. People walked past nearer pumps to fetch from this one, because they preferred its water. In September 1854 that was exactly the problem. (Documented by John Snow, 1855.)",
    "De winkels in Soho verkochten water uit de pomp in Broad Street als ‘sherbet’, met een beetje bruispoeder erdoor. Mensen liepen langs dichterbij gelegen pompen om juist hier te halen, omdat ze dit water lekkerder vonden. In september 1854 was dat precies het probleem. (Vastgelegd door John Snow, 1855.)")),
 R("porter", 3, "moon", "common", ("A Pint of Porter", "Een pint porter"),
   ("Seventy men who never touched the water, and lived to brag about it.", "Zeventig man die het water nooit aanraakten, en het konden navertellen."),
   ("The Lion Brewery in Broad Street employed more than seventy men. They had a daily allowance of malt liquor and their own deep well, and the proprietor, Mr Huggins, believed they never drank from the pump. Not one of them had a severe attack. (Snow, 1855.) Dan Mulvey is invented; the beer is not.",
    "De Leeuwenbrouwerij in Broad Street had meer dan zeventig man in dienst. Ze kregen elke dag moutbier en hadden een eigen diepe put, en de eigenaar, meneer Huggins, dacht dat ze nooit van de pomp dronken. Niet één van hen werd ernstig ziek. (Snow, 1855.) Dan Mulvey is verzonnen; het bier niet.")),
 R("pestfield", 4, "map", "common", ("The Pest Field", "Het Pestveld"),
   ("Everybody’s favourite ghost, buried for two hundred years.", "Ieders favoriete spook, al tweehonderd jaar begraven."),
   ("Part of Soho, around Marshall Street, was built over the old Pest Field, where plague dead were buried in 1665–66. When cholera struck, many blamed new sewer works for disturbing the old pit. The chairman of the Commission of Sewers said there had been three deaths inside the old field and that the disease was ‘totally unconnected with the plague field’. (The Times, 27 September 1854.)",
    "Een deel van Soho, rond Marshall Street, werd gebouwd op het oude Pestveld, waar in 1665–66 pestdoden werden begraven. Toen de cholera toesloeg, gaven velen de schuld aan nieuwe riolering die de oude kuil zou hebben verstoord. De voorzitter van de Rioolcommissie zei dat er drie doden binnen het oude veld waren gevallen en dat de ziekte ‘totaal niets met het pestveld te maken had’. (The Times, 27 september 1854.)")),
 R("order", 7, "quill", "common", ("The Commission’s Order", "De opdracht van de Commissie"),
   ("Every death, every grating, by Wednesday. Facts are our friends.", "Elke dode, elk rooster, uiterlijk woensdag. Feiten zijn onze vrienden."),
   ("The Metropolitan Commission of Sewers did investigate the outbreak, and its engineer reported the sewers clean. Its chairman blamed ‘the filthy and undrained state of the houses’: bad air, rising from poverty. Mr Tench and his order are invented. The conclusion is real, and so is how wrong it was.",
    "De Rioolcommissie van Londen deed echt onderzoek naar de uitbraak, en haar ingenieur meldde dat de riolen schoon waren. De voorzitter gaf de schuld aan ‘de vuile en ongedraineerde staat van de huizen’: kwade lucht die uit armoede opsteeg. Meneer Tench en zijn opdracht zijn verzonnen. De conclusie is echt, en hoe fout die was ook.")),
 R("register", 22, "window", "rare", ("The Workhouse Register", "Het register van het werkhuis"),
   ("Five hundred and thirty-five of the poorest people in London, and five crosses.", "Vijfhonderdvijfendertig van de armste mensen van Londen, en vijf kruisjes."),
   ("The St James’s workhouse in Poland Street stood in the middle of the outbreak. Of its 535 inmates, five died of cholera. If it had suffered like the streets around it, Snow reckoned, more than a hundred would have died. The workhouse had its own pump-well and never sent to Broad Street. (Snow, 1855.)",
    "Het werkhuis van St James in Poland Street stond midden in de uitbraak. Van de 535 bewoners stierven er vijf aan cholera. Was het net zo getroffen als de straten eromheen, rekende Snow uit, dan waren er meer dan honderd gestorven. Het werkhuis had een eigen pompput en haalde nooit water uit Broad Street. (Snow, 1855.)")),
 R("tub", 24, "chisel", "rare", ("The Water Tub", "De waterton"),
   ("Two tubs by the door, kept full for anyone thirsty.", "Twee tonnen bij de deur, altijd vol voor wie dorst had."),
   ("At the percussion-cap works at No. 37 Broad Street, about two hundred people worked, and two tubs of pump water stood ready for them to drink. Eighteen of the workpeople died of cholera, sixteen men and two women, each at their own home. (Snow, 1855.)",
    "In de slaghoedjesfabriek op Broad Street nr. 37 werkten zo’n tweehonderd mensen, en voor hen stonden twee tonnen pompwater klaar. Achttien van hen stierven aan cholera, zestien mannen en twee vrouwen, elk in hun eigen huis. (Snow, 1855.)")),
 R("bottle", 25, "lantern", "rare", ("The Stone Bottle", "De stenen kruik"),
   ("Sent up the hill every day, because she liked the taste.", "Elke dag de heuvel op gebracht, omdat ze de smaak lekker vond."),
   ("A widow in West End, Hampstead, had not set foot in Broad Street for months. She simply preferred its water, and a cart brought her a large bottle of it every day. She drank it on 31 August and 1 September and died on 2 September; a niece who visited and drank it died at home in Islington. Snow called it perhaps the most conclusive of all. (Snow, 1855.)",
    "Een weduwe in West End, Hampstead, was al maanden niet in Broad Street geweest. Ze vond het water gewoon lekkerder, en een kar bracht haar er elke dag een grote kruik van. Ze dronk het op 31 augustus en 1 september en stierf op 2 september; een nicht die op bezoek kwam en ervan dronk, stierf thuis in Islington. (Snow, 1855.)")),
 R("lamp", 12, "lantern", "common", ("The Curate’s Lamp", "De lamp van de hulppredikant"),
   ("It went up every dark stair in the parish, four times a day.", "Hij ging elke donkere trap van de parochie op, vier keer per dag."),
   ("Henry Whitehead, curate of St Luke’s, Berwick Street, was not yet thirty in 1854 and spent the outbreak nursing and comforting the sick. He believed in bad air. When he later set out to disprove Snow, he did it so thoroughly that he proved him right instead. (E. Chave, Medical History, 1958.)",
    "Henry Whitehead, hulppredikant van St Luke’s in Berwick Street, was in 1854 nog geen dertig en bracht de uitbraak door met het verplegen en troosten van zieken. Hij geloofde in kwade lucht. Toen hij later Snow wilde weerleggen, deed hij dat zo grondig dat hij hem juist gelijk gaf. (E. Chave, Medical History, 1958.)")),
 R("flocculent", 37, "eye", "common", ("Flocculent", "Vlokkig"),
   ("Clean to the eye, until you looked closer.", "Schoon voor het oog, tot je beter keek."),
   ("On the evening of 3 September Snow examined water from the Broad Street pump. It looked so clean that he hesitated. Over the next two days he looked again and saw it vary, with ‘small white, flocculent particles’. He could not see what caused cholera; nobody in London could yet. He followed the people instead. (Snow, 1855.)",
    "Op de avond van 3 september onderzocht Snow water uit de pomp in Broad Street. Het zag er zo schoon uit dat hij aarzelde. In de twee dagen daarna keek hij opnieuw en zag hij het wisselen, met ‘kleine witte, vlokkige deeltjes’. Wat cholera veroorzaakte kon hij niet zien; niemand in Londen kon dat nog. Dus volgde hij de mensen. (Snow, 1855.)")),
 R("weeklyreturn", 13, "quill", "silver", ("The Weekly Return", "De weeklijst"),
   ("Name, age, address, cause, in a clerk’s best copperplate.", "Naam, leeftijd, adres, oorzaak, in het mooiste klerkenschrift."),
   ("Snow asked the General Register Office for the list of cholera deaths in the week ending 2 September, and went through the 83 deaths registered in the last three days of that week, house by house, asking where each family got its water. That you walked to Somerset House with him is invented.",
    "Snow vroeg het Bureau van de Burgerlijke Stand om de lijst van choleradoden in de week tot en met 2 september, en ging de 83 sterfgevallen uit de laatste drie dagen van die week langs, huis voor huis, met de vraag waar elk gezin zijn water haalde. Dat jij met hem naar Somerset House liep, is verzonnen.")),
 R("ninecustomers", 23, "bell", "rare", ("Nine Customers", "Negen klanten"),
   ("She counted them on her fingers, and had to start again.", "Ze telde ze op haar vingers, en moest opnieuw beginnen."),
   ("On 6 September the keeper of a coffee shop near the pump, which served pump water with dinners, told Snow she already knew of nine of her customers who had died. (Snow, 1855.) Her name is not recorded, and her later sherbet business is entirely invented.",
    "Op 6 september vertelde de uitbaatster van een koffiehuis bij de pomp, waar bij het middageten pompwater werd geschonken, aan Snow dat ze al van negen klanten wist die waren gestorven. (Snow, 1855.) Haar naam is niet bewaard gebleven, en haar latere sherbethandel is helemaal verzonnen.")),
 R("dotmap", 15, "map", "common", ("The Map of Black Bars", "De kaart met zwarte streepjes"),
   ("No theory, no air, no opinions. Only where people died.", "Geen theorie, geen lucht, geen meningen. Alleen waar mensen stierven."),
   ("Snow’s map, printed in 1855, marks each death with a small black bar at its house, and every pump in the district. The bars pile up around Broad Street. It is now one of the most famous maps in the history of science. Your map in this book is invented; his is real, and you can look it up.",
    "Snows kaart, gedrukt in 1855, geeft elke dode aan met een klein zwart streepje bij het huis, en elke pomp in de wijk. De streepjes stapelen zich op rond Broad Street. Het is nu een van de beroemdste kaarten uit de geschiedenis van de wetenschap. Jouw kaart in dit boek is verzonnen; de zijne is echt, en je kunt hem opzoeken.")),
 R("twofeet", 38, "compass", "silver", ("Two Feet Eight Inches", "Twee voet acht duim"),
   ("The distance between a baby’s illness and the best water in the parish.", "De afstand tussen een ziek baby’tje en het beste water van de parochie."),
   ("In April 1855 a surveyor opened the ground in front of 40 Broad Street. He found the house drain and the cesspool beside it decayed, with only 2 feet 8 inches between the drain and the brickwork of the pump well, and was sure of ‘constant percolation’ into the well. A five-month-old girl in that house had fallen ill on 28 August, just before the outbreak; Whitehead came to see her as its likely source. (York’s report to the Cholera Inquiry Committee, 1855.)",
    "In april 1855 maakte een landmeter de grond voor Broad Street nr. 40 open. Hij vond de huisafvoer en de beerput ernaast vergaan, met maar 2 voet 8 duim tussen de afvoer en het metselwerk van de pompput, en was zeker van ‘voortdurende doorsijpeling’ naar de put. Een meisje van vijf maanden in dat huis was op 28 augustus ziek geworden, vlak voor de uitbraak; Whitehead ging haar zien als de waarschijnlijke bron. (Rapport van York aan de Onderzoekscommissie Cholera, 1855.)")),
 R("handle", 34, "chisel", "gold", ("The Handle", "De zwengel"),
   ("The most famous piece of ironmongery in London, locked in a chest.", "Het beroemdste stuk ijzerwaren van Londen, opgesloten in een kist."),
   ("On Thursday 7 September 1854 Snow put his evidence to the Guardians of St James’s parish, and the next day the pump handle was removed. The outbreak was already falling. But on that same day the father at No. 40 fell ill. Whitehead later argued that his illness went into the same leaking cesspool, and that the missing handle probably prevented a second outbreak. (Snow, 1855; Whitehead, 1867.) The three brass wheels are invented.",
    "Op donderdag 7 september 1854 legde Snow zijn bewijs voor aan het Armbestuur van St James, en de volgende dag werd de zwengel verwijderd. De uitbraak nam al af. Maar diezelfde dag werd de vader op nummer 40 ziek. Whitehead betoogde later dat zijn ziekte in dezelfde lekkende beerput belandde, en dat de verdwenen zwengel waarschijnlijk een tweede uitbraak voorkwam. (Snow, 1855; Whitehead, 1867.) De drie koperen wieltjes zijn verzonnen.")),
]

TIERS = [
 {"count": 4, "id": "soot", "name": L("Soot and Water", "Roet en water"), "desc": L("The page edges go sooty, with one thin blue line of water running through them.", "De randen van de bladzijden worden roetzwart, met één dunne blauwe lijn water erdoorheen.")},
 {"count": 8, "id": "barmap", "name": L("The Map of Black Bars", "De kaart met zwarte streepjes"), "desc": L("Your path map marks the pages you have not found yet with small black bars.", "Je padenkaart geeft de bladzijden die je nog niet vond aan met kleine zwarte streepjes.")},
 {"count": 12, "id": "page0", "name": L("Page 0 · The Corner Today", "Bladzijde 0 · De hoek vandaag"), "desc": L("A page from long after the book ends opens at last.", "Eindelijk gaat een bladzijde open van lang na het eind van het boek.")},
]
SECRET = {
 "title": L("Page 0 · The Corner Today", "Bladzijde 0 · De hoek vandaag"),
 "label": L("A page from much later", "Een bladzijde van veel later"),
 "text": L("Broad Street is called Broadwick Street now. The pump is gone; a pink granite kerbstone marks the place where it stood, and a replica, with no handle, stands nearby. On the corner is a pub. In 1954, a hundred years after the handle came off, it was renamed the John Snow, after a doctor who campaigned for temperance. The history in this book is real. Only your story was made up. Go and stand there, if you like. The water is safe now.",
           "Broad Street heet nu Broadwick Street. De pomp is weg; een roze granieten stoeprand markeert de plek waar hij stond, en vlakbij staat een replica, zonder zwengel. Op de hoek zit een kroeg. In 1954, honderd jaar nadat de zwengel eraf ging, werd hij omgedoopt tot de John Snow, naar een dokter die campagne voerde tegen drankgebruik. De geschiedenis in dit boek is echt. Alleen jouw verhaal was verzonnen. Ga er gerust eens staan. Het water is nu veilig."),
}

PUZZLE = {
 "relic": "handle", "type": "dial", "page": 34, "scene": "nohandle", "x": None, "y": None,
 "object": L("the vestry chest with three brass wheels", "de kist in het parochiehuis met drie koperen wieltjes"),
 "title": L("The Vestry Chest", "De kist van het parochiehuis"),
 "prompt": L("Set the wheels to the number of souls in the Poland Street workhouse.", "Zet de wieltjes op het aantal zielen in het werkhuis in Poland Street."),
 "dial": {"wheels": [[str(i) for i in range(10)]] * 3, "answer": [5, 3, 5]},
 "success": L("The lid lifts. On top of the parish linen, wrapped in a duster, lies the handle, and beside it a card.", "Het deksel gaat open. Boven op het linnen van de parochie ligt de zwengel, in een stofdoek, en ernaast een kaart."),
 "hint": L("The beadle chose the number of the house that never sent to Broad Street.", "De bode koos het getal van het huis dat nooit water uit Broad Street haalde."),
 "clue_pages": [22],
 "why": "Answer 5 3 5: the Poland Street workhouse held 535 inmates (p22 text ‘five hundred and thirty-five’, tag ‘Workhouse: 535 souls’; NL ‘vijfhonderdvijfendertig’, ‘Werkhuis: 535 zielen’). Three wheels: blind odds 1 in 1000. Mark: the chest is not in the picture; the puzzle opens from the page (x/y null), like Book VI.",
 "plant": None,
}

HISTORY = {
 "en": {
  "title": "What really happened",
  "lead": "The outbreak, its places, dates and numbers, and what the real people are recorded as doing, are true. You, and everyone listed under ‘Made up’, were invented.",
  "true": [
   "Between 31 August and the end of September 1854, more than 600 people died of cholera in the streets around Broad Street, Soho. Most of the dying happened in the first ten days.",
   "The Broad Street pump was the favourite water in the parish. Shops sold it as ‘sherbet’.",
   "Most doctors believed cholera came from bad air. John Snow, an anaesthetist who had given Queen Victoria chloroform in 1853, believed it was in the water.",
   "Snow walked the district asking where people got their water. The brewery workers (beer and their own well) and the workhouse (its own well) largely escaped. The cap factory (tubs of pump water) and a coffee shop (pump water with dinners) did not. A widow in Hampstead who had the water sent up daily died of it.",
   "On Thursday 7 September Snow put his evidence to the Board of Guardians of St James’s. The handle was removed the next day.",
   "In 1855 the curate Henry Whitehead, who set out to disprove Snow, found a five-month-old girl at 40 Broad Street who fell ill on 28 August, just before the outbreak, and came to see her as its likely source. The surveyor found the drain and cesspool in front of the house leaking into the well, 2 feet 8 inches away.",
   "The parish’s own inquiry agreed with Snow, but the Board of Health’s committee still blamed bad air. The handle was put back. Snow died in 1858.",
  ],
  "invented": [
   "You, the Dunmores, Mr Orme, Dan Mulvey, Mr Tench, Mr Prosser, Bert the flusher and the carter are invented.",
   "Real people (John Snow, Henry Whitehead, Mr Huggins, the surveyor Mr York) do what the record says they did. Every word they speak in this book is invented.",
   "The vestry chest with its three brass wheels, and who physically took the handle off, are invented. The record says only that it was removed on 8 September.",
   "The baby at No. 40 and her parents were real. We have kept to what the record says about them, and named no one who is not named in it.",
   "The coffee-shop keeper is real but her name is not recorded. That she stopped serving the water, and everything she does here beyond telling Snow about her nine customers, is invented. So are your talks with Snow and Whitehead.",
   "The coffee-shop keeper is real but her name is not recorded. That she stopped serving the water, and everything she does here beyond telling Snow about her nine customers, is invented. So are your talks with Snow and Whitehead.",
   "The coffee-shop keeper is real but her name is not recorded. That she stopped serving the water, and everything she does here beyond telling Snow about her nine customers, is invented. So are your talks with Snow and Whitehead.",
  ],
  "uncertain": [
   "How much removing the handle helped is still argued: the outbreak was already falling because so many people had fled. Whitehead thought its real effect was to prevent a second outbreak.",
   "Death counts differ between sources and depend on the area and the days counted; 616 is the figure most often quoted for the whole outbreak.",
   "Florence Nightingale is often said to have nursed Broad Street patients at the Middlesex Hospital. The story rests on a single letter by Elizabeth Gaskell and is disputed, so she is not in this book.",
  ],
  "sources": [
   "John Snow, On the Mode of Communication of Cholera, 2nd ed. (London, 1855). Project Gutenberg.",
   "E. Chave, ‘Henry Whitehead and Cholera in Broad Street’, Medical History 2 (1958).",
   "UCLA Department of Epidemiology, John Snow website: the Broad Street outbreak.",
   "The Times, 27 September 1854: special court of the Metropolitan Commission of Sewers (Michigan State University John Snow Archive).",
   "Henry Whitehead, The Cholera in Berwick Street (1854), and his recollections of 1867.",
   "Report of the Cholera Inquiry Committee, St James’s parish (1855), with surveyor York’s report on No. 40 Broad Street.",
   "General Board of Health, Committee for Scientific Inquiries (1855), as quoted by N. Paneth, American Journal of Public Health (1998).",
   "Wikipedia, ‘1854 Broad Street cholera outbreak’ and ‘John Snow (public house)’, checked against the above.",
  ],
 },
 "nl": {
  "title": "Wat er echt gebeurde",
  "lead": "De uitbraak, de plekken, data en aantallen, en wat de echte mensen volgens de bronnen deden, zijn echt. Jij, en iedereen onder ‘Verzonnen’, is bedacht.",
  "true": [
   "Tussen 31 augustus en eind september 1854 stierven meer dan 600 mensen aan cholera in de straten rond Broad Street in Soho. De meeste doden vielen in de eerste tien dagen.",
   "De pomp in Broad Street had het geliefdste water van de parochie. Winkels verkochten het als ‘sherbet’.",
   "De meeste dokters dachten dat cholera uit kwade lucht kwam. John Snow, een anesthesist die koningin Victoria in 1853 chloroform had gegeven, dacht dat het in het water zat.",
   "Snow liep de wijk door met de vraag waar mensen hun water haalden. De brouwers (bier en een eigen put) en het werkhuis (een eigen put) bleven grotendeels gespaard. De slaghoedjesfabriek (tonnen pompwater) en een koffiehuis (pompwater bij het eten) niet. Een weduwe in Hampstead die het water dagelijks liet brengen, stierf eraan.",
   "Op donderdag 7 september legde Snow zijn bewijs voor aan het Armbestuur van St James. De volgende dag werd de zwengel verwijderd.",
   "In 1855 vond hulppredikant Henry Whitehead, die Snow wilde weerleggen, een meisje van vijf maanden op Broad Street nr. 40 dat op 28 augustus ziek werd, vlak voor de uitbraak, en ging hij haar zien als de waarschijnlijke bron. De landmeter vond de afvoer en beerput voor het huis lekkend naar de put, op 2 voet 8 duim afstand.",
   "Het eigen onderzoek van de parochie gaf Snow gelijk, maar de commissie van de Gezondheidsraad gaf nog steeds de kwade lucht de schuld. De zwengel werd teruggezet. Snow stierf in 1858.",
  ],
  "invented": [
   "Jij, de Dunmores, meneer Orme, Dan Mulvey, meneer Tench, meneer Prosser, Bert de riolenspoeler en de voerman zijn verzonnen.",
   "Echte mensen (John Snow, Henry Whitehead, meneer Huggins, landmeter York) doen wat de bronnen zeggen dat ze deden. Elk woord dat ze in dit boek zeggen, is verzonnen.",
   "De kist in het parochiehuis met zijn drie koperen wieltjes, en wie de zwengel er precies af haalde, zijn verzonnen. De bronnen zeggen alleen dat hij op 8 september werd verwijderd.",
   "Het baby’tje op nr. 40 en haar ouders bestonden echt. We houden ons aan wat de bronnen over hen zeggen, en noemen niemand bij naam die daar niet bij naam genoemd wordt.",
   "De uitbaatster van het koffiehuis bestond echt, maar haar naam is niet bewaard. Dat ze stopte met het water schenken, en alles wat ze hier doet behalve Snow vertellen over haar negen klanten, is verzonnen. Net als jouw gesprekken met Snow en Whitehead.",
   "De uitbaatster van het koffiehuis bestond echt, maar haar naam is niet bewaard. Dat ze stopte met het water schenken, en alles wat ze hier doet behalve Snow vertellen over haar negen klanten, is verzonnen. Net als jouw gesprekken met Snow en Whitehead.",
   "De uitbaatster van het koffiehuis bestond echt, maar haar naam is niet bewaard. Dat ze stopte met het water schenken, en alles wat ze hier doet behalve Snow vertellen over haar negen klanten, is verzonnen. Net als jouw gesprekken met Snow en Whitehead.",
  ],
  "uncertain": [
   "Hoeveel het weghalen van de zwengel hielp, is nog steeds een discussie: de uitbraak nam al af omdat zoveel mensen gevlucht waren. Whitehead dacht dat het vooral een tweede uitbraak voorkwam.",
   "Bronnen geven verschillende dodentallen, afhankelijk van welk gebied en welke dagen je telt; 616 is het getal dat het vaakst wordt genoemd voor de hele uitbraak.",
   "Er wordt vaak gezegd dat Florence Nightingale patiënten uit Broad Street verpleegde in het Middlesex Hospital. Het verhaal steunt op één brief van Elizabeth Gaskell en is omstreden, dus zij staat niet in dit boek.",
  ],
  "sources": None,  # same list as EN
 },
}

SEAL_HISTORY = {
 "en": {
  "title": "What really happened",
  "lead": "The ship, the test, the sinking and the inquest are real. You, Brita and her children were made up.",
  "true": [
   "Vasa was built in Stockholm for King Gustav II Adolf, to the design of the Dutch master shipwright Henrik Hybertsson, who died before she was finished. Hein Jacobsson completed her.",
   "Before she sailed, thirty men ran back and forth across her upper deck while Vice Admiral Klas Fleming watched. She heeled one plank, then two, then three, and the test was stopped. The ship’s master heard Fleming say, ‘If only His Majesty were at home!’ The master did not report it to the king, who was at war in Prussia.",
   "On Sunday 10 August 1628 she sailed from below the palace with her lower gunports open. At Tegelviken a gust heeled her; a second pushed her over, and water poured in through the gunports. She sank after about 1,300 metres, in full view of the city. About thirty people died.",
   "The captain, questioned straight after the sinking, swore the crew had been sober. At the inquest, which began on 5 September, the builder said he had followed the design the king approved; the master told them about the test. No one was blamed, and everyone questioned was later promoted.",
   "Vasa was raised from Stockholm harbour on 24 April 1961, after 333 years, and stands today in the Vasa Museum.",
  ],
  "invented": [
   "You, Brita, Elin and Nils are invented. Every word spoken by Hein Jacobsson and Captain Söfring Hansson in this story is invented, except what the record says they testified.",
   "Which side the runners started from is not recorded. The inquest record says they ran three times, and she heeled one plank, then two, then three.",
  ],
  "uncertain": [
   "The exact number of dead is not known; it is usually given as about thirty.",
  ],
  "sources": [
   "Vasa Museum, Stockholm: ‘The disaster’, ‘The inquest’, ‘Timeline’ (vasamuseet.se).",
   "The Council of State’s letter to the king, 12 August 1628, and the interrogation of Söfring Hansson, 11 August 1628 (Vasa Museum transcriptions).",
  ],
 },
 "nl": {
  "title": "Wat er echt gebeurde",
  "lead": "Het schip, de proef, het zinken en het onderzoek zijn echt. Jij, Brita en haar kinderen zijn verzonnen.",
  "true": [
   "De Vasa werd in Stockholm gebouwd voor koning Gustaaf II Adolf, naar een ontwerp van de Nederlandse meester-scheepsbouwer Henrik Hybertsson, die stierf voordat ze af was. Hein Jacobsson bouwde haar af.",
   "Voordat ze uitvoer, renden dertig man heen en weer over haar bovendek terwijl vice-admiraal Klas Fleming toekeek. Ze helde één plank over, toen twee, toen drie, en de proef werd gestaakt. De schipper hoorde Fleming zeggen: ‘Was Zijne Majesteit maar thuis!’ De schipper meldde het niet aan de koning, die in Pruisen oorlog voerde.",
   "Op zondag 10 augustus 1628 vertrok ze van onder het paleis met haar onderste geschutspoorten open. Bij Tegelviken deed een windvlaag haar overhellen; een tweede duwde haar om, en het water stroomde door de geschutspoorten naar binnen. Ze zonk na ongeveer 1300 meter, in het volle zicht van de stad. Ongeveer dertig mensen kwamen om.",
   "De kapitein, direct na het zinken verhoord, zwoer dat de bemanning nuchter was geweest. Bij het onderzoek, dat op 5 september begon, de bouwer zei dat hij het ontwerp had gevolgd dat de koning goedkeurde; de schipper vertelde over de proef. Niemand kreeg de schuld, en iedereen die werd ondervraagd, werd later bevorderd.",
   "De Vasa werd op 24 april 1961 uit de haven van Stockholm gelicht, na 333 jaar, en staat nu in het Vasamuseum.",
  ],
  "invented": [
   "Jij, Brita, Elin en Nils zijn verzonnen. Elk woord dat Hein Jacobsson en kapitein Söfring Hansson in dit verhaal zeggen, is verzonnen, behalve wat ze volgens de bronnen verklaarden.",
   "Van welke kant de renners begonnen en hoeveel rondes ze precies liepen, is niet bekend. Het museum zegt ‘een paar’.",
  ],
  "uncertain": [
   "Het precieze aantal doden is niet bekend; meestal wordt ‘ongeveer dertig’ genoemd.",
  ],
  "sources": None,
 },
}
