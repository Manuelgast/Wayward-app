# Boek IX · Het zoetste water (NL). Zelfde ids, zelfde volgorde van keuzes als en_sections.py.
N = {}

def nl(i, chapter, tag, text, choices=None, ending=None, moment=None, fact=None):
    N[i] = {"chapter": chapter, "tag": tag, "text": text}
    if choices: N[i]["choices"] = choices
    if ending: N[i]["ending"] = ending
    if moment: N[i]["moment"] = moment
    if fact: N[i]["fact"] = fact

nl(1, "Donderdag 31 augustus · Broad Street", "Soho, 1854. Hitte: dik. Pomp: rij.",
   ["Londen heeft al een week geen zuchtje wind gehad, en Soho staat erin te garen. Op de hoek van Broad Street staat de parochiepomp, zwart ijzer, met een rij kannen zo lang als een bruiloftsstoet. Het beste water van de parochie: koud als een kelder, een tikje zoet. De winkels verkopen het per glas met een lepeltje bruispoeder, en noemen het sherbet.",
    "Je bent drie weken in Londen, jongste tekenaar bij het Rioolbureau in Greek Street, op kamers bij mevrouw Dunmore in Cambridge Street. Haar dochter Kit, negen, staat in de rij met twee kannen. Dan Mulvey van de Leeuwenbrouwerij zwaait met een kroes naar je. Een voerman vult een stenen kruik “voor de oude dame boven in Hampstead, die geen ander water wil”."],
   [("Als je je beurt neemt bij de pomp, net als de rest van Soho,", "Drink bij de pomp"),
    ("Als je in plaats daarvan Dans pint gaat drinken,", "Neem Dans pint"),
    ("Als je naar boven gaat, naar je tekentafel; Greek Street gaat om zeven uur open,", "Ga naar boven, aan het werk")],
   fact="Het water uit de pomp in Broad Street was zo geliefd dat winkels in de buurt het als ‘sherbet’ verkochten, met een beetje bruispoeder erdoor.")

nl(2, "Donderdagnacht · Koud en zoet", "Beker: tin. Water: volmaakt. Klok: twee.",
   ["Je drinkt twee bekers achter elkaar leeg. Het is echt het lekkerste water dat je ooit hebt geproefd, zo koud dat je tanden ervan pijn doen, en als dank aan de pomp sjouw je Kits kannen drie trappen op. Het hele huis drinkt ervan bij het avondeten. De hitte zit op de daken als een broedse kip.",
    "Om twee uur ’s nachts wordt het huis in één keer wakker. Deuren. Voeten op de trap. Beneden roept iemand om een dokter, met een stem die je nog nooit een volwassen man hebt horen gebruiken. Door het open raam lijkt heel Broad Street kaarsen aan te steken, raam na raam, als een straat die zich net iets vreselijks herinnert.",
    "~ Jij voelt je kerngezond. Later lijkt dat nog het vreemdste van alles."],
   [("Als je je laarzen aantrekt en naar beneden gaat om te helpen,", "Ga helpen"),
    ("Als je je deur op de grendel doet en op het daglicht wacht,", "Grendel de deur")])

nl(3, "Donderdagnacht · De Leeuwenbrouwerij", "Leeuwenbrouwerij. Rantsoen: dagelijks. Water: geen.",
   ["Dan tapt je een pint porter in de poort van de brouwerij, onder de geschilderde leeuw. De brouwers krijgen elke dag gratis hun rantsoen bier, en Dan vindt water iets om paarden mee te wassen, en methodisten. “We hebben een eigen put, zo diep als een kerk,” zegt hij, “maar ik heb er nog nooit uit gedronken en dat ga ik ook niet doen.” Er werken hier meer dan zeventig man. Je hebt nog nooit zo’n gezond stel gezien.",
    "Je gaat aangenaam zwaar naar bed en slaapt de eerste helft van de ergste nacht die Soho ooit zal meemaken gewoon door. Om twee uur word je half wakker van deuren, rennende voeten en iemand die om een dokter roept. Je zegt tegen jezelf dat er ergens brand is, en dat brand niet jouw afdeling is."],
   [("Als je opstaat en naar beneden gaat om te kijken,", "Ga kijken"),
    ("Als je je omdraait; je moet om zeven uur in Greek Street zijn,", "Slaap tot de ochtend")],
   fact="De Leeuwenbrouwerij in Broad Street had meer dan zeventig arbeiders. Ze kregen elke dag moutbier, de brouwerij had een eigen put, en de eigenaar dacht dat ze nooit van de pomp dronken. Geen van hen werd ernstig ziek.")

nl(4, "Donderdagnacht · De tekentafel", "Bovenste verdieping. Lamp: aan. Blad: Soho, 1:1056.",
   ["Je steekt de lamp aan en prikt het werk voor morgen op: de riolen van Soho op het grote stafkaartblad, elk rooster in rood. Je hebt sinds de middagthee niets gedronken en hebt het te druk om iets te halen. Ernaast hangt een oude parochiekaart, bruin als toast, met een veld in het westen, beletterd in een zorgvuldige oude hand.",
    "PESTVELD: waar de parochie haar pestdoden begroef, bijna tweehonderd jaar geleden. Afgelopen winter heeft het Rioolbureau er niet ver vandaan nieuwe afvoeren gegraven. In Soho praten ze daarover zoals ze over spoken praten.",
    "~ Om twee uur ’s nachts wordt het huis onder je wakker: deuren, voeten, een man die om een dokter roept."],
   [("Als je je pen neerlegt en naar beneden gaat,", "Ga naar beneden"),
    ("Als je het blad afmaakt; iemand anders haalt de dokter wel,", "Teken door")])

nl(5, "Vrijdag 1 september · Twee uur ’s nachts", "Begane grond. Kaarsen: overal. Meneer Orme: slechter.",
   ["Meneer Orme, de kleermaker van de achterkamer, ligt op zijn bed opgerold als een vuist. Bij het avondeten knipte hij nog stof. Nu is zijn gezicht zo bleek als de kaars en krampen zijn handen, en hij blijft vragen om water, water, alsof niemand hem ooit iets te drinken heeft gegeven. Mevrouw Dunmore staat in haar nachtpon op de trap bevelen te geven aan niemand in het bijzonder.",
    "Kit staat al bij de voordeur met de grote kan, op blote voeten, klaar om naar de pomp te rennen. Het is twintig passen. Het is het beste water van de parochie. Achter je zegt meneer Orme “Alstublieft”, met een stem als papier."],
   [("Als je de kan pakt en water haalt uit Dans brouwerijput,", "Haal brouwerijwater"),
    ("Als je Kit naar de pomp laat rennen; het is twintig passen,", "Laat Kit gaan")],
   moment={"line": "Kit heeft de deur open. De kan zit in haar handen.", "head": "Beslis voordat ze rent",
           "sub": "Wacht je, dan gaat ze waar iedereen heen gaat.", "defaultLabel": "KITS KEUZE", "timeout": "Kit rent naar de pomp…"})

nl(6, "Een einde", "Deur: op de grendel. Week: gemist.",
   ["Je doet de grendel erop, gaat op de deken liggen en luistert de hele nacht naar Broad Street. Op vrijdagavond zit het lawaai binnen in jou. Het water dat je donderdag zo graag dronk, is de hele dag aan het werk geweest.",
    "Zaterdag trappen ze de deur in. Een kar brengt je naar het Middlesex Hospital, waar de zalen sinds vrijdagmiddag vollopen met Soho, en een verpleegster die je nooit goed ziet lepelt je vier dagen lang brandewijn met water in.",
    "~ Je blijft leven, en dat kan de halve zaal niet zeggen. Als je naar buiten komt, is de pomp zijn zwengel kwijt, de straat een hoop gezichten, en is de belangrijkste week van jouw eeuw helemaal zonder jou gebeurd."],
   ending={"title": "Achter een gegrendelde deur", "epilogue": "Je hield de deur dicht. Het water zat al binnen.",
           "hint": "Het gevaar zat niet op straat. Het zat in de beker."})

nl(7, "Vrijdag 1 september · Greek Street", "Rioolbureau. Opdracht: dringend. Uiterlijk: woensdag.",
   ["Het tekenkantoor in Greek Street ruikt naar inkt en zorgen. Om acht uur weet heel Londen dat er iets is gebeurd in de straten rond Golden Square, en tegen maandag weet de halve stad ook al waarom. Het Rioolbureau heeft afgelopen winter afvoeren gegraven bij het oude Pestveld, zeggen ze, en daarmee de pest uit de grond gelaten.",
    "Meneer Tench, hoofdopzichter, legt een geschreven opdracht op je tafel alsof die kan bijten. De Commissie wil uiterlijk woensdag een kaart: elke dode erop, elk rooster, elke afvoer, zodat iedereen kan zien dat de riolen geen schuld hebben. “Feiten,” zegt meneer Tench. “Feiten zijn onze vrienden.” Hij zegt het als een man die er maar weinig heeft ontmoet."],
   [("Als je begint bij het oude Pestveld, waar de kranten kijken,", "Begin bij het Pestveld"),
    ("Als je begint in Broad Street, waar de doden zijn,", "Begin in Broad Street")],
   fact="Binnen zes dagen na het begin van de uitbraak was in de zwaarst getroffen straten meer dan driekwart van de bewoners vertrokken.")

nl(8, "Vrijdag 1 september · Ochtendgloren", "Brouwerijplaats. Put: diep. Water: smaakt naar ijzer.",
   ["Dan, uit zijn bed op de brouwerijzolder gehaald, laat een emmer zakken in een put die zo diep is dat je hem pas na lange tijd hoort landen. Het water smaakt naar ijzer en oude steen. Meneer Orme drinkt het, vraagt om meer, en sterft toch kort na zonsopgang, terwijl Kit op de trap voor zijn deur slaapt. Wat hem ook te pakken had, hij had het al voordat jij kwam.",
    "Mevrouw Dunmore zegt dat brouwerijwater niet geschikt is voor een christenmens en dat ze als een fatsoenlijke vrouw van de pomp haalt, dank je wel. Dan kijkt ze naar de karren in Broad Street en wordt stil. Bij het ontbijt heeft ze het over haar zus in Croydon, die een tuin heeft en nauwelijks buren."],
   [("Als je naar kantoor gaat; je bent al te laat,", "Ga naar kantoor"),
    ("Als je blijft en elke druppel die de Dunmores drinken zelf uit Dans put haalt,", "Haal hun water zelf"),
    ("Als je mevrouw Dunmore helpt inpakken voor Croydon,", "Help ze vertrekken")])

nl(9, "Zaterdag 2 september · De tweede verdieping", "Tweede verdieping. Kan: leeg. Mevrouw Dunmore: niet goed.",
   ["Kit kwam van de pomp terug met de grote kan tot de rand vol, en meneer Orme dronk, en mevrouw Dunmore dronk ook, staand bij het aanrecht in de hitte, een hele beker, want op zo’n nacht gaat er niets boven. Meneer Orme sterft bij zonsopgang. Op zaterdagmiddag gaat mevrouw Dunmore op de overloop van de tweede verdieping zitten en komt niet meer overeind.",
    "Broad Street is leeggelopen als een schouwburg na een brand. De helft van de luiken is dicht. De dokters lopen zich de benen uit het lijf, en een koetsier vertelt je dat het Middlesex Hospital sinds vrijdagmiddag mensen uit Soho opneemt, zoveel als er bedden zijn. Kit houdt haar moeders hand vast en kijkt jou aan alsof jij een grote mens bent."],
   [("Als je een huurrijtuig neemt en haar naar het Middlesex Hospital brengt,", "Breng haar naar het ziekenhuis"),
    ("Als je haar hier verzorgt; er zit genoeg goed water in de kan,", "Verzorg haar thuis")])

nl(10, "Vrijdag 1 september · Het Pestveld", "Marshall St. Oud Pestveld. Doden: drie.",
   ["Het oude Pestveld is nu huizen, en een heleboel wasgoed. Je loopt de rand af met je meetketting en je boekje en tekent elke dode in die je binnen de lijn van de oude kaart vindt. Het duurt niet lang. Binnen het veld vind je er drie. Twee straten naar het oosten, richting Broad Street, dragen ze uit elk tweede huis iemand naar buiten.",
    "Een magere jongeman van een stuiverskrant loopt je al een tijdje achterna, potlood in de aanslag. Hij heet meneer Prosser, en hij wil heel graag een tekening: het Pestveld, de nieuwe afvoer, een pijl van het een naar het ander. “Onze lezers willen het begrijpen,” zegt hij, en biedt je een gienje, meer dan de Commissie je in een week betaalt."],
   [("Als je hem de tekening verkoopt die hij wil,", "Verkoop hem de pijl"),
    ("Als je de karren volgt naar het oosten, richting Broad Street,", "Volg de karren")],
   fact="Veel mensen gaven eerst de schuld aan nieuwe riolering bij een oude pestbegraafplaats. Bij het rapport van haar ingenieur zei de voorzitter van de Rioolcommissie dat er maar drie doden binnen het oude veld waren gevallen, en dat de ziekte ‘totaal niets met het pestveld te maken had’.")

nl(11, "Zaterdag 2 september · Broad Street", "Broad St. Luiken: dicht. Karren: druk.",
   ["Op zaterdag ziet Broad Street eruit als een straat in een droom over een straat. Luiken dicht. Deuren open. Stro op de keien voor huizen waar iemand ziek ligt, zodat de karren niemand wakker maken. Wie weg kon, is weg, met het beddengoed op een kruiwagen; wie er nog is, kon niet weg. En middenin staat de pomp op zijn hoek, zwengel omhoog, zwart en geduldig, en iemand vult een kan.",
    "Je opdracht zegt: elke dode. Je slaat je boekje open bij de eerste deur. Verderop gaat een jonge geestelijke met een mand een huis binnen waar hij vandaag duidelijk al eerder is geweest, en waar hij duidelijk nog terugkomt."],
   [("Als je van deur tot deur gaat en telt, zoals opgedragen,", "Tel elke deur"),
    ("Als je de geestelijke achterna gaat en vraagt hoe je kunt helpen,", "Help de geestelijke")])

nl(12, "Zaterdag 2 september · St Luke’s, Berwick Street", "St Luke’s. Hulppredikant: moe. Lamp: nodig.",
   ["De geestelijke is de hulppredikant van St Luke’s, meneer Whitehead, nog geen dertig, met een gezicht dat sinds donderdag niet heeft geslapen. Hij vraagt niet wie je bent. Hij geeft je zijn lamp en neemt je mee een donkere trap op, naar een kamer waar een moeder en twee kinderen naast elkaar liggen, en hij gaat bij ze zitten alsof hij alle tijd van de wereld heeft.",
    "Na afloop, op de kerktrap, zegt hij dat er helemaal geen paniek is. De mensen staan elkaar bij en verplegen hun buren. Naar de oorzaak wil hij niet raden, behalve dat er dit jaar iets in de lucht hangt dat een plaag in de hand werkt, en dat het vuil en de drukte van deze straten de rest doen."],
   [("Als je met meneer Whitehead meegaat op zijn ronde,", "Blijf bij de hulppredikant"),
    ("Als je teruggaat naar je boekje en de deuren telt,", "Ga terug naar het tellen")],
   fact="Henry Whitehead, hulppredikant van St Luke’s in Berwick Street, bezocht tijdens de uitbraak voortdurend de zieken. In een pamflet dat najaar schreef hij: ‘Paniek was er niet’, en dat ‘de mensen elkaar bijstonden’. Hij gaf de schuld aan een atmosfeer die ‘gunstig was voor het ontstaan van een zeer geduchte plaag’, verergerd door vuil en overbevolking.")

nl(13, "Dinsdag 5 september · Somerset House", "Bureau van de Burgerlijke Stand. Lijst: week tot 2 sept.",
   ["De stille dokter heeft bij het Bureau van de Burgerlijke Stand de lijst opgevraagd van de doden in de week tot en met twee september, en vraagt of je met hem naar Somerset House loopt om hem op te halen, omdat jij de straten inmiddels op huisnummer kent. Het is een lange bladzijde in klerkenschrift: naam, leeftijd, adres, oorzaak. Drieëntachtig van de mensen erop stierven in de laatste drie dagen van die week, in de drie wijken rond de pomp.",
    "Hij leest hem staand, in de gang, en om de paar regels houdt hij op en kijkt hij naar jou, want jij bent in die huizen geweest. Jij weet welke van Broad Street haalden. Jij weet welke ergens anders haalden, en wie helemaal niets haalde."],
   [("Als je woensdag met hem meegaat naar het koffiehuis bij de pomp,", "Ga naar het koffiehuis"),
    ("Als je woensdag de voerman achternagaat, naar Hampstead,", "Ga naar Hampstead")],
   fact="Snow vroeg bij het Bureau van de Burgerlijke Stand de lijst op van de choleradoden in de week tot en met 2 september, en onderzocht de 83 sterfgevallen in de laatste drie dagen van die week.")

nl(14, "Een einde", "Pijl: verkocht. Gienje: op. Veld: onschuldig.",
   ["Meneer Prossers lezers krijgen maandag hun pijl: het Pestveld, de nieuwe afvoer, en een dikke zwarte lijn van het een naar het ander. Het is een groot succes. Mensen komen van de andere kant van Londen om op het oude veld te staan snuffelen.",
    "Drie weken later bespreekt de Rioolcommissie het rapport van haar ingenieur. De riolen zijn schoon, zegt de voorzitter, en de ziekte had ‘totaal niets met het pestveld te maken’, waar in totaal drie doden vielen. Meneer Tench leest het hardop voor in het tekenkantoor, met jouw krantenpijl naast zich op het prikbord, en daarna leest hij jou je ontslag voor.",
    "~ Daarna teken je kaarten voor meneer Prosser. Ze zijn erg populair, en niet één ervan klopt."],
   ending={"title": "Het Pestveld", "epilogue": "Een dikke pijl, een goede gienje, en het verkeerde spook.",
           "hint": "Tel de doden voordat je de pijl tekent."})

nl(15, "Zaterdag 2 – zondag 3 september · Van deur tot deur", "Boekje: veertig bladzijden. Streepjes: dringen samen.",
   ["Je gaat van deur tot deur met je boekje, zoals opgedragen, en zet voor elke dode een klein zwart streepje op het blad, bij het huis waar het gebeurde. Niemand weigert je. Mensen willen dat iemand het opschrijft. Op zondagavond ziet je blad eruit alsof iemand op de hoek van Broad Street en Cambridge Street inkt heeft gemorst en die heeft laten uitlopen.",
    "De streepjes staan het dichtst bij de pomp en dunnen uit naarmate je verder wegloopt, straat na straat, als kringen in het water. Je ziet het, en weet niet wat je ermee moet. Op zondagavond, bij de pomp zelf, staat een stille man in een donkere jas een glazen fles met pompwater omhoog te houden in het laatste licht."],
   [("Als je hem gaat vragen waar hij naar kijkt,", "Vraag het de man"),
    ("Als je maandagochtend meteen met je blad naar meneer Tench gaat,", "Breng verslag uit aan Tench")],
   fact="Snow telde in de buurt 143 dodelijke cholera-aanvallen op 1 september en 116 op 2 september.")

nl(16, "Zaterdag 2 – zondag 3 september · De ronde van de hulppredikant", "Rondes: vier per dag. Slaap: weinig.",
   ["Die hele nacht en de hele zondag draag jij de mand van de hulppredikant: bouillon, schoon linnen, een gebedenboek, de lamp. Meneer Whitehead kent elk gezin bij naam en elke trap aan zijn kapotte tree. Voor elke dode zet je een klein zwart streepje op je blad, zoals opgedragen. Op nummer 40 in Broad Street doet de vrouw van een jonge politieagent open met rode ogen en een babymutsje in haar hand, en meneer Whitehead gaat alleen naar binnen.",
    "Hij weet zeker dat het de lucht is. Jij bent minder zeker. Waarom zoveel in dit huis, en niemand in dat? Waarom blijven de brouwers ongedeerd? Je draait die vragen om als steentjes in een zak. Zondagavond hoor je dat er een stille dokter bij de pomp staat, die vraagt naar het water. De hulppredikant weet zeker dat een zorgvuldig onderzoek de dokter ongelijk zal geven."],
   [("Als je tot het eind van de week bij de hulppredikant blijft,", "Blijf tot het eind"),
    ("Als je de dokter en zijn vragen achternagaat,", "Volg de dokter")])

nl(17, "Een einde", "Middlesex Hospital. Bedden: vol. Hulpen: gezocht.",
   ["Het rijtuig brengt je naar het noorden, naar het Middlesex Hospital, waar de choleraafdelingen sinds vrijdagmiddag vollopen met Soho. Ze vinden een bed voor mevrouw Dunmore. Voor jou vinden ze geen stoel, maar wel een emmer, een schort en heel veel te doen, en je blijft.",
    "Acht dagen lang draag, til, haal en vouw je. Je wordt er heel goed in. Bij elk bed hoor je dezelfde twee woorden, Broad Street, en geen moment denk je eraan te vragen waarom. Mevrouw Dunmore blijft leven. Kit slaapt in de portiersloge en krijgt van iedereen te eten.",
    "~ Op de negende dag ga je terug naar Greek Street. Het kantoor wilde uiterlijk woensdag een kaart van elke dode in Soho, met jouw naam op de opdracht. Iemand anders heeft hem getekend."],
   ending={"title": "Het Middlesex", "epilogue": "Acht dagen goed werk, en geen tijd om je af te vragen waarom.",
           "hint": "Een hele zaal zei Broad Street. Iemand moest vragen waarom."})

nl(18, "Een einde", "Kan: bijgevuld. Beker: gedeeld.",
   ["Je verzorgt haar zelf, wat moedig en lief is, en je geeft haar wat elke verpleegster in Londen geeft: veel water, zo koud als je het kunt krijgen, van de beste pomp van de parochie. In de hitte van de overloop drink je zelf ook wat.",
    "Op maandag brengt de kar jullie allebei naar het Middlesex. Mevrouw Dunmore komt in oktober thuis, mager als een hark en woedend over de staat van haar gordijnen. Jij komt in november thuis.",
    "~ Van de eerste week van september zul je je bijna niets herinneren. Alleen de smaak van het water: heel koud, en heel licht zoet."],
   ending={"title": "Het zoetste water", "epilogue": "Het liefste wat je wist, was het ergste wat je kon doen.",
           "hint": "Vraag waar een beker gevuld is, voordat je hem geeft."})

nl(19, "Maandag 4 september · Waar haalden ze hun water?", "Boekje: gedeeld. Vraag: één.",
   ["De dokter heet Snow. Hij woont in Sackville Street, vijf minuten verderop, en mevrouw Dunmore zegt dat hij de man is die de koningin chloroform gaf toen prins Leopold werd geboren, vorig jaar. Hij heeft één vraag, en die stelt hij bij elke deur, vriendelijk, alsof het de gewoonste zaak van de wereld is. Niet wie er stierf, of wanneer, of de afvoer stinkt. Waar haalden ze hun water?",
    "Hij heeft een theorie, zegt hij, die de meeste collega’s onsmakelijk of belachelijk vinden: dat deze ziekte van mens tot mens gaat via wat ze doorslikken, niet via wat ze inademen. Theorieën interesseren hem vandaag niet. Hem interesseren huizen waar mensen hadden moeten sterven, en het niet deden."],
   [("Als je hem meeneemt naar de plekken waar mensen gezond bleven,", "Waar ze gezond bleven"),
    ("Als je hem meeneemt naar de plekken waar ze samen stierven,", "Waar ze samen stierven")])

nl(20, "Maandag 4 september · De mening van meneer Tench", "Greek St. Blad: gespikkeld. Meneer Tench: zeker.",
   ["Meneer Tench prikt je blad aan de muur en kijkt er lang naar. De streepjes liggen in een grote vlek rond de pomp. Over de pomp begint hij niet. “Vuiligheid,” zegt hij ten slotte. “Oude huizen, armoe, geen afvoer, overbevolking. Kwade lucht die uit de huizen zelf opstijgt. Onze riolen zijn schoon, en dit bewijst het. Teken het zo en we zijn allemaal op tijd thuis voor het eten.”",
    "Hij heeft half gelijk, en dat is de ergste soort gelijk. De riolen zijn schoon; de ingenieur van de Commissie is naar beneden geweest en heeft het gezien. Maar zijn vinger, tikkend op de muur, komt telkens op dezelfde zwarte hoek terecht, en telkens ziet hij het niet."],
   [("Als je het tekent zoals hij wil: vuile huizen, kwade lucht, schone riolen,", "Teken het zoals hij wil"),
    ("Als je zijn kaart voor hem tekent, en daarna je eigen kaart,", "Teken twee kaarten"),
    ("Als je aanbiedt zelf de riolen in te gaan, om te bewijzen dat ze schoon zijn,", "Ga het riool in")])

nl(21, "Een einde", "Week: voorbij. Mand: leeg. Hulppredikant: niet overtuigd.",
   ["Je blijft tot het eind bij meneer Whitehead. Op vrijdag raakt de pomp in Broad Street op advies van de dokter zijn zwengel kwijt, en het aantal doden, dat al daalde, daalt verder. De hulppredikant is niet overtuigd. Mensen vertrokken, zegt hij, en de lucht veranderde; je kunt net zo goed het weer bedanken.",
    "Jij gaat terug naar het tekenen van afvoeren, en de hulppredikant terug naar zijn parochie. Je denkt nog vaak aan hem. Hij was de vriendelijkste man die je ooit ontmoette, hij had het mis over het enige wat ertoe deed, en hij was het soort man dat daar, met genoeg tijd, zelf achter zou kunnen komen.",
    "~ Dat kwam hij ook. Maar dat staat op een andere bladzijde, en die heb jij nooit omgeslagen."],
   ending={"title": "De ronde van de hulppredikant", "epilogue": "Een week vriendelijkheid. Het antwoord lag twee straten verderop.",
           "hint": "Hij was eerlijk genoeg om zijn eigen ongelijk te bewijzen. Volg eerst de dokter, en kom dan bij hem terug."})

nl(22, "Dinsdag 5 september · Poland Street en de brouwerij", "Werkhuis: 535 zielen. Doden: vijf. Pomp: eigen.",
   ["Het werkhuis van St James in Poland Street staat een paar minuten van de pomp, omringd door stervenden, en huisvest vijfhonderdvijfendertig van de armste mensen van de parochie, zo dicht op elkaar als mensen maar kunnen. Volgens elke dokter zou het een knekelhuis moeten zijn. De directeur laat je het register zien. Er zijn er vijf gestorven.",
    "Het werkhuis heeft een eigen pompput op het binnenplein, zegt hij. Ze hebben nooit water uit Broad Street gehaald. In de Leeuwenbrouwerij vertelt de eigenaar, meneer Huggins, de dokter hetzelfde verhaal in andere woorden: niet één van zijn mannen is er erg aan toe geweest. Ze hebben hun bier en hun eigen diepe put, en hebben de straatpomp nooit geproefd."],
   [("Als je woensdag de voerman achternagaat, naar Hampstead,", "Ga naar Hampstead"),
    ("Als je met de dokter naar Somerset House gaat voor de lijst van de doden,", "Ga naar Somerset House")],
   fact="Van de 535 bewoners van het werkhuis in Poland Street stierven er maar vijf aan cholera. Het werkhuis had een eigen pompput en haalde nooit water uit Broad Street.")

nl(23, "Woensdag 6 september · Het koffiehuis", "Koffiehuis. Sherbet: van de kaart. Klanten: vermist.",
   ["Het koffiehuis bij de pomp geeft werklieden hun middageten, en schenkt er gratis pompwater bij, omdat het het beste van de parochie is. De uitbaatster is een stevige vrouw met haar mouwen tot de schouders opgerold. Deze week schenkt ze het water niet meer, en ze kan je niet zeggen waarom, behalve dat ze een gevoel heeft.",
    "De dokter vraagt hoeveel klanten ze kent die gestorven zijn. Ze telt op haar vingers en moet met de tweede hand opnieuw beginnen. Negen. Negen mannen die vorige week aan deze tafels zaten en uit deze glazen dronken. Op de plank achter haar staat het sherbetpoeder in zijn blik, ongeopend."],
   [("Als je donderdag met de dokter naar het Armbestuur gaat,", "Ga naar het Armbestuur"),
    ("Als je blijft en haar helpt opnieuw te beginnen: brouwerijwater, verkocht als sherbet,", "Begin een sherbethandel")],
   fact="Op 6 september vertelde de uitbaatster van een koffiehuis bij de pomp, waar bij het middageten pompwater werd geschonken, aan Snow dat ze al van negen klanten wist die gestorven waren.")

nl(24, "Dinsdag 5 september · Broad Street nr. 37", "Slaghoedjesfabriek. Tonnen: twee. Handen: vermist.",
   ["Op nummer 37 maken ze slaghoedjes, de koperen dopjes die een geweer laten afgaan. Er werken tweehonderd mensen, en bij de deur staan twee tonnen water, altijd gevuld uit de pomp op straat, voor wie dorst heeft, en in deze hitte is dat iedereen. De tonnen zijn nog vol. Niemand drinkt.",
    "De voorman leest de namen voor van wie ziek naar huis ging en niet terugkwam. Zestien mannen. Twee vrouwen. Ze stierven thuis, ieder in een eigen huis, en daarom telde in het begin niemand ze bij elkaar op. De dokter schrijft het getal op, en dan het woord tonnen, en zet er een streep onder."],
   [("Als je woensdag met hem meegaat naar het koffiehuis bij de pomp,", "Ga naar het koffiehuis"),
    ("Als je naar Hampstead gaat, achter de voerman aan die je donderdag zag,", "Ga naar Hampstead")],
   fact="In de slaghoedjesfabriek op Broad Street nr. 37 stonden twee tonnen pompwater voor de arbeiders. Achttien van hen, zestien mannen en twee vrouwen, stierven thuis aan cholera.")

nl(25, "Woensdag 6 september · West End, Hampstead", "Hampstead. Lucht: schoon. Kruik: dagelijks bezorgd.",
   ["De voerman gaat elke dag naar Hampstead, zoals altijd, en neemt je mee voor twee pence. Hampstead is hoog en groen, precies waar een dokter je heen zou sturen om aan kwade lucht te ontsnappen. Bij een wit huis in West End stopt hij uit gewoonte, met de grote stenen kruik Broad Street-water, en dan herinnert hij het zich, en stapt niet af.",
    "De oude dame die hier woonde, was al maanden niet in Broad Street geweest. Ze vond het water gewoon lekkerder, en liet het elke dag brengen. Ze dronk het donderdag de eenendertigste en vrijdag nog eens, en stierf op zaterdag. Haar nicht dronk er ook van, ging naar huis in Islington, hoog en gezond, en stierf daar."],
   [("Als je naar beneden haast om het de dokter vóór donderdag te vertellen,", "Haast je terug"),
    ("Als je hierboven in de schone lucht blijft tot het voorbij is,", "Blijf in Hampstead")],
   fact="Een weduwe in West End, Hampstead, was al maanden niet in Broad Street geweest, maar liet het water dagelijks met een kar brengen omdat ze het lekkerder vond. Ze dronk het op 31 augustus en 1 september en stierf op 2 september. Haar nicht, die er ook van dronk, stierf thuis in Islington.")

nl(26, "Donderdag 7 september · Het Armbestuur", "Parochiehuis. Armbestuur. Avond.",
   ["Op donderdagavond vergadert het Armbestuur van de parochie St James bij kaarslicht. Dokter Snow, de stille man die iedereen naar het water vraagt, gaat naar binnen met zijn lijst en zijn boekje, en vraagt hun de zwengel van de pomp in Broad Street te halen. Jij wacht in de gang, met je blad opgerold onder je arm. Door de deur hoor je stoelen kraken, en stemmen omhooggaan en weer zakken.",
    "De deur gaat open. Een bestuurder met een gouden horlogeketting kijkt de gang in. “Is hier iemand van het Rioolbureau? Ons wordt verteld dat het de riolen zijn. Of de pestkuil. Of de lucht.” Iedereen op de bank kijkt naar jou, en je voelt het blad onder je arm, elk zwart streepje erop."],
   [("Als je naar voren stapt en vertelt wat je blad laat zien,", "Spreek je uit"),
    ("Als je naar je laarzen blijft kijken; het is niet jouw plaats,", "Zeg niets"),
    ("Als je langs hem heen duwt en roept dat de zwengel eraf moet,", "Roep het")],
   moment={"line": "De bestuurder wacht. De hele gang wacht.", "head": "Antwoord voordat hij de deur dichtdoet",
           "sub": "Wacht je, dan gaat de deur zonder jou dicht.", "defaultLabel": "DE DEUR GAAT DICHT", "timeout": "De deur gaat dicht…"},
   fact="Snow legde zijn bewijs op donderdagavond 7 september 1854 voor aan het Armbestuur van de parochie St James. De zwengel van de pomp werd de volgende dag verwijderd.")

nl(27, "Een einde", "Kaart: officieel. Dank: hartelijk. Pomp: werkt.",
   ["Je tekent het zoals hij wil, en het is prachtig werk: de oude huizen gearceerd naar overbevolking, de kwade lucht die er in fijne stippellijntjes uit opstijgt, de riolen in schoon, zelfverzekerd rood. De Commissie vindt het zo mooi dat hij naast het rapport van de ingenieur komt te hangen. De ziekte, zegt de voorzitter, kwam door ‘de vuile en ongedraineerde staat van de huizen’.",
    "Je kaart wordt ingelijst in het tekenkantoor, waar hij jarenlang hangt.",
    "~ Elke lijn klopt, op één na, en dat is de enige die ertoe doet. Niemand tekent ooit een pijl naar de pomp."],
   ending={"title": "Vuil en ongedraineerd", "epilogue": "Een prachtige kaart van het verkeerde antwoord.",
           "hint": "Je streepjes dringen samen rond één hoek. Vraag wat daar staat."})

nl(28, "Dinsdag 5 september · Twee kaarten", "Twee bladen. Eén voor de muur. Eén voor de waarheid.",
   ["Je tekent meneer Tench zijn kaart, omdat hij erom vroeg en omdat het je werk is: huizen, afvoeren, de riolen in schoon rood, en dat klopt. Daarna, bij lamplicht, als het kantoor naar huis is, teken je je eigen kaart. Geen lucht, geen vuil, geen meningen. Alleen de straten, de pompen, elke pomp in de wijk, en een klein zwart streepje voor elke dode, bij het huis waar het gebeurde.",
    "Als je klaar bent, doe je een stap achteruit en zie je wat de stad pas een generatie later zal toegeven. De streepjes stapelen zich op rond Broad Street als sneeuw tegen een deur, en dunnen uit naar elke andere pomp. Je hebt geen theorie getekend. Je hebt getekend waar mensen stierven."],
   [("Als je je eigen kaart donderdag naar het Armbestuur brengt,", "Breng hem naar het Armbestuur"),
    ("Als je hem oprolt en in je la opsluit,", "Sluit hem op"),
    ("Als je hem naar de Gezondheidsraad stuurt, die hier een commissie voor heeft,", "Stuur hem naar de Raad")])

nl(29, "Een einde", "Hampstead. Lucht: schoon. Soho: elders.",
   ["Je blijft in Hampstead, waar de lucht schoon is en de dokters het zouden goedkeuren. Je vindt een kamer bij een weduwe die bijen houdt, met uitzicht op heel Londen dat bruin en rokerig in het dal ligt, als iets wat op het fornuis is blijven staan.",
    "Van hierboven kijk je toe hoe de stad het verder afhandelt. Zaterdag hoor je dat de pomp in Broad Street zijn zwengel kwijt is. In het voorjaar hoor je dat de dokters hebben besloten dat het toch de lucht was.",
    "~ Je denkt aan de oude dame in West End, en haar kruik, en de schone lucht waarin ze stierf. Het lukt je nooit helemaal om het iemand te vertellen."],
   ending={"title": "Schone lucht", "epilogue": "De schoonste lucht van Londen, en het verhaal bleef hier bij jou.",
           "hint": "Wat je in Hampstead leerde, was in Soho nodig."})

nl(30, "Donderdag 7 september · Wat het blad laat zien", "Armbestuur: luistert. Blad: uitgerold.",
   ["Je stapt naar voren en rolt het blad uit op het eind van hun tafel, tussen de kaarsen. Je vertelt wat waar is. De riolen zijn schoon; de ingenieur van de Commissie is erin geweest. In het oude Pestveld, waar de kranten de schuld leggen, staan drie streepjes. Dan leg je je vinger op de hoek van Broad Street, waar de zwarte streepjes zo dicht staan dat je de straat ertussen niet meer ziet.",
    "Niemand zegt iets. De stille dokter kijkt niet naar jou; hij kijkt naar de kaart, alsof hij erop had gewacht. De voorzitter bedankt je op de toon die voorzitters gebruiken, de deur gaat dicht, en je staat weer in de gang met de rest van de parochie, te wachten."],
   [("Als je bij het eerste licht bij de pomp staat om te zien wat ze besloten,", "Ga bij dageraad naar de pomp")])

nl(31, "Een einde", "Gang. Ogen: op laarzen.",
   ["Je blijft naar je laarzen kijken, en de bestuurder doet de deur dicht. De vergadering duurt lang. De dokter gaat naar huis met zijn boekje, en jij met je blad.",
    "’s Ochtends is de zwengel van de pomp in Broad Street verdwenen. Ze besloten het zonder jou. Ze hadden je helemaal niet nodig, zo te zien, en dat is een opluchting en een teleurstelling in precies gelijke delen, en je komt er nooit achter welk deel groter is.",
    "~ Jaren later, als mensen het over die kaart hebben, zeg je niets, uit gewoonte."],
   ending={"title": "Niet mijn plaats", "epilogue": "De geschiedenis gebeurde in de kamer ernaast, en jij bleef in de gang.",
           "hint": "Als de deur opengaat en iemand het vraagt, is het je plaats wel."})

nl(32, "Een einde", "Gang. Stem: verheven. Bode: ontboden.",
   ["Je duwt langs hem heen en roept. Haal de zwengel eraf! Het is de pomp, het is het water, je hebt het gezien, haal hem eraf! Het is volkomen waar wat je roept, en je roept het zo hard dat twee bestuurders opstaan en de bode wordt gehaald.",
    "De bode zet je, met enig ceremonieel, op straat. Een verslaggever die daar stond te wachten, schrijft alles op. De volgende ochtend gaat de zwengel inderdaad van de pomp, op het stille bewijs van de dokter. De kranten hebben liever jouw deel.",
    "~ Meneer Tench leest de krant, en leest jou daarna je ontslag voor. Gelijk hebben, blijkt, is niet hetzelfde als gehoord worden."],
   ending={"title": "Buiten de orde", "epilogue": "De goede woorden, op het verkeerde volume.",
           "hint": "Een stil feit op tafel weegt zwaarder dan een kreet in de gang."})

nl(33, "Een einde", "La: op slot. Kaart: opgerold.",
   ["Je rolt je kaart op en sluit hem op in je la, omdat het niet is waar je om gevraagd werd, en een jongste tekenaar geeft zijn meerderen geen antwoorden waar ze niet om vroegen. De kaart van meneer Tench komt in het rapport van de Commissie. Hij is erg mooi.",
    "Op vrijdag, op advies van een stille dokter, raakt de pomp in Broad Street toch zijn zwengel kwijt. Het jaar erop publiceert de dokter een eigen kaart, en die lijkt heel erg op de jouwe.",
    "~ Je bewaart de jouwe je hele leven. Soms rol je hem uit op de keukentafel en kijk je naar de zwarte streepjes, opgestapeld op één hoek, en denk je aan hoe kort de wandeling was van de la naar het parochiehuis."],
   ending={"title": "De kaart in de la", "epilogue": "Je tekende de waarheid, en toen borg je hem op.",
           "hint": "Een kaart in een la heeft nog nooit iets tegengehouden."})

nl(34, "Vrijdag 8 september · Eerste licht", "Broad St. Zwengel: eraf. Kannen: weggestuurd.",
   ["Bij het eerste licht komen twee mannen van de parochie met een moersleutel en een hamer naar de pomp en halen de zwengel eraf. Het is niet spectaculair. Het piept. Een van hen geeft hem aan jou om vast te houden terwijl zijn maat de pen eruit slaat, en je staat in de lege straat met de zwengel van de beroemdste pomp van Londen in je handen, al weet nog niemand dat hij dat is.",
    "De eerste vrouwen met kannen komen de hoek om en blijven staan, niet blij. De bode neemt de zwengel mee en sluit hem op in de kist in het parochiehuis, met een slot van drie koperen wieltjes.",
    "~ Die middag wordt de jonge politieagent op nummer 40 ziek. Zijn baby is vorige week gestorven."],
   [("Als je naar huis gaat en voor het eerst in een week slaapt,", "Ga naar huis en slaap"),
    ("Als je het de hulppredikant gaat vertellen, die nog steeds denkt dat het de lucht is,", "Vertel het de hulppredikant")],
   fact="Thomas Lewis, politieagent op Broad Street nr. 40, wiens dochtertje op 2 september was gestorven, werd op 8 september ziek: precies de dag waarop de zwengel werd verwijderd. Whitehead oordeelde later dat het weghalen van de zwengel ‘waarschijnlijk alles te maken had met het voorkomen van een nieuwe uitbraak’.")

nl(35, "Een einde", "Zwengel: eraf. Straat: stil. Jij: slaapt.",
   ["Je gaat naar huis en slaapt veertien uur. Als je wakker wordt, daalt het aantal doden, zoals het al daalde, omdat zoveel mensen gevlucht zijn en het ergste voorbij is. Een eeuw lang zullen mensen ruziën over hoeveel de zwengel heeft gedaan.",
    "In het voorjaar, als ze de grond bij nummer 40 openmaken, beseft de hulppredikant van St Luke’s wat de zwengel misschien heeft tegengehouden. De jonge politieagent werd ziek op precies de dag dat de zwengel eraf ging, en zijn ziekte, zal de hulppredikant betogen, verdween in dezelfde lekkende beerput als die van zijn dochter, een meter van de put. De hulppredikant, die zo zeker wist dat het de lucht was, zal schrijven dat het weghalen van de zwengel waarschijnlijk alles te maken had met het voorkomen van een nieuwe uitbraak.",
    "~ Jij had hem in je handen, één minuut, in een lege straat."],
   ending={"title": "De zwengel", "epilogue": "Je hield de zwengel van de pomp vast terwijl ze hem weghaalden.",
           "hint": "Feiten op tafel, en het lef om ze daar neer te leggen."})

nl(36, "Voorjaar 1855 · Het onderzoek van de hulppredikant", "St Luke’s. Commissie: in zitting. Hulppredikant: vastbesloten.",
   ["De parochie heeft een Onderzoekscommissie Cholera ingesteld. Meneer Whitehead zit erin, en hij wil bewijzen dat de stille dokter het mis heeft. De hele winter bezoekt hij elk gezin opnieuw, vier, vijf keer, met een boek vol vragen. Jij helpt hem ’s avonds.",
    "In het voorjaar vindt hij een regel waar hij overheen had gelezen: een meisje van vijf maanden op nummer 40, ziek geworden op achtentwintig augustus, vlak voor de uitbraak, gestorven op twee september. Haar moeder vertelt dat ze de luiers in een emmer liet weken en die leeggooide in de beerput aan de voorkant van het huis. Een landmeter, meneer York, wordt gestuurd om de grond open te maken. Hij zoekt een kettingman die een waterpas kan lezen en niet bang is voor modder."],
   [("Als je met meneer York de sleuf in gaat,", "Ga de sleuf in"),
    ("Als je wegloopt; je hebt genoeg gedaan voor deze straat,", "Loop weg")],
   fact="De parochie St James stelde in november 1854 een Onderzoekscommissie Cholera in. Whitehead, die erin ging om Snow te weerleggen, vond een meisje van vijf maanden op Broad Street nr. 40, ziek geworden op 28 augustus, vlak voor de uitbraak, wier moeder het vuile water in de beerput aan de voorkant van het huis gooide. Hij ging haar zien als de waarschijnlijke bron.")

nl(37, "Zondag 3 september · Een fles in het licht", "Pomp. Avond. Fles: omhoog.",
   ["De stille man is een dokter. Hij heeft een glazen fles gevuld bij de pomp en draait hem langzaam in het avondrood, als een juwelier. Vanavond ziet het water er schoon uit, zegt hij, schoner dan hij had verwacht, en hij klinkt bijna teleurgesteld. Hij komt morgen terug, en overmorgen, om opnieuw te kijken, want één schoon glas bewijst niets.",
    "Hij kijkt naar je boekje. Hij kijkt naar de zwarte streepjes die zich rond de hoek verdringen waar jullie allebei staan. Hij zegt lang niets, en vraagt dan heel beleefd of je morgen met hem door de wijk wilt lopen, omdat jij blijkbaar weet welke deur welke is."],
   [("Als je morgen met hem meeloopt,", "Loop met de dokter mee"),
    ("Als je eerst met je telling naar meneer Tench gaat,", "Breng verslag uit aan Tench")],
   fact="Op de avond van 3 september onderzocht Snow water uit de pomp in Broad Street en vond zo weinig vervuiling dat hij aarzelde om een conclusie te trekken. In de twee dagen daarna zag hij het wisselen, met bij nauwkeurig kijken ‘kleine witte, vlokkige deeltjes’.")

nl(38, "Voorjaar 1855 · De sleuf bij nummer 40", "Broad St nr. 40. Sleuf: open. Metselwerk: rot.",
   ["Meneer York maakt de grond voor nummer 40 open en jij houdt de baak terwijl hij waterpast. Onder de stoep zit de beerput, en iets verderop de bakstenen wand van de put. De stenen ertussen zijn zacht als cake. Je krabt met je duim aan de specie en die laat los als natte suiker, en daarachter is het donker van de put.",
    "Meneer York trekt zijn meetlint van de zijkant van de huisafvoer, naast de beerput, naar de buitenkant van het metselwerk van de put. Dan slaakt de wand van de sleuf een zucht, en een schep vol oud Londen glijdt om je knieën."],
   [("Als je het lint tegen de steen houdt en het afleest,", "Houd het lint vast"),
    ("Als je eruit klautert voordat de wand instort,", "Klim eruit")],
   moment={"line": "De wand van de sleuf beweegt. Het lint zit in je hand.", "head": "Lees het af of ren",
           "sub": "Wacht je, dan beslist de grond voor je.", "defaultLabel": "DE GROND BESLIST", "timeout": "De sleuf stort in…"},
   fact="De landmeter die in 1855 de grond bij Broad Street nr. 40 openmaakte, vond het metselwerk van de beerput vergaan, en de beerput op minder dan een meter van de pompput, met ‘voortdurende doorsijpeling’ van het een naar het ander.")

nl(39, "Een einde", "Later. Zwengel: er weer op. Oordeel: lucht.",
   ["Je loopt weg van de sleuf, de commissie en het vragenboek van de hulppredikant. Een commissie van de Gezondheidsraad doet een eigen wetenschappelijk onderzoek en overweegt het idee van de dokter over het water. ‘Na zorgvuldig onderzoek,’ schrijft ze, ‘zien wij geen reden om deze opvatting over te nemen.’",
    "Op een dag, als je de hoek passeert, zie je dat de zwengel weer op de pomp zit. Toen het gevaar voorbij leek, heeft de parochie hem teruggezet. Vrouwen staan weer in de rij met kannen, want het is nog steeds het beste water van de parochie, en niemand wil de eerste zijn die iets anders zegt.",
    "~ Je blijft daar lang staan. Dan koop je een glas sherbet, omdat het makkelijker is om met z’n allen ongelijk te hebben dan in je eentje gelijk."],
   ending={"title": "Weer op zijn pen", "epilogue": "De zwengel ging er weer op, en ieders mening ook.",
           "hint": "Het bewijs zat onder de stoep. Iemand moest het opmeten."},
   fact="Toen de uitbraak was gezakt, werd de zwengel teruggeplaatst. De Commissie voor Wetenschappelijk Onderzoek van de Gezondheidsraad wees Snows verklaring af: ‘Na zorgvuldig onderzoek zien wij geen reden om deze opvatting over te nemen.’")

nl(40, "Een einde", "Afstand: 2 voet 8 duim. Hulppredikant: overtuigd.",
   ["Je houdt het lint tegen de steen terwijl de sleuf om je knieën glijdt, leest het af, en meneer York schrijft het op. Twee voet acht duim, van afvoer tot put, door steen zo zacht als cake. Een ziek baby’tje, de emmer van een moeder, een lekkende muur, en het beste water van de parochie.",
    "Meneer Whitehead staat lang aan de rand van de sleuf. Dan zegt hij dat hij wilde bewijzen dat de dokter het mis had, en nu heeft bewezen dat hij gelijk had: langzaam, en, mag hij erbij zeggen, met tegenzin.",
    "~ De Gezondheidsraad zal nog steeds zeggen dat het de lucht was. De dokter zei ooit tegen de hulppredikant dat ze misschien niet zouden meemaken dat grote cholera-uitbraken tot het verleden behoorden, en dat zijn naam dan misschien vergeten zou zijn. Dat was hij niet."],
   ending={"title": "Twee voet acht duim", "epilogue": "Je mat de afstand tussen een verhaal en de waarheid.",
           "hint": "Loop met de hulppredikant mee, en ga dan de grond in."},
   fact="Whitehead concludeerde, in zijn eigen woorden ‘langzaam en, mag ik erbij zeggen, met tegenzin’, dat het pompwater met de uitbraak te maken had. Later noemde hij Snow een even grote weldoener van de mensheid als er die eeuw was opgestaan.")

nl(41, "Een einde", "Emmer: dagelijks. Dunmores: gezond. Baan: kwijt.",
   ["Je haalt elke druppel die de Dunmores drinken uit Dans put, twee keer per dag, de hele week. Mevrouw Dunmore zegt dat het naar ijzer en methodisten smaakt, en drinkt het. Kit helpt je dragen. Op vrijdag raakt de pomp op advies van een dokter zijn zwengel kwijt, en je denkt: mooi, iemand anders had hetzelfde idee.",
    "Je raakt je baan in Greek Street kwijt. Het kantoor wilde uiterlijk woensdag een kaart van elke dode in Soho, en jij was er niet om hem te tekenen. De hoofdopzichter is terecht geïrriteerd.",
    "~ De Dunmores blijven leven, en jij ook. Je wist nooit waarom het brouwerijwater veilig was, alleen dat het zo was. Daar denk je jarenlang aan: hoe dicht je erbij was, met een emmer in elke hand."],
   ending={"title": "De emmer van de brouwer", "epilogue": "Drie mensen veilig, en de reden nooit gevonden.",
           "hint": "Je wist dat het veilig was. Zoek uit waarom."})

nl(42, "Een einde", "Gezondheidsraad. Kaart: ontvangen. Oordeel: nee.",
   ["Je stuurt je kaart naar de Gezondheidsraad, die voor precies dit soort dingen een commissie heeft, met een zorgvuldige brief. Er komt een zorgvuldige brief terug, met dank. Je kaart, staat erin, is in overweging genomen.",
    "De commissie doet een eigen onderzoek. Ze bestudeert de huizen, de lucht, de afvoeren en het idee van de dokter over het water. ‘Na zorgvuldig onderzoek,’ schrijft ze, ‘zien wij geen reden om deze opvatting over te nemen.’ Je kaart blijft in hun archief, in heel goed gezelschap.",
    "~ De stille dokter sterft in 1858, voordat het grootste deel van Londen zijn kant op komt. Jij ziet het ook niet meer. Je bent naar het noorden gegaan om spoorwegen te tekenen, waar mensen alleen over geld ruziën."],
   ending={"title": "De commissie", "epilogue": "De goede kaart, gestuurd naar wie het zekerst wist dat hij fout was.",
           "hint": "Breng hem naar de mensen die de zwengel eraf kunnen halen."},
   fact="De Commissie voor Wetenschappelijk Onderzoek van de Gezondheidsraad wees Snows watertheorie in 1855 af; het officiële standpunt bleef daarna nog jaren de kwade lucht.")

nl(43, "Een einde", "Kruiwagen: geladen. Croydon: zuid. Straat: driekwart weg.",
   ["Je helpt mevrouw Dunmore haar beddengoed, haar klok en haar kanarie op een geleende kruiwagen te stapelen, en duwt het hele zaakje naar Croydon, waar haar zus een tuin heeft en veel te zeggen over Londen. Kit slaapt in een hangmat tussen twee appelbomen en wordt bruin.",
    "Niemand in huis wordt ziek. Achter je loopt Broad Street leeg: in minder dan een week vertrekken drie op de vier mensen uit de ergste straten, net als jij.",
    "~ Als je in oktober terugkomt, heeft de pomp geen zwengel, staan er honderd nieuwe kamers leeg, en heeft iedereen een theorie. Jij hebt een zonnebrand en een kanarie. Je was veilig. Je was bijna nergens."],
   ending={"title": "Driekwart", "epilogue": "Je deed wat drie op de vier deden, en je bleef leven.",
           "hint": "Vertrekken redt jou. Blijven redt misschien de straat."})

nl(44, "Een einde", "Riool: betreden. Lamp: gevallen. Kaart: nat.",
   ["Met een lamp en een rioolspoeler die Bert heet klim je in Marshall Street een put in, om met eigen ogen te zien dat de riolen schoon zijn. Dat zijn ze, min of meer: baksteen, water, ratten met meningen. Je hebt het zo druk met het bewijzen dat je onder Regent Street een verkeerde afslag neemt, de lamp laat vallen en zes uur in het donker zit, terwijl Bert zingt om de moed erin te houden.",
    "Als ze je eruit takelen, bij een rooster vlak bij Piccadilly, is het dinsdag en is je boekje pap. De riolen waren onschuldig. Je hebt het met je eigen laarzen bewezen.",
    "~ Ondertussen stond het antwoord boven in het daglicht op een straathoek, met een zwengel eraan, en jij liep er recht onderdoor."],
   ending={"title": "Onder Soho", "epilogue": "Je bewees dat de riolen schoon waren, en verloor er de week mee.",
           "hint": "De oorzaak zat niet onder de straat. Hij stond erop."})

nl(45, "Een einde", "Sherbet: brouwerijwater. Klanten: in leven.",
   ["Je helpt de uitbaatster van het koffiehuis opnieuw te beginnen. Brouwerijwater, gehaald in Dans vaten, met een lepeltje poeder: Brouwerssherbet, een penny per glas. Het smaakt licht naar ijzer en is lang niet zo lekker, en het vliegt de toonbank over, want de klanten van het koffiehuis gaan niet meer dood, en dat valt de straat op.",
    "In oktober ben je haar compagnon. Met Kerstmis is er een tweede zaak. Niemand vraagt ooit waarom jullie sherbet veilig is, en jij weet niet goed hoe je het moet uitleggen, dus zet je de geschilderde leeuw van de brouwerij op het etiket en zeg je dat het door het ijzer komt.",
    "~ De stille dokter komt één keer binnen, leest lang het etiket, en glimlacht naar je alsof je hem een geheim hebt verteld."],
   ending={"title": "De sherbetman", "epilogue": "Je verkocht het goede water en zei nooit waarom.",
           "hint": "Een koffiehuis is een goede plek om een antwoord te verkopen. Het parochiehuis is beter."})
