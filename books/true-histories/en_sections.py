# Book IX · The Sweetest Water (EN). Internal ids; page numbers ('nr') are shuffled later.
# Every date, number and documented action of a real person here is sourced in book9/RESEARCH.md.

S = {}

def sec(i, chapter, scene, tag, text, choices=None, ending=None, moment=None, fact=None):
    d = {"chapter": chapter, "scene": scene, "tag": tag, "text": text}
    if choices: d["choices"] = [dict(text=c[0], short=c[1], to=c[2], **(c[3] if len(c) > 3 else {})) for c in choices]
    if ending: d["ending"] = ending
    if moment: d["moment"] = moment
    if fact: d["fact"] = {"t": fact[0], "src": fact[1]}
    S[i] = d

SNOW = "John Snow, On the Mode of Communication of Cholera, 2nd ed. (1855)"

sec(1, "Thursday 31 August · Broad Street", "pump",
    "Soho, 1854. Heat: thick. Pump: queued.",
    ["London has not had a breath of wind for a week, and Soho cooks in it. At the corner of Broad Street and Cambridge Street stands the parish pump, black iron, with a queue of jugs as long as a wedding. Everybody says it is the best water in the parish: cold as a cellar, faintly sweet. The shops round about sell it by the glass, with a spoon of powder to make it fizz, and call it sherbet.",
     "You have been in London three weeks, a junior draughtsman at the Sewers office in Greek Street, lodging on the top floor of Mrs Dunmore’s house in Cambridge Street. Her daughter Kit, nine, is in the queue with two jugs. Across the street Dan Mulvey, drayman at the Lion Brewery, waves a tankard at you like a flag. And a carter is filling a great stone bottle, “for the old lady up at Hampstead, who won’t drink any other.”"],
    choices=[("If you take your turn at the pump, like the rest of Soho,", "Drink at the pump", 2),
             ("If you cross the street for Dan’s pint instead,", "Take Dan’s pint", 3),
             ("If you go up to your drawing board; Greek Street opens at seven,", "Go up and work", 4, {"looks": "safe"})],
    fact=("Water from the Broad Street pump was so well liked that shops nearby sold it as ‘sherbet’, with a little effervescing powder stirred in.", SNOW))

sec(2, "Thursday Night · Cold and Sweet", "nightcry",
    "Cup: tin. Water: perfect. Clock: two.",
    ["You drink two cups straight down. It really is the best water you have ever tasted, so cold it makes your teeth ache, and you carry Kit’s jugs up three flights as a thank-you to the pump. The whole house drinks it with supper. The heat sits on the roofs like a hen.",
     "At two in the morning the house wakes up all at once. Doors. Feet on the stairs. Somebody below is calling for a doctor in a voice you have never heard a grown man use. Through the open window the whole of Broad Street seems to be lighting candles, one window after another, like a street that has just remembered something terrible.",
     "~ You feel perfectly well. Later, that seems the strangest part."],
    choices=[("If you pull on your boots and go down to help,", "Go down and help", 5),
             ("If you bolt your door and wait for daylight,", "Bolt the door", 6, {"looks": "safe"})])

sec(3, "Thursday Night · The Lion Brewery", "brewery",
    "Lion Brewery. Allowance: daily. Water: none.",
    ["Dan pours you a pint of porter in the brewery gateway, under the painted lion over the gate. The brewery men get an allowance of beer every day, free, and Dan considers water a thing for washing horses and Methodists. “We’ve a well of our own, deep as a church,” he says, “but I’ve never drunk out of it and never will.” More than seventy men work here. You have never seen a healthier-looking lot.",
     "You go to bed pleasantly heavy, and sleep through the first half of the worst night Soho will ever have. At two you half wake to doors and running feet and somebody shouting for a doctor. You tell yourself it is a fire somewhere, and that fires are not your department."],
    choices=[("If you get up and go down to see,", "Go down and see", 5),
             ("If you roll over; you are due in Greek Street at seven,", "Sleep till morning", 7)],
    fact=("The Lion Brewery in Broad Street had more than seventy workmen. They were given malt liquor every day, the brewery had its own well, and the proprietor believed they never drank the pump water. None of them had a severe attack.", SNOW))

sec(4, "Thursday Night · The Drawing Board", "attic",
    "Top floor. Lamp: lit. Sheet: Soho, 1:1056.",
    ["You light the lamp and pin up tomorrow’s work: the sewers of Soho on the big Ordnance sheet, five feet to the mile, every grating and gully in red. You have not had a drop since the afternoon’s tea, and are too busy to fetch any. Pinned beside it is an old parish plan, brown as toast, with a blank field to the west lettered in a careful old hand.",
     "The words are worth a lamp. PEST FIELD: the ground where the parish buried its plague dead, the best part of two hundred years ago. Last winter the Sewers office dug new drains not far from it. People in Soho talk about that, in the way people talk about ghosts.",
     "~ At two in the morning the house wakes up below you: doors, feet, a man calling for a doctor."],
    choices=[("If you put down your pen and go down,", "Go down", 5),
             ("If you finish the sheet; somebody else will fetch the doctor,", "Keep drawing", 7)])

sec(5, "Friday 1 September · Two in the Morning", "nightcry",
    "Ground floor. Candles: everywhere. Mr Orme: worse.",
    ["Mr Orme the tailor, who has the back room, is curled on his bed like a fist. He was cutting cloth at supper. Now his face has gone the colour of the candle and his hands are cramping, and he keeps asking for water, water, as if nobody has ever given him any. Mrs Dunmore is on the stairs in her nightgown giving orders to nobody in particular.",
     "Kit is already at the street door with the big jug, barefoot, ready to run to the pump. It is twenty steps away. It is the best water in the parish. Behind you Mr Orme says “Please” in a voice like paper."],
    choices=[("If you take the jug and get water from Dan’s brewery well instead,", "Fetch brewery water", 8),
             ("If you let Kit run to the pump; it is twenty steps,", "Let Kit go", 9)],
    moment={"line": "Kit has the door open. The jug is in her hands.", "seconds": 8, "default": 9,
            "head": "Decide before she runs", "sub": "Wait, and she goes where everybody goes.",
            "defaultLabel": "KIT’S CHOICE", "timeout": "Kit runs for the pump…"})

sec(6, "An ending", "attic",
    "Door: bolted. Week: missed.",
    ["You bolt the door and lie on top of the blanket and listen to Broad Street for the rest of the night. By Friday evening the noise is inside you. The water you drank so gladly on Thursday has been at work all day.",
     "They break the door in on Saturday. A cart takes you to the Middlesex Hospital, where the wards have been filling with Soho since Friday noon, and a nurse you never see properly spoons brandy and water into you for four days.",
     "~ You live, which is more than half the ward can say. When you come out, the pump has lost its handle, the street has lost a third of its faces, and the most important week of your century has happened entirely without you."],
    ending={"no": "", "title": "Behind a Bolted Door", "kind": "bad",
            "epilogue": "You kept the door shut. The water was already inside.",
            "hint": "The danger was not in the street. It was in the cup."})

sec(7, "Friday 1 September · Greek Street", "sewersoffice",
    "Sewers office. Order: urgent. Deadline: Wednesday.",
    ["The drawing office in Greek Street smells of ink and worry. By eight o’clock the whole of London knows that something has happened in the streets round Golden Square, and by Monday half of it has decided why. The Sewers office dug drains near the old Pest Field last winter, people say, and let the plague out of the ground.",
     "Mr Tench, senior clerk of works, puts a written order on your board as if it might bite. The Commission wants a map by Wednesday: every death plotted, every grating, every drain, so that anybody can see the sewers are not to blame. “Facts,” says Mr Tench. “Facts are our friends.” He says it like a man who has met very few of them."],
    choices=[("If you start at the old Pest Field, where the newspapers are looking,", "Start at the Pest Field", 10),
             ("If you start at Broad Street, where the dead are,", "Start at Broad Street", 11)],
    fact=("Within six days of the start of the outbreak, the worst-hit streets had been abandoned by more than three-quarters of their inhabitants.", SNOW))

sec(8, "Friday 1 September · Dawn", "brewery",
    "Brewery yard. Well: deep. Water: tastes of iron.",
    ["Dan, roused from his bed in the brewery loft, lowers a bucket into a well so deep you hear it land a long time later. The water tastes of iron and old stone. Mr Orme drinks it, and asks for more, and dies a little after sunrise anyway, with Kit asleep on the stairs outside his door. Whatever took him, he had it before you ever got there.",
     "Mrs Dunmore says brewery water is not fit for a Christian and she will fetch from the pump like a decent woman, thank you. Then she looks out of the window at the carts in Broad Street and goes very quiet. By breakfast she is talking about her sister in Croydon, who has a garden and no neighbours to speak of."],
    choices=[("If you go to the office; you are late already,", "Go to the office", 7),
             ("If you stay, and fetch every drop the Dunmores drink from Dan’s well yourself,", "Fetch their water yourself", 41),
             ("If you help Mrs Dunmore pack for Croydon,", "Help them leave", 43, {"looks": "safe"})])

sec(9, "Saturday 2 September · The Second Floor", "nightcry",
    "Second floor. Jug: empty. Mrs Dunmore: not well.",
    ["Kit came back from the pump with the big jug brimming, and Mr Orme drank, and Mrs Dunmore drank too, standing at the sink in the heat, a whole cup, because there is nothing like it on a night like that. Mr Orme dies at sunrise. On Saturday afternoon Mrs Dunmore sits down on the second-floor landing and cannot get up again.",
     "Broad Street has emptied like a theatre after a fire. Half the shutters are up. The doctors are run off their feet, and a cab driver tells you the Middlesex Hospital has been taking people from Soho since Friday noon, as many as it can find beds for. Kit holds her mother’s hand and looks at you as if you were a grown-up."],
    choices=[("If you get a cab and take her to the Middlesex Hospital,", "Take her to hospital", 17),
             ("If you nurse her here; there is plenty of good water in the jug,", "Nurse her at home", 18)])

sec(10, "Friday 1 September · The Pest Field", "pestfield",
    "Marshall St. Old Pest Field. Deaths: three.",
    ["The old Pest Field is houses now, and a workhouse wall, and a lot of washing. You walk its edge with your chain and your book, plotting every death you can find inside the line on the old plan. It does not take long. Inside the field you find three. Two streets east, toward Broad Street, they are carrying people out of every second house.",
     "A thin young man from a penny paper has been following you, pencil ready. He is Mr Prosser, and he would very much like a drawing: the Pest Field, the new drain, an arrow from one to the other. “Our readers want to understand,” he says, and offers you a guinea, which is more than the Commission pays you in a week."],
    choices=[("If you sell him the drawing he wants,", "Sell him the arrow", 14),
             ("If you follow the carts east, toward Broad Street,", "Follow the carts", 11)],
    fact=("Many people first blamed new sewer works near an old plague burial ground. Presenting its engineer’s report, the chairman of the Commission of Sewers said there had been only three deaths inside the old field, and that the disease was ‘totally unconnected with the plague field’.", "The Times, 27 September 1854: special court of the Metropolitan Commission of Sewers"))

sec(11, "Saturday 2 September · Broad Street", "emptystreet",
    "Broad St. Shutters: up. Carts: busy.",
    ["By Saturday Broad Street looks like a street in a dream about a street. Shutters up. Doors open. Straw down in front of houses where somebody is ill, so the carts will not wake them. The people who could leave have left, with their bedding on barrows; the people still here are the ones who could not. And in the middle of it the pump stands at its corner, handle up, black and patient, and somebody is filling a jug.",
     "Your order says every death. You open your notebook at the first door. Further down, a young clergyman with a basket is going into a house he has clearly been into already today, and will clearly go into again."],
    choices=[("If you go door to door and count, as ordered,", "Count every door", 15),
             ("If you go after the clergyman and ask how you can help,", "Help the clergyman", 12)])

sec(12, "Saturday 2 September · St Luke’s, Berwick Street", "stlukes",
    "St Luke’s. Curate: tired. Lamp: needed.",
    ["The clergyman is the curate of St Luke’s, Mr Whitehead, not yet thirty and with a face that has not slept since Thursday. He does not ask who you are. He gives you his lamp and takes you up a dark stair to a room where a mother and two children lie side by side, and sits with them as if he had all the time in the world, which he has not.",
     "Afterwards, on the church steps, he tells you what surprises him most. He had always read that a great pestilence turns people wild. He has seen none of it. People are nursing their neighbours and fetching each other water and dying politely. As to the cause, he has no reason to doubt what every doctor says: something in the air of these streets. He says it with complete conviction, and goes back up the stair."],
    choices=[("If you stay with Mr Whitehead on his rounds,", "Stay with the curate", 16),
             ("If you go back to your notebook and count the doors,", "Go back to counting", 15)],
    fact=("Henry Whitehead, curate of St Luke’s, Berwick Street, spent the outbreak visiting the sick. In a pamphlet that autumn he wrote, ‘Panic there was none’, and that ‘the people stood by one another’. He blamed an atmosphere ‘favourable to the production of a most formidable plague’, made worse by filth and overcrowding.", "Henry Whitehead, The Cholera in Berwick Street (1854)"))

sec(13, "Tuesday 5 September · Somerset House", "registry",
    "General Register Office. List: week ending 2 Sept.",
    ["The quiet doctor has written to the General Register Office for the list of deaths in the week ending the second of September, and asks if you will walk with him to Somerset House to fetch it, since you know the streets by number now. It is a long page in a clerk’s copperplate: name, age, address, cause. Eighty-three of them died in the last three days of that week, in the three districts around the pump.",
     "He reads it standing up, in the corridor, and every few lines he stops and looks at you, because you have been in these houses. You know which ones fetched from Broad Street. You know which ones fetched from somewhere else, and who did not fetch at all."],
    choices=[("If you go with him on Wednesday to the coffee shop by the pump,", "Go to the coffee shop", 23),
             ("If you spend Wednesday going up to Hampstead after the carter,", "Go up to Hampstead", 25)],
    fact=("Snow obtained from the General Register Office the list of cholera deaths for the week ending 2 September, and examined the 83 deaths registered in the last three days of that week.", SNOW))

sec(14, "An ending", "pestfield",
    "Arrow: sold. Guinea: spent. Field: innocent.",
    ["Mr Prosser’s readers get their arrow on Monday: the Pest Field, the new drain, and a black line from one to the other, very bold. It is a great success. People come from the other side of London to stand at the old field and sniff.",
     "Three weeks later the Commission of Sewers hears its engineer’s report. The sewers are clean, says the chairman, and the disease was ‘totally unconnected with the plague field’, where there had been three deaths in all. Mr Tench reads it aloud in the drawing office with your penny-paper arrow pinned beside him, and then he reads you your notice.",
     "~ You draw maps for Mr Prosser after that. They are very popular, and not one of them is true."],
    ending={"no": "", "title": "The Pest Field", "kind": "strange",
            "epilogue": "A bold arrow, a good guinea, and the wrong ghost.",
            "hint": "Count the dead before you draw the arrow."})

sec(15, "Saturday 2 – Sunday 3 September · Door to Door", "emptystreet",
    "Notebook: forty pages. Dots: crowding.",
    ["You go door to door with your notebook, as ordered, and put a small black mark on the sheet for every death, at the house where it happened. Nobody refuses you. People want somebody to write it down. By Sunday night your sheet looks as if somebody has spilled ink at the corner of Broad Street and Cambridge Street and let it run.",
     "The marks are thickest at the pump and thin out as you walk away from it, street by street, like ripples. You notice that, and do not know what to do with it. On Sunday evening, at the pump itself, there is a quiet man in a dark coat holding a glass bottle of its water up to the last of the light."],
    choices=[("If you go and ask what he is looking for,", "Ask the man", 37),
             ("If you take your sheet to Mr Tench first thing Monday,", "Report to Mr Tench", 20)],
    fact=("Snow counted 143 fatal attacks of cholera in the area on 1 September and 116 on 2 September.", SNOW))

sec(16, "Sunday 3 – Wednesday 6 September · The Curate’s Round", "stlukes",
    "Rounds: four a day. Sleep: little.",
    ["You carry the curate’s basket for four days. Broth, clean linen, a prayer book, the lamp. Mr Whitehead knows every family by name and every stair by its broken step. Some houses he visits four times in a day. One evening, at No. 40 Broad Street, a young policeman’s wife opens the door with red eyes and a baby’s little cap still in her hand, and Mr Whitehead goes in alone.",
     "He is certain it is the air. He is also, you realise, honest enough to notice things that do not fit. Why so many in this house, and none in that? Why the brewery men untouched? He turns these over on the church steps at night like stones in a pocket, and puts them away again. Then on Wednesday a quiet doctor stops him in the street and asks him, very politely, about the water."],
    choices=[("If you stay with the curate to the end of the week,", "Stay to the end", 21),
             ("If you go after the doctor and his questions,", "Follow the doctor", 37)])

sec(17, "An ending", "hospital",
    "Middlesex Hospital. Beds: full. Orderlies: wanted.",
    ["The cab takes you north to the Middlesex Hospital, where the cholera wards have been filling with Soho since Friday afternoon. They find Mrs Dunmore a bed. They do not find you a chair, but they do find you a bucket, an apron and a great deal to do, and you stay.",
     "For eight days you carry, lift, fetch and fold. You get very good at it. You hear the same two words, Broad Street, from every bed, and never once think to ask why. Mrs Dunmore lives. Kit sleeps in the porter’s lodge and is fed by everybody.",
     "~ On the ninth day you go back to Greek Street. Your map was due a week ago. Somebody else has drawn it."],
    ending={"no": "", "title": "The Middlesex", "kind": "strange",
            "epilogue": "Eight days of good work, and no time to wonder why.",
            "hint": "A whole ward said Broad Street. Somebody had to ask why."})

sec(18, "An ending", "nightcry",
    "Jug: refilled. Cup: shared.",
    ["You nurse her yourself, which is brave and kind, and you give her what every nurse in London gives: plenty of water, as cold as you can get it, from the best pump in the parish. In the heat of the landing you drink some too.",
     "By Monday the cart is taking you both to the Middlesex. Mrs Dunmore comes home in October, thin as a rake and furious about the state of her curtains. You come home in November.",
     "~ You will remember almost nothing of the first week of September. Only the taste of the water: very cold, and very slightly sweet."],
    ending={"no": "", "title": "The Sweetest Water", "kind": "bad",
            "epilogue": "The kindest thing you knew was the worst thing you could do.",
            "hint": "Before you give a cup, ask where it was filled."})

sec(19, "Monday 4 September · Where Did They Get Their Water?", "emptystreet",
    "Notebook: shared. Question: one.",
    ["The doctor’s name is Snow. He lives in Sackville Street, five minutes away, and Mrs Dunmore says he is the man who gave the Queen chloroform when Prince Leopold was born, last year. He has one question, and he asks it at every door, gently, as if it were the most ordinary thing in the world. Not who died, or when, or whether the drains smell. Where did they get their water?",
     "He has a theory, he says, which most of his colleagues find either unpleasant or ridiculous: that this disease goes from person to person by what they swallow, not what they breathe. He is not interested in theories today. He is interested in houses where people should have died and did not."],
    choices=[("If you take him to the places where people stayed well,", "Where they stayed well", 22),
             ("If you take him to the places where they died together,", "Where they died together", 24)])

sec(20, "Monday 4 September · Mr Tench’s Opinion", "sewersoffice",
    "Greek St. Sheet: spotted. Mr Tench: certain.",
    ["Mr Tench pins your sheet to the wall and looks at it for a long time. The spots lie in a great blot around the pump. He does not mention the pump. “Filth,” he says at last. “Old houses, low people, no drains, overcrowding. Bad air rising from the houses themselves. Our sewers are clean, and this proves it. Draw it that way and we are all home for supper.”",
     "He is half right, which is the worst kind of right. The sewers are clean; the Commission’s engineer has been down and seen. But his finger, tapping the wall, keeps landing on the same black corner, and he keeps not noticing."],
    choices=[("If you draw it his way: filthy houses, bad air, clean sewers,", "Draw it his way", 27),
             ("If you draw his map for him, and then your own,", "Draw two maps", 28),
             ("If you offer to go down the sewers yourself, to prove them clean,", "Go down the sewer", 44)])

sec(21, "An ending", "stlukes",
    "Week: over. Basket: empty. Curate: unconvinced.",
    ["You stay with Mr Whitehead to the end. On Friday the pump in Broad Street loses its handle, on the doctor’s advice, and the deaths, which were already falling, fall further. The curate is not persuaded. People left, he says, and the air changed; you may as well thank the weather.",
     "You go back to drawing drains, and the curate goes back to his parish. You think about him often. He was the kindest man you ever met, and he was wrong about the one thing that mattered, and he was the kind of man who might, given long enough, find that out for himself.",
     "~ He did. But that is another page, and you never turned to it."],
    ending={"no": "", "title": "The Curate’s Round", "kind": "silver",
            "epilogue": "Four days of kindness. The answer was two streets away.",
            "hint": "The curate notices things that don’t fit. Walk with him when he does."})

sec(22, "Tuesday 5 September · Poland Street and the Brewery", "workhouse",
    "Workhouse: 535 souls. Dead: five. Pump: their own.",
    ["The St James’s workhouse in Poland Street is a few minutes from the pump, surrounded by the dying, and holds five hundred and thirty-five of the poorest people in the parish, packed in as close as people can be packed. By the rules of every doctor in London it should be a charnel house. The master shows you the register. Five have died.",
     "The workhouse has its own pump-well, he says, in the yard. They have never once sent out to Broad Street. Across the road at the Lion Brewery, Mr Huggins, the proprietor, tells the doctor the same story in other words: not one of his men has had it badly. They have their beer and their own deep well, and he does not believe they have tasted the street pump in their lives."],
    choices=[("If you spend Wednesday going up to Hampstead after the carter,", "Go up to Hampstead", 25),
             ("If you go with the doctor to Somerset House for the list of the dead,", "Go to Somerset House", 13)],
    fact=("Of 535 inmates of the Poland Street workhouse, only five died of cholera. The workhouse had its own pump-well and never sent to Broad Street for water.", SNOW))

sec(23, "Wednesday 6 September · The Coffee Shop", "coffeeshop",
    "Coffee shop. Sherbet: off. Customers: missing.",
    ["The coffee shop by the pump serves working men their dinners, and serves the pump water with them, at no charge, because it is the best in the parish. The keeper is a stout woman with her sleeves rolled to the shoulder. She has stopped serving the water this week, and could not tell you why, except that she has a feeling.",
     "The doctor asks her how many of her customers she knows of who have died. She counts on her fingers, and has to start again on the second hand. Nine. Nine men who sat at these tables last week and drank from these glasses. On the shelf behind her, the sherbet powder stands in its tin, unopened."],
    choices=[("If you go with the doctor to the Guardians on Thursday,", "Go to the Guardians", 26),
             ("If you stay and help her start over: brewery water, sold as sherbet,", "Start a sherbet trade", 45)],
    fact=("On 6 September the keeper of a coffee shop near the pump, which served pump water with dinners, told Snow she already knew of nine of her customers who had died.", SNOW))

sec(24, "Tuesday 5 September · No. 37 Broad Street", "capfactory",
    "Cap works. Tubs: two. Hands: missing.",
    ["At No. 37 they make percussion caps, the little copper thimbles that fire a gun. Two hundred people work here, and two tubs of water stand by the door, kept full from the pump in the street for anybody who is thirsty, which in this heat is everybody. The tubs are still full. Nobody is drinking.",
     "The foreman reads you the names of the ones who went home ill and did not come back. Sixteen men. Two women. They died in their own homes, which is why nobody at first counted them together. The doctor writes the number down, and then the word tubs, and underlines it."],
    choices=[("If you take him next door, to the coffee shop by the pump,", "Go to the coffee shop", 23),
             ("If you go up to Hampstead after the carter you saw on Thursday,", "Go up to Hampstead", 25)],
    fact=("At the percussion-cap works at No. 37 Broad Street, two tubs were kept full of pump water for the workers. Eighteen of the workpeople, sixteen men and two women, died of cholera at their own homes.", SNOW))

sec(25, "Wednesday 6 September · West End, Hampstead", "hampstead",
    "Hampstead. Air: clean. Bottle: delivered daily.",
    ["The carter goes up to Hampstead every day, as he always has, and takes you for twopence. Hampstead is high and green and fresh, exactly the sort of place every doctor in London would send you to escape bad air. At a white house in West End he stops, out of habit, with the big stone bottle of Broad Street water, and then remembers, and does not get down.",
     "The old lady who lived here had not been to Broad Street in months. She preferred its water, that was all, and had it sent up every day. She drank it on Thursday the thirty-first and again on Friday, and died on Saturday. Her niece came to visit, drank it too, went home to Islington, which is high and healthy, and died there."],
    choices=[("If you hurry back down to tell the doctor before Thursday,", "Hurry back down", 26),
             ("If you stay up here in the clean air until it is over,", "Stay in Hampstead", 29, {"looks": "safe"})],
    fact=("A widow living at West End, Hampstead, had not been to Broad Street for months, but had its water brought up by cart every day because she preferred it. She drank it on 31 August and 1 September and died on 2 September. Her niece, who also drank it, died at home in Islington.", SNOW))

sec(26, "Thursday 7 September · The Guardians", "vestry",
    "Vestry. Board of Guardians. Evening.",
    ["On Thursday evening the Board of Guardians of St James’s parish meets by candlelight, and the quiet doctor goes in with his list and his notebook and asks them to take the handle off the Broad Street pump. You wait in the corridor with your sheet rolled under your arm. Through the door you hear chairs creak, and voices go up, and come down again.",
     "The door opens. A Guardian with a gold watch-chain looks along the corridor. “Is there a man here from the Sewers office? We are told the sewers are to blame. Or the plague pit. Or the air.” Everybody on the bench looks at you, and you feel the sheet under your arm, every black mark on it."],
    choices=[("If you step forward and tell them what your sheet shows,", "Speak up", 30),
             ("If you keep your eyes on your boots; it is not your place,", "Say nothing", 31),
             ("If you push past him and shout for the handle to come off,", "Shout it", 32)],
    moment={"line": "The Guardian is waiting. The whole corridor is waiting.", "seconds": 10, "default": 31,
            "head": "Answer before he shuts the door", "sub": "Wait, and the door closes without you.",
            "defaultLabel": "THE DOOR CLOSES", "timeout": "The door is closing…"},
    fact=("Snow put his evidence before the Board of Guardians of St James’s parish on the evening of Thursday 7 September 1854. The handle of the pump was removed the following day.", SNOW))

sec(27, "An ending", "sewersoffice",
    "Map: official. Thanks: warm. Pump: working.",
    ["You draw it his way, and it is a beautiful piece of work: the old houses shaded by overcrowding, the bad air rising from them in fine dotted lines, the sewers in clean, confident red. The Commission likes it so much that it hangs beside the engineer’s report. The disease, says the chairman, was caused by ‘the filthy and undrained state of the houses’.",
     "Your map is framed in the drawing office, where it hangs for years.",
     "~ It is accurate in every line but one, and that line is the only one that matters. Nobody ever draws an arrow to the pump."],
    ending={"no": "", "title": "Filthy and Undrained", "kind": "bad",
            "epilogue": "A beautiful map of the wrong answer.",
            "hint": "Your marks crowd round one corner. Ask what is there."})

sec(28, "Tuesday 5 September · Two Maps", "sewersoffice",
    "Two sheets. One for the wall. One for the truth.",
    ["You draw Mr Tench his map, because he asked and because it is your job: houses, drains, the sewers in clean red, which is true. Then, by lamplight, after the office has gone home, you draw your own. No air, no filth, no opinions. Only the streets, the pumps, every pump in the district, and one small black bar for every death at the house where it happened.",
     "When you have finished you stand back from it, and see what the city will take another generation to agree on. The bars pile up around Broad Street like snow against a door, and thin away toward every other pump. You did not draw a theory. You drew where people died."],
    choices=[("If you take your own map to the Guardians on Thursday,", "Take it to the Guardians", 26),
             ("If you roll it up and lock it in your drawer,", "Lock it away", 33, {"looks": "safe"}),
             ("If you send it to the Board of Health, which has a committee for this,", "Send it to the Board", 42)])

sec(29, "An ending", "hampstead",
    "Hampstead. Air: clean. Soho: elsewhere.",
    ["You stay in Hampstead, where the air is clean and the doctors would approve. You find a room with a widow who keeps bees and a view of the whole of London lying brown and smoky in the valley, like something left on a stove.",
     "From up here you watch the city get on with it. You hear on Saturday that the Broad Street pump has lost its handle. You hear in the spring that the doctors have decided it was the air after all.",
     "~ You think of the old lady in West End, and her bottle, and the clean air she died in. You never quite manage to tell anybody about it."],
    ending={"no": "", "title": "Clean Air", "kind": "strange",
            "epilogue": "The cleanest air in London, and the story stayed up here with you.",
            "hint": "What you learned in Hampstead was needed in Soho."})

sec(30, "Thursday 7 September · What the Sheet Shows", "vestry",
    "Guardians: listening. Sheet: unrolled.",
    ["You step forward and unroll the sheet on the end of their table, between the candles. You tell them what is true. The sewers are clean; the Commission’s own engineer has been down them. In the old Pest Field, which the newspapers blame, you found three deaths. And then you put your finger on the corner of Broad Street and Cambridge Street, where the black marks stand so thick you cannot see the street between them.",
     "Nobody says anything for a moment. The quiet doctor does not look at you; he looks at the map, as if he had been waiting for it. Then the chairman thanks you, in the voice chairmen use, and the door closes, and you are back in the corridor with the rest of the parish, waiting."],
    choices=[("If you are at the pump at first light, to see what they decided,", "Go to the pump at dawn", 34)])

sec(31, "An ending", "vestry",
    "Corridor. Eyes: on boots.",
    ["You keep your eyes on your boots, and the Guardian shuts the door. The meeting goes on for a long time. The doctor goes home with his notebook, and you go home with your sheet.",
     "In the morning the handle is gone from the Broad Street pump. They decided without you. They did not need you at all, it seems, which is a relief and a disappointment in exactly equal parts, and you never decide which part is larger.",
     "~ Years later, when people talk about that map, you say nothing, out of habit."],
    ending={"no": "", "title": "Not My Place", "kind": "strange",
            "epilogue": "History happened in the next room, and you stayed in the corridor.",
            "hint": "When the door opens and somebody asks, it is your place."})

sec(32, "An ending", "vestry",
    "Corridor. Voice: raised. Beadle: summoned.",
    ["You push past him and shout. Take the handle off! It is the pump, it is the water, you have seen it, take it off! It is a perfectly true thing to shout, and you shout it so loudly that two Guardians stand up and the beadle is sent for.",
     "The beadle removes you, with some ceremony, to the street. A reporter who was waiting there writes it all down. The next morning the handle does come off the pump, on the doctor’s quiet evidence. The papers prefer your part.",
     "~ Mr Tench reads the paper, and then reads you your notice. Being right, it turns out, is not the same as being listened to."],
    ending={"no": "", "title": "Out of Order", "kind": "bad",
            "epilogue": "The right words, at the wrong volume.",
            "hint": "A quiet fact on a table outweighs a shout in a corridor."})

sec(33, "An ending", "attic",
    "Drawer: locked. Map: rolled.",
    ["You roll your map up and lock it in your drawer, because it is not what you were asked for, and a junior draughtsman does not hand his betters answers they did not ask for. Mr Tench’s map goes into the Commission’s report. It is very handsome.",
     "On Friday, on the advice of a quiet doctor, the Broad Street pump loses its handle anyway. Next year the doctor publishes a map of his own, and it looks very like yours.",
     "~ You keep yours all your life. Sometimes you unroll it on the kitchen table and look at the black bars piled up at one corner, and think how small a walk it was from the drawer to the vestry."],
    ending={"no": "", "title": "The Map in the Drawer", "kind": "silver",
            "epilogue": "You drew the truth, and then you put it away.",
            "hint": "A map in a drawer has never stopped anything."})

sec(34, "Friday 8 September · First Light", "nohandle",
    "Broad St. Handle: off. Jugs: turned away.",
    ["At first light two men from the parish come to the Broad Street pump with a spanner and a hammer and take the handle off. It is not dramatic. It squeaks. One of them hands it to you to hold while his mate knocks out the pin, and you stand there in the empty street holding the handle of the most famous pump in London, though nobody knows yet that it is.",
     "The first women with jugs come round the corner and stop. They are not pleased. There are other pumps, the parish men tell them, and the women go off toward Marlborough Street grumbling that the water there is not half so nice. The beadle takes the handle and locks it in the vestry chest with a combination lock of three brass wheels.",
     "~ That afternoon, at No. 40, the young policeman whose baby died last week is taken ill."],
    choices=[("If you go home and sleep for the first time in a week,", "Go home and sleep", 35),
             ("If you go and tell the curate, who still thinks it is the air,", "Tell the curate", 36, {"hidden": True, "needs": {"seen": [12]}})],
    fact=("Thomas Lewis, a police constable living at 40 Broad Street, whose baby daughter had died on 2 September, fell ill on 8 September, the very day the pump handle was removed. Whitehead later judged that removing the handle had ‘probably everything to do with preventing a new outbreak’.", "E. Chave, ‘Henry Whitehead and Cholera in Broad Street’, Medical History (1958)"))

sec(35, "An ending", "nohandle",
    "Handle: off. Street: quiet. You: asleep.",
    ["You go home and sleep fourteen hours. When you wake the deaths are falling, as they were already falling, because so many have fled and the worst is past. People will argue for a hundred years about how much the handle did. You know what you saw: a street that had been dying for a week, and a pump that could not give it any more.",
     "In the spring, when they open the ground at No. 40, they find out what the handle really stopped. The young policeman’s illness, on the very day the handle came off, would have gone down the same drain as his daughter’s, into the same leaking cesspool, a yard from the well. The curate, who was so sure it was the air, will write that taking the handle off had probably everything to do with preventing a new outbreak.",
     "~ The handle stays in the vestry chest, three brass wheels, waiting for somebody to decide what to do with a thing that saved a street."],
    ending={"no": "", "title": "The Handle", "kind": "good", "star": True,
            "epilogue": "You held the handle of the pump while they took it away.",
            "hint": "Facts on a table, and the nerve to put them there."})

sec(36, "Spring 1855 · The Curate’s Inquiry", "stlukes",
    "St Luke’s. Committee: sitting. Curate: determined.",
    ["The parish has set up a Cholera Inquiry Committee, and Mr Whitehead is on it, and he has told everybody he means to prove the quiet doctor wrong. He has spent the winter visiting every family again, four and five times over, with a book of questions. You help him in the evenings, because you are curious, and because he lets you.",
     "In the spring he finds something he had passed over: a line in the register about a five-month-old baby girl at No. 40, who fell ill before anybody else, and died on the second of September. Her mother tells him she soaked the napkins in a pail and emptied it into the cesspool at the front of the house. The committee sends for a surveyor to open the ground. The surveyor, a Mr York, needs a chainman who can read a level and does not mind mud."],
    choices=[("If you go down into the trench with Mr York,", "Go into the trench", 38),
             ("If you walk away; you have done enough for this street,", "Walk away", 39)],
    fact=("The parish of St James’s set up a Cholera Inquiry Committee in November 1854. Whitehead, who joined it expecting to disprove Snow, found a five-month-old girl at 40 Broad Street, taken ill on 28 August, just before the outbreak, whose mother had emptied her soiled water into the cesspool at the front of the house. He came to see her as its likely source.", "E. Chave, ‘Henry Whitehead and Cholera in Broad Street’, Medical History (1958)"))

sec(37, "Sunday 3 September · A Bottle to the Light", "pump",
    "Pump. Evening. Bottle: held up.",
    ["The quiet man is a doctor. He has filled a glass bottle at the pump and is turning it against the sunset, slowly, like a jeweller. This evening the water looks clean to him, he says, cleaner than he expected, and he sounds almost disappointed. He will come back tomorrow, and the day after, and look again, because one clean glass proves nothing.",
     "He looks at your notebook. He looks at the black marks crowding round the corner where you are both standing. He says nothing for a long time, and then he asks, very politely, whether you would walk round the district with him tomorrow, since you seem to know which door is which."],
    choices=[("If you walk with him tomorrow,", "Walk with the doctor", 19),
             ("If you take your count to Mr Tench first,", "Report to Mr Tench", 20)],
    fact=("On the evening of 3 September Snow examined water from the Broad Street pump and found so little impurity that he hesitated to draw a conclusion. Over the next two days he saw it vary, with ‘small white, flocculent particles’ visible on close inspection.", SNOW))

sec(38, "Spring 1855 · The Trench at No. 40", "excavation",
    "No. 40 Broad St. Trench: open. Brickwork: rotten.",
    ["Mr York opens the ground in front of No. 40 and you hold the staff while he levels. Under the pavement is the cesspool, and a little further, the brick lining of the well. The bricks between them are soft as cake. You scrape at the mortar with your thumb and it comes away like wet sugar, and behind it is the dark of the well.",
     "Mr York runs his tape from the side of the house drain, beside the cesspool, to the outside of the well’s brickwork. Then the side of the trench gives a sigh, and a shovelful of old London slides down around your knees."],
    choices=[("If you hold the tape to the brick and read it,", "Hold the tape", 40),
             ("If you scramble out before the side comes in,", "Climb out", 39)],
    moment={"line": "The trench side is moving. The tape is in your hand.", "seconds": 8, "default": 39,
            "head": "Read it or run", "sub": "Wait, and the ground decides for you.",
            "defaultLabel": "THE GROUND DECIDES", "timeout": "The trench is falling in…"},
    fact=("The surveyor who opened the ground at 40 Broad Street in 1855 found the brickwork of the cesspool decayed, and the cesspool less than three feet from the pump well, with ‘constant percolation’ from one to the other.", "Surveyor York’s report, in the Report of the Cholera Inquiry Committee, St James’s parish (1855)"))

sec(39, "An ending", "pump",
    "Later. Handle: back on. Verdict: air.",
    ["You walk away from the trench and the committee and the curate’s book of questions, and get on with your life. A committee of the Board of Health makes its own inquiry. It considers the doctor’s idea about the water. ‘After careful inquiry,’ they write, ‘we see no reason to adopt this belief.’",
     "One day, passing the corner, you see that the handle is back on the pump. Once the danger seemed past, the parish put it back. Women are queuing with jugs again, because it is still the best water in the parish, and nobody wants to be the first to say otherwise.",
     "~ You stand at the corner a long time. Then you go and buy a glass of sherbet, because you are thirsty, and because it is easier to be wrong with everybody than right on your own."],
    ending={"no": "", "title": "Back on Its Pin", "kind": "strange",
            "epilogue": "The handle went back on, and so did everybody’s opinion.",
            "hint": "The proof was under the pavement. Somebody had to measure it."},
    fact=("After the outbreak subsided the pump handle was put back. The Board of Health’s Committee for Scientific Inquiries rejected Snow’s explanation: ‘After careful inquiry we see no reason to adopt this belief.’", "E. Chave, Medical History (1958); N. Paneth, American Journal of Public Health (1998)"))

sec(40, "An ending", "excavation",
    "Gap: 2 ft 8 in. Curate: convinced.",
    ["You hold the tape to the brick while the trench slides around your knees, and read it out, and Mr York writes it in his book. Two feet eight inches, from the cesspool to the well, through brick as soft as cake. A baby’s illness, a mother’s pail, a leaking wall, and the best water in the parish.",
     "Mr Whitehead stands at the edge of the trench and is quiet for a long time. Then he says that he set out to prove the doctor wrong, and has proved him right, slowly, and he may add, reluctantly. He says it the way honest men say hard things: once, clearly, and without wriggling.",
     "~ The Board of Health will still say it was the air. The doctor, the curate tells you later, once told him that neither of them might live to see the day his idea was accepted, and that his name might be forgotten when it came. It was not. But that is for later. Tonight you have mud to the knees and a number in a book, and the number is true."],
    ending={"no": "", "title": "Two Feet Eight Inches", "kind": "good", "star": True,
            "epilogue": "You measured the distance between a story and the truth.",
            "hint": "Walk with the curate, and then go down into the ground."},
    fact=("Whitehead concluded, in his own words, ‘slowly and I may add reluctantly’, that the pump water was connected with the outbreak. He later called Snow as great a benefactor to the human race as had appeared in that century.", "E. Chave, Medical History (1958)"))

sec(41, "An ending", "brewery",
    "Bucket: daily. Dunmores: well. Post: lost.",
    ["You fetch every drop the Dunmores drink from Dan’s well, twice a day, all week. Mrs Dunmore says it tastes of iron and of Methodists, and drinks it. Kit helps you carry, and Dan pretends not to see you in his brewery yard, and on Friday the pump loses its handle on a doctor’s advice, and you think: good, somebody else had the same idea.",
     "You lose your post at Greek Street. A map was due on Wednesday and you never drew it. Mr Tench is quite right to be annoyed.",
     "~ The Dunmores live, and so do you. You never knew why the brewery water was safe, only that it was. You think about that for years: how close you came to knowing, with a bucket in each hand."],
    ending={"no": "", "title": "The Brewer’s Bucket", "kind": "silver",
            "epilogue": "Three people kept safe, and the reason never found.",
            "hint": "You knew it was safe. Find out why."})

sec(42, "An ending", "sewersoffice",
    "Board of Health. Map: received. Verdict: no.",
    ["You send your map to the Board of Health, which has a committee for exactly this sort of thing, with a careful letter. A careful letter comes back, thanking you. Your map, it says, has been considered.",
     "The committee makes its own inquiry that winter. They study the outbreak, the houses, the air, the drains and the doctor’s notion about the water. ‘After careful inquiry,’ they write, ‘we see no reason to adopt this belief.’ Your map is in their files. It is in very good company there, and stays in it.",
     "~ The quiet doctor dies in 1858, before most of London comes round to his way of thinking. You are not there to see it either. You have gone to draw railways in the north, where people only argue about money."],
    ending={"no": "", "title": "The Committee", "kind": "bad",
            "epilogue": "The right map, sent to the people most certain it was wrong.",
            "hint": "Take it to the people who can take the handle off."},
    fact=("The Board of Health’s Committee for Scientific Inquiries rejected Snow’s water theory in 1855; the official view stayed with bad air for years afterwards.", "N. Paneth, American Journal of Public Health (1998); E. Chave, Medical History (1958)"))

sec(43, "An ending", "emptystreet",
    "Barrow: loaded. Croydon: south. Street: three quarters gone.",
    ["You help Mrs Dunmore pile her bedding, her clock and her canary onto a borrowed barrow, and push it all the way to Croydon, where her sister has a garden and a great deal to say about London. Kit sleeps in a hammock between two apple trees and gets brown.",
     "Nobody in the house falls ill. Behind you, Broad Street empties: in less than a week, three in every four of the people in its worst streets go the way you went.",
     "~ When you come back in October, the pump has no handle, the street has a hundred new empty rooms, and everybody has a theory. You have a sunburn and a canary. You were safe. You were very nearly nowhere at all."],
    ending={"no": "", "title": "Three Quarters", "kind": "strange",
            "epilogue": "You did what three people in four did, and you lived.",
            "hint": "Leaving saves you. Staying might save the street."})

sec(44, "An ending", "pestfield",
    "Sewer: entered. Lamp: dropped. Map: wet.",
    ["You go down a manhole in Marshall Street with a flusher called Bert and a lamp, to see for yourself that the sewers are clean. They are, more or less: brick, water, rats with opinions. You are so busy proving it that you take a wrong turning under Regent Street, drop the lamp, and spend six hours in the dark with Bert singing to keep his spirits up.",
     "When they haul you out, at a grating near Piccadilly, it is Tuesday and your notebook is pulp. The sewers were innocent. You proved it with your own boots.",
     "~ Meanwhile, up in the daylight, the answer was standing at a street corner with a handle on it, and you walked right under it."],
    ending={"no": "", "title": "Under Soho", "kind": "bad",
            "epilogue": "You proved the sewers clean, and lost the week doing it.",
            "hint": "The cause was not under the street. It was on it."})

sec(45, "An ending", "coffeeshop",
    "Sherbet: brewery water. Customers: alive.",
    ["You help the coffee-shop keeper start over. Brewery water, fetched in Dan’s barrels, with a spoon of powder: Brewer’s Sherbet, a penny a glass. It tastes faintly of iron and is not half so nice, and it sells like nothing on earth, because the shop’s customers stop dying, and the street notices.",
     "By October you are her partner. By Christmas there is a second shop. Nobody ever asks why your sherbet is safe, and you do not quite know how to explain it, so you put the brewery’s painted lion on the label and say it is the iron.",
     "~ The quiet doctor comes in once, reads the label for a long time, and smiles at you as if you had told him a secret."],
    ending={"no": "", "title": "The Sherbet Man", "kind": "strange",
            "epilogue": "You sold the right water and never said why.",
            "hint": "A coffee shop is a good place to sell an answer. The vestry is better."})
