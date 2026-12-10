"""Study content derived from 'Australian Citizenship: Our Common Bond' (testable section)
and the official Home Affairs citizenship test podcast transcripts.

QUESTIONS: options are written with the CORRECT answer FIRST; the app shuffles them.
"""

# Shown in the app footer and README; change it when the questions or flashcards change.
LAST_UPDATED = "9 December 2026"

P1 = "Part 1 – Australia and its people"
P2 = "Part 2 – Democratic beliefs, rights and liberties"
P3 = "Part 3 – Government and the law"
P4 = "Part 4 – Australian values"
PARTS = [P1, P2, P3, P4]

# (part, front, back)
FLASHCARDS = [
    # ---------------- Part 1 ----------------
    (P1, "Who are Australia's first inhabitants?", "Aboriginal and Torres Strait Islander peoples – the oldest continuous cultures and traditions in the world."),
    (P1, "When did Aboriginal peoples arrive in Australia (archaeological record)?", "Between 65,000 and 40,000 years ago."),
    (P1, "Where are Torres Strait Islander people from?", "Islands between the northern tip of Queensland and Papua New Guinea."),
    (P1, "Where are Aboriginal people historically from?", "Mainland Australia and Tasmania."),
    (P1, "What percentage of Australia's population are Aboriginal and Torres Strait Islander peoples?", "Approximately 3 per cent."),
    (P1, "What was the 'First Fleet'?", "The first 11 convict ships from Great Britain, which arrived on 26 January 1788 under Captain Arthur Phillip."),
    (P1, "Who was the first Governor of New South Wales?", "Captain Arthur Phillip."),
    (P1, "Why did Britain send convicts to Australia?", "British laws were harsh and jails could not hold the large number of prisoners, so convicts were transported to the new colony of New South Wales."),
    (P1, "Where did early free settlers come from?", "Great Britain and Ireland – this heritage has had a major influence on Australia's history, culture and politics."),
    (P1, "When did the gold rush begin, and where?", "1851, in the colonies of New South Wales and Victoria. Australia's population more than doubled in 10 years."),
    (P1, "Who were the first large group of non-European migrants?", "Chinese people arriving during the 1850s gold rush."),
    (P1, "What happened in 1901?", "The colonies united into a federation called the Commonwealth of Australia (1 January 1901). National parliament, government and the High Court were established under the Constitution."),
    (P1, "What was Australia's population in 1901?", "About four million (not counting Aboriginal and Torres Strait Islander peoples)."),
    (P1, "What did the 1967 Referendum achieve?", "Aboriginal and Torres Strait Islander peoples were included in official population estimates / counted in the Census. More than 90% voted 'Yes'."),
    (P1, "When was the big wave of non-British migration?", "After World War II, when millions of Europeans had to leave their homelands."),
    (P1, "What is Australia's national language?", "English. Other languages are also valued, including more than 100 Aboriginal and Torres Strait Islander languages."),
    (P1, "How many states and mainland territories are there?", "Six states and two mainland territories."),
    (P1, "What is Australia's capital city?", "Canberra (in the Australian Capital Territory)."),
    (P1, "Capital of New South Wales?", "Sydney – the nation's largest city. First colony established by the British. Icons: Sydney Harbour Bridge and Opera House."),
    (P1, "Capital of Victoria?", "Melbourne. Victoria is the smallest mainland state. Icons: MCG, the 12 Apostles, Royal Exhibition Building."),
    (P1, "Capital of Queensland?", "Brisbane. Second largest state. Great Barrier Reef runs along its east coast; Torres Strait Islands lie to the north."),
    (P1, "Capital of Western Australia?", "Perth. WA is the largest state. Icons: Ningaloo Coast, Margaret River, the Kimberley."),
    (P1, "Capital of South Australia?", "Adelaide. Icons: Barossa Valley, Flinders Ranges."),
    (P1, "Capital of Tasmania?", "Hobart. Smallest state, separated from the mainland by Bass Strait. Icons: Cradle Mountain, Port Arthur, Bay of Fires."),
    (P1, "Capital of the Northern Territory?", "Darwin. Icons: Uluru, Kata Tjuta, Kings Canyon."),
    (P1, "Where is the ACT and what's there?", "Between Sydney and Melbourne. Home to Canberra, Parliament House and the High Court of Australia."),
    (P1, "What is a Welcome to Country?", "A cultural practice performed by an Aboriginal or Torres Strait Islander custodian, welcoming visitors to their traditional land. Usually the first item at an event."),
    (P1, "What is an Acknowledgement of Country, and who can give it?", "Recognising the gathering is on Aboriginal or Torres Strait Islander land and paying respect to Traditional Custodians. ANYONE can deliver it – usually the Chair or the MC of the meeting or event."),
    (P1, "When is Australia Day and what does it mark?", "26 January – anniversary of the First Fleet's arrival in 1788. Biggest annual public holiday; Australian of the Year Awards are announced."),
    (P1, "When is Anzac Day and what does it mark?", "25 April – Australian and New Zealand Army Corps landed at Gallipoli, Türkiye, in WWI (1915). Remembers all Australians who served and died in wars, conflicts and peacekeeping."),
    (P1, "What does ANZAC stand for?", "Australian and New Zealand Army Corps."),
    (P1, "Colours of the Australian National Flag?", "Blue, white and red."),
    (P1, "What does the Union Jack on the national flag represent?", "Our history of British settlement and the laws and institutions inherited from it."),
    (P1, "How many points on the Commonwealth Star, and why?", "Seven: one for each of the six states and one for the territories."),
    (P1, "What is the Southern Cross?", "A group of stars that can be seen in the southern sky (on the right of the national flag)."),
    (P1, "Australian Aboriginal Flag – colours and meaning?", "Black top = Aboriginal peoples; red bottom = the earth; yellow circle = the sun."),
    (P1, "Torres Strait Islander Flag – colours and meaning?", "Green = land; blue = sea; black lines = Torres Strait Islander people; white dancer's headdress = all Torres Strait Islanders; white star points = island groups; white = peace."),
    (P1, "Commonwealth Coat of Arms – what's on it?", "Shield (six states & federation), supported by a kangaroo and an emu, gold Commonwealth Star above, golden wattle background. It represents national unity."),
    (P1, "Australia's national flower?", "The golden wattle."),
    (P1, "Australia's national colours?", "Green and gold."),
    (P1, "Australia's national gemstone?", "The opal."),
    (P1, "Australia's national anthem?", "'Advance Australia Fair'."),
    # ---------------- Part 2 ----------------
    (P2, "What is a parliamentary democracy?", "The power of government comes from the people, who vote for representatives in parliament. Representatives must answer to the people through elections."),
    (P2, "What is the Rule of Law?", "All Australians are equal under the law; no person, group or religious rule is above the law – including government, religious leaders and police."),
    (P2, "How do Australians believe change should happen?", "Through discussion, peaceful persuasion and the democratic process. Violence is rejected."),
    (P2, "What does freedom of speech allow?", "Saying and writing what you think, criticising the government, protesting peacefully – as long as you obey Australian laws."),
    (P2, "What is freedom of association?", "The right to form and join (or not join) any legal organisation, e.g. political party, trade union, religious or social group. Gatherings must be peaceful."),
    (P2, "Does Australia have an official religion?", "No. The government is secular. People are free to follow any religion – or none."),
    (P2, "What happens when a religious practice conflicts with Australian law?", "Australian law prevails."),
    (P2, "What is a 'fair go'?", "Equality of opportunity – what you achieve should come from talent, work and effort, not wealth or background. No formal class distinctions."),
    (P2, "Responsibilities of Australian citizens (4)?", "1. Obey the laws  2. Vote in federal, state/territory elections and referendums  3. Defend Australia should the need arise  4. Serve on a jury if called."),
    (P2, "Privileges of Australian citizens?", "Vote; apply for children born overseas to be citizens by descent; work in the Australian Public Service or Defence Force; seek election to parliament; get an Australian passport & re-enter freely; consular help overseas."),
    (P2, "Who must vote in Australia?", "Australian citizens aged 18 or over – in federal and state/territory elections and referendums. Voting is compulsory."),
    (P2, "What is a referendum?", "A vote to change the Australian Constitution."),
    (P2, "Is service in the Australian Defence Force compulsory?", "No, it is voluntary – but citizens have a responsibility to defend Australia should the need arise."),
    (P2, "What is a jury?", "A group of ordinary Australian citizens who listen to evidence and decide if a person is guilty or not guilty."),
    (P2, "Who can seek election to parliament?", "Australian citizens aged 18 or over who are NOT dual citizens."),
    (P2, "What is consular assistance?", "Help from Australian officials (embassy, high commission, consulate) while overseas – e.g. emergencies, emergency passport, accident, illness or death."),
    (P2, "Who collects tax in Australia?", "The Australian Taxation Office (ATO) collects tax for the Australian Government. State and territory governments and local councils (rates) also collect taxes to pay for their services. Paying tax is required by law."),
    (P2, "What do taxes pay for?", "Healthcare, education, defence, roads and railways, social security, and other services."),
    # ---------------- Part 3 ----------------
    (P3, "What is the Australian Electoral Commission (AEC)?", "An independent Commonwealth agency that runs federal elections and referendums and maintains the electoral roll."),
    (P3, "What is a secret ballot?", "Voting privately so no one knows whom you voted for unless you tell them."),
    (P3, "What happens if you don't vote without a good reason?", "You may have to pay a fine."),
    (P3, "Why did the colonies want to federate?", "Trade and transport between colonies was slow and expensive, law enforcement across borders was hard, defence was weak, and a national identity was forming."),
    (P3, "What is the Australian Constitution?", "The Commonwealth of Australia Constitution Act 1900 – the legal document setting out the basic rules for government. Came into effect 1 January 1901."),
    (P3, "What did the Constitution establish?", "The Parliament (House of Representatives + Senate) and the High Court of Australia."),
    (P3, "What does the High Court do?", "Has the ultimate power to apply and interpret the laws of Australia."),
    (P3, "How can the Constitution be changed?", "Only by a referendum with a 'double majority': a majority of voters nationally AND a majority of voters in a majority of states."),
    (P3, "The three powers of government (separation of powers)?", "Legislative: Parliament makes and changes laws.\nExecutive: the PM, ministers and the Governor-General put laws into practice.\nJudicial: judges and courts interpret and apply laws."),
    (P3, "Who is Australia's Head of State?", "The King of Australia, His Majesty King Charles III."),
    (P3, "Who appoints the Governor-General?", "The King, on the advice of the Australian Prime Minister."),
    (P3, "What is a constitutional monarchy?", "The King is Head of State but must act in accordance with the Constitution. His powers are delegated to the Governor-General."),
    (P3, "Role of the Governor-General?", "Signs Bills into law (Royal Assent); ceremonial duties; approves appointment of government, ministers, federal judges; starts federal elections; Commander-in-Chief of the ADF. Has 'reserve powers'. Must remain neutral."),
    (P3, "What is Royal Assent?", "The Governor-General signing a Bill passed by Parliament so it becomes law."),
    (P3, "Who represents the King in each state?", "A Governor."),
    (P3, "Who is the leader of the Australian Government?", "The Prime Minister."),
    (P3, "Leader of a state government? Of a territory government?", "State = Premier. Territory = Chief Minister."),
    (P3, "Leader of local government?", "Mayor or Shire President. Elected members are councillors."),
    (P3, "Two Houses of the Australian Parliament?", "House of Representatives and the Senate."),
    (P3, "Other names for the House of Representatives?", "The Lower House or the People's House. Over 150 members, based on population of each state/territory."),
    (P3, "Other names for the Senate?", "The Upper House, the House of Review, or the States' House."),
    (P3, "How many senators?", "76 total: 12 per state, 2 each for the ACT and the Northern Territory."),
    (P3, "Who represents the King in the Northern Territory?", "An Administrator, appointed by the Governor-General."),
    (P3, "Difference between states and territories?", "States have rights recognised by the Constitution; territory laws can be altered or revoked by the Australian Government at any time."),
    (P3, "Australian Government responsibilities?", "Taxation, economy, immigration & citizenship, employment assistance, postal/communications, social security, defence, trade, airports & air safety, foreign affairs."),
    (P3, "State/territory government responsibilities?", "Hospitals & health, schools, roads & railways, forestry, police & ambulance, public transport."),
    (P3, "Local government responsibilities?", "Street signs, local roads & footpaths, drains, parks & pools, rubbish collection, libraries, food inspection, noise/animal control, building permits, local environment."),
    (P3, "Main political parties?", "Liberal Party of Australia, Australian Labor Party, the Nationals, the Australian Greens. Members not in a party are 'independents'."),
    (P3, "How is the Australian Government formed?", "By the party/coalition with a majority of members in the House of Representatives. Its leader becomes Prime Minister."),
    (P3, "What is the Opposition?", "The party/coalition with the second largest number of members in the House of Representatives. Led by the Leader of the Opposition."),
    (P3, "What is the Cabinet?", "Ministers with the most important portfolios – the key decision-making body of government."),
    (P3, "What is a Bill?", "A proposal to introduce a new law or change an existing one."),
    (P3, "How does a Bill become law?", "Both Houses debate and vote; if a majority in each House agrees, it goes to the Governor-General for Royal Assent."),
    (P3, "Who decides if someone is guilty – police or courts?", "The courts. Police can arrest and give evidence, but courts decide guilt."),
    (P3, "Are judges independent?", "Yes. Appointed by government, but the government cannot remove them for disagreeing with decisions."),
    (P3, "Presumption of innocence?", "People are considered innocent until found guilty in court. Everyone has the right to a lawyer."),
    (P3, "In a criminal trial, who decides the penalty?", "The judge (the jury decides guilty or not guilty)."),
    (P3, "What is the AFP?", "Australian Federal Police – investigates crimes against federal law (drug trafficking, national security, environment) and polices the ACT."),
    (P3, "Is it OK to offer a bribe to police?", "No – it is a serious crime to bribe, or even offer a bribe to, a police officer."),
    (P3, "Is not knowing the law an excuse?", "No. You can be charged even if you didn't know about the law."),
    (P3, "What is domestic and family violence?", "Behaviour or threats aimed at controlling a partner through fear (hitting, isolating, threatening children or pets). It is against the law."),
    (P3, "Key traffic laws?", "Need a local licence and registered car; everyone wears a seatbelt; children in approved seats; no drink/drug driving; no hand-held phones while driving. Rules set by states/territories."),
    # ---------------- Part 4 ----------------
    (P4, "Australian values are based on…?", "Freedom, respect, fairness and equality of opportunity."),
    (P4, "Should you obey the law even when no one is watching?", "Yes. Australian laws apply to everyone, regardless of background or culture."),
    (P4, "Can newspapers, TV and radio express ideas freely?", "Yes – they have the same freedom of speech, within the law."),
    (P4, "Is it acceptable to promote violence against a group?", "Never. It's against Australian values and the law. Making false allegations or encouraging law-breaking is also illegal."),
    (P4, "Can you be forced to join or leave an organisation?", "No. People join or leave groups voluntarily, within the law."),
    (P4, "Do religious laws have legal status in Australia?", "No. Australian law must be followed by everyone, even where it differs from religious law."),
    (P4, "Are polygamy and forced marriage legal?", "No. Both are illegal and can lead to severe penalties, including imprisonment."),
    (P4, "Can two men or two women marry?", "Yes. Under Australian law two people can marry each other."),
    (P4, "Can a woman get a job ahead of a man?", "Yes, if she has better qualifications and skills."),
    (P4, "Can a wife apply for divorce if the husband doesn't agree?", "Yes. Either spouse may apply, even if the other wishes to continue the marriage."),
    (P4, "Is physical violence against a spouse acceptable?", "Never – it is a criminal offence."),
    (P4, "How should a job be filled?", "By the person with the best skills and experience – not based on gender, wealth or ethnicity."),
    (P4, "Age of sexual consent in Australia?", "16 or 17, depending on the state or territory."),
    (P4, "Should you obey a lawful request from police?", "Yes."),
    (P4, "What does mutual respect and tolerance mean?", "Listening to and respecting others' views even when different, and being tolerant when you disagree."),
    (P4, "Is sharing racially offensive material online acceptable?", "No. Racism has no place in Australia – online, in public or at sporting events."),
    (P4, "Where can racism be reported?", "To the police, and complaints to the Australian Human Rights Commission."),
    (P4, "What is 'mateship'?", "Helping each other, especially in times of need – e.g. taking a meal to an elderly neighbour."),
    (P4, "Should migrants learn English?", "Yes. English is the national language and a unifying element. Citizenship applicants must make reasonable efforts to learn it."),
    (P4, "What should you do if you suspect someone is planning a serious crime?", "Report it to Australian government authorities as soon as possible."),
    (P4, "What should you do if you know a child is being abused?", "Report it to the police."),
    (P4, "What is cyber abuse?", "Using technology to threaten, harass or humiliate (e.g. sharing sexual images without consent, online stalking, racist comments). Many forms are illegal."),
    (P4, "Can Australian citizens hold dual citizenship?", "Yes, if the other country allows it – but they must follow all Australian laws in Australia."),
    (P4, "Do some Australian laws apply overseas?", "Yes – e.g. it's illegal for Australians to be involved in sexual activity with a child under 16, here or overseas."),
    (P4, "Give an example of undermining Australia's interests.", "Sharing official government secrets on social media; promoting fear of an ethnic community."),
    (P4, "Should everyone try to support themselves?", "Yes – everyone has a responsibility to support themselves and their families when able."),
    # ---------------- Pledge / ceremony ----------------
    (P2, "The Australian Citizenship Pledge?", "From this time forward, (under God,) I pledge my loyalty to Australia and its people, whose democratic beliefs I share, whose rights and liberties I respect, and whose laws I will uphold and obey."),
    (P2, "When do you actually become a citizen?", "When you make the pledge at the citizenship ceremony – the most important part of the ceremony."),
    (P2, "Test format & pass mark?", "20 random questions incl. 5 on Australian values. Must get ALL 5 values questions right AND at least 75% overall."),
]

# (part, question, [correct, wrong, wrong, ...], explanation)
QUESTIONS = [
    # ---------------- Part 1 ----------------
    (P1, "Who are Australia's first inhabitants?", ["Aboriginal and Torres Strait Islander peoples", "British convicts", "Chinese gold miners", "Dutch explorers"], "They have the oldest continuous cultures and traditions in the world."),
    (P1, "Where are Torres Strait Islander people from?", ["Islands between the northern tip of Queensland and Papua New Guinea", "Tasmania", "The islands of Bass Strait", "Western Australia"], ""),
    (P1, "When did the First Fleet arrive in Australia?", ["26 January 1788", "25 April 1915", "1 January 1901", "26 January 1851"], "Australia Day marks this anniversary."),
    (P1, "Who was the first Governor of the colony of New South Wales?", ["Captain Arthur Phillip", "Captain James Cook", "Sir Edmund Barton", "Lachlan Macquarie"], ""),
    (P1, "In which year did the First Fleet arrive?", ["1788", "1851", "1901", "1915"], "26 January 1788, at Sydney Cove. 1851 = gold rush, 1901 = Federation, 1915 = Anzacs at Gallipoli."),
    (P1, "How many ships were in the First Fleet?", ["11", "7", "6", "20"], ""),
    (P1, "What happened in Australia in 1851?", ["A gold rush began in NSW and Victoria", "The First Fleet arrived", "Federation", "The 1967 Referendum"], ""),
    (P1, "Who were the first large group of migrants not from Europe?", ["Chinese people during the gold rush", "Indian people after WWII", "Vietnamese refugees", "Americans in the 1900s"], ""),
    (P1, "What happened on 1 January 1901?", ["The colonies united to form the Commonwealth of Australia", "The First Fleet arrived", "Anzac troops landed at Gallipoli", "The gold rush began"], ""),
    (P1, "Which event led to Aboriginal and Torres Strait Islander peoples being counted in official population estimates?", ["The 1967 Referendum", "Federation in 1901", "The gold rush", "World War II"], "More than 90% voted 'Yes'."),
    (P1, "What is Australia's national language?", ["English", "There is no national language", "English and French", "Aboriginal languages"], ""),
    (P1, "How many states are there in Australia?", ["Six", "Seven", "Eight", "Five"], "Six states and two mainland territories."),
    (P1, "What is the capital city of Australia?", ["Canberra", "Sydney", "Melbourne", "Darwin"], ""),
    (P1, "Which is Australia's largest city?", ["Sydney", "Melbourne", "Canberra", "Brisbane"], "Sydney, the capital of New South Wales, is the nation's largest city. Canberra is the national capital, not the largest city."),
    (P1, "Which is the largest state?", ["Western Australia", "Queensland", "New South Wales", "South Australia"], ""),
    (P1, "Which is the smallest state?", ["Tasmania", "Victoria", "South Australia", "Australian Capital Territory"], "Victoria is the smallest MAINLAND state."),
    (P1, "Which is the smallest mainland state?", ["Victoria", "Tasmania", "New South Wales", "South Australia"], ""),
    (P1, "Which was the first colony established by the British?", ["New South Wales", "Victoria", "Tasmania", "Queensland"], ""),
    (P1, "What is the capital city of Queensland?", ["Brisbane", "Cairns", "Darwin", "Gold Coast"], ""),
    (P1, "What is the capital city of the Northern Territory?", ["Darwin", "Alice Springs", "Canberra", "Perth"], ""),
    (P1, "What is the capital city of Tasmania?", ["Hobart", "Launceston", "Adelaide", "Darwin"], ""),
    (P1, "Which state is home to the Great Barrier Reef?", ["Queensland", "Western Australia", "Northern Territory", "New South Wales"], ""),
    (P1, "Uluru is an icon of which state or territory?", ["Northern Territory", "South Australia", "Western Australia", "Queensland"], ""),
    (P1, "The Barossa Valley is an icon of which state?", ["South Australia", "Victoria", "Western Australia", "Tasmania"], ""),
    (P1, "What separates Tasmania from the mainland?", ["Bass Strait", "Torres Strait", "Coral Sea", "Great Australian Bight"], ""),
    (P1, "Who can deliver an Acknowledgement of Country?", ["Anyone", "Only an Aboriginal Elder", "Only the Prime Minister", "Only a Traditional Custodian"], "A Welcome to Country is performed by a Traditional Custodian; an Acknowledgement can be given by anyone."),
    (P1, "What is a Welcome to Country?", ["A cultural practice by an Aboriginal or Torres Strait Islander custodian welcoming visitors to their land", "A speech by the Prime Minister on Australia Day", "The national anthem", "A citizenship test"], ""),
    (P1, "What do we remember on Anzac Day?", ["The sacrifice of Australians who served and died in wars, conflicts and peacekeeping", "The arrival of the First Fleet", "Federation", "The start of the gold rush"], ""),
    (P1, "When is Anzac Day?", ["25 April", "26 January", "11 November", "1 January"], ""),
    (P1, "Where did the ANZACs land on 25 April 1915?", ["Gallipoli, Türkiye", "Normandy, France", "Darwin", "Singapore"], ""),
    (P1, "What are the colours of the Australian National Flag?", ["Blue, white and red", "Green and gold", "Black, red and yellow", "Green, blue, black and white"], ""),
    (P1, "What does the Commonwealth Star's seven points represent?", ["The six states and the territories", "The seven capital cities", "The seven original colonies", "Seven days of the week"], ""),
    (P1, "What does the yellow circle on the Australian Aboriginal Flag represent?", ["The sun", "The moon", "The earth", "The Aboriginal peoples"], "Black = Aboriginal peoples; red = the earth."),
    (P1, "What does the red half of the Aboriginal Flag represent?", ["The earth", "The sun", "The blood of ancestors", "The desert"], ""),
    (P1, "What colours are on the Torres Strait Islander Flag?", ["Green, blue, black and white", "Black, red and yellow", "Blue, white and red", "Green and gold"], ""),
    (P1, "What does the blue panel on the Torres Strait Islander Flag represent?", ["The sea", "The sky", "Peace", "The land"], ""),
    (P1, "Which animals support the shield on the Commonwealth Coat of Arms?", ["Kangaroo and emu", "Koala and kookaburra", "Kangaroo and koala", "Emu and platypus"], ""),
    (P1, "What is Australia's national flower?", ["Golden wattle", "Waratah", "Red rose", "Kangaroo paw"], ""),
    (P1, "What are Australia's national colours?", ["Green and gold", "Blue and white", "Red, white and blue", "Black and yellow"], ""),
    (P1, "What is Australia's national gemstone?", ["Opal", "Diamond", "Sapphire", "Pearl"], ""),
    (P1, "What is Australia's national anthem?", ["Advance Australia Fair", "Waltzing Matilda", "God Save the King", "I Am Australian"], ""),
    (P1, "What is the most important part of a citizenship ceremony?", ["Making the Australian Citizenship Pledge", "Receiving a gift", "Singing the anthem", "The Welcome to Country"], "You do not become a citizen until you make the pledge."),
    # ---------------- Part 2 ----------------
    (P2, "What is Australia's system of government?", ["Parliamentary democracy", "Absolute monarchy", "Republic with a president", "Dictatorship"], ""),
    (P2, "In a parliamentary democracy, where does the power of government come from?", ["The Australian people", "The King", "The High Court", "The Governor-General"], ""),
    (P2, "What does the Rule of Law mean?", ["No person, group or religious rule is above the law", "Police are above the law", "Religious law overrides Australian law", "Only citizens must obey the law"], ""),
    (P2, "How do Australians believe change should happen?", ["Through discussion, peaceful persuasion and the democratic process", "Through violence if necessary", "Only by order of the King", "Through religious leaders"], ""),
    (P2, "Which is an example of freedom of speech in Australia?", ["Peacefully protesting against a government decision", "Encouraging others to break the law", "Making false allegations", "Promoting violence against a group"], ""),
    (P2, "Which is an example of freedom of association?", ["Joining a trade union, political party or religious group of your choice", "Being forced to join a political party", "Holding a violent protest that damages property", "Voting in a federal election"], "People are free to join any legal organisation, and to gather and protest, as long as it is peaceful and within the law."),
    (P2, "Can a person in Australia be forced to join an organisation, such as a trade union?", ["No, people can decide not to join and cannot be forced to", "Yes, if their employer says so", "Yes, all workers must join a union", "Only citizens can choose"], "Freedom of association includes the right not to join, and to leave a group voluntarily."),
    (P2, "What is freedom of association?", ["The right to join or not join any legal organisation", "The right to break the law in a group", "Compulsory membership of a trade union", "The right to vote"], ""),
    (P2, "Which statement about religion in Australia is correct?", ["Australia has no official national religion", "Christianity is the official religion", "Everyone must follow a religion", "Religious law overrides Australian law"], ""),
    (P2, "What does 'secular' mean in relation to government?", ["It operates separately from religion", "It is run by churches", "It supports one religion", "It bans religion"], ""),
    (P2, "If a religious practice conflicts with Australian law, what applies?", ["Australian law prevails", "Religious law prevails", "The person chooses", "The religious leader decides"], ""),
    (P2, "What is a 'fair go'?", ["Equal opportunity – success should depend on talent and effort, not wealth or background", "Free money from the government", "Special treatment for wealthy families", "A sporting term only"], ""),
    (P2, "Which is a RESPONSIBILITY of Australian citizenship?", ["Serve on a jury if called to do so", "Apply for an Australian passport", "Seek election to parliament", "Ask for consular assistance overseas"], "Responsibilities: obey laws, vote, defend Australia, jury service."),
    (P2, "Which is a PRIVILEGE of Australian citizenship?", ["Apply for an Australian passport", "Obey the laws of Australia", "Serve on a jury", "Defend Australia should the need arise"], ""),
    (P2, "Which is a responsibility of Australian citizens aged 18 or over?", ["To vote in federal and state or territory elections and referendums", "To join a political party", "To join the Australian Defence Force", "To work in the Australian Public Service"], ""),
    (P2, "Is service in the Australian Defence Force compulsory?", ["No, it is voluntary", "Yes, for all citizens", "Yes, for men only", "Yes, for those aged 18–25"], ""),
    (P2, "You are an Australian citizen aged over 18. What else is required for you to seek election to parliament?", ["You must not be a dual citizen", "You must be born in Australia", "You must be a member of a political party", "You must be over 21"], "Australian citizens aged 18 or over who are not dual citizens can seek election to parliament at the federal, state or territory level."),
    (P2, "Who can seek election to parliament?", ["Australian citizens aged 18 or over who are not dual citizens", "Any permanent resident", "Any person over 21", "Only members of political parties"], ""),
    (P2, "What is the role of a jury?", ["To decide if a person is guilty or not guilty", "To decide the penalty", "To make laws", "To arrest suspects"], ""),
    (P2, "If an Australian citizen travels overseas, can they return without a visa?", ["Yes", "No", "Only with a re-entry visa", "Only within 5 years"], ""),
    (P2, "Who can Australian citizens ask for help while overseas?", ["An Australian embassy, high commission or consulate", "The local police only", "The Australian Taxation Office", "Their local council"], ""),
    (P2, "Who collects taxes for the Australian Government?", ["The Australian Taxation Office (ATO)", "Services Australia", "The AEC", "The High Court"], ""),
    (P2, "What is the minimum pass mark for the citizenship test (with all values questions correct)?", ["75%", "50%", "60%", "100%"], "And all 5 Australian values questions must be answered correctly."),
    # ---------------- Part 3 ----------------
    (P3, "Which agency runs federal elections and maintains the electoral roll?", ["The Australian Electoral Commission (AEC)", "The High Court", "The Governor-General", "Services Australia"], ""),
    (P3, "What is a secret ballot?", ["No one is allowed to know who you voted for unless you tell them", "Only politicians know the result", "Voting by post only", "Voting is optional"], ""),
    (P3, "What may happen if you don't vote and have no good reason?", ["You may have to pay a fine", "You lose your citizenship", "Nothing", "You go to jail automatically"], ""),
    (P3, "What is the legal document that sets out the basic rules for the government of Australia?", ["The Australian Constitution", "The Magna Carta", "The Citizenship Pledge", "The Federal Budget"], ""),
    (P3, "How can the Australian Constitution be changed?", ["By a referendum", "By the Prime Minister", "By the High Court", "By the Governor-General"], ""),
    (P3, "What is needed for a referendum to pass?", ["A double majority – majority nationally and in a majority of states", "A majority in the Senate only", "Approval by the King", "A two-thirds vote in Parliament"], ""),
    (P3, "Which court has the ultimate power to interpret the laws of Australia?", ["The High Court of Australia", "The Federal Court", "Magistrates' Court", "The Supreme Court of NSW"], ""),
    (P3, "Which power of government is the power to MAKE laws?", ["Legislative", "Executive", "Judicial", "Royal"], ""),
    (P3, "Which power of government is the power to PUT LAWS INTO PRACTICE?", ["Executive", "Legislative", "Judicial", "Democratic"], ""),
    (P3, "Who has judicial power in Australia?", ["Courts and judges", "The Prime Minister", "Parliament", "The police"], ""),
    (P3, "Why is the power of government divided into three?", ["To stop one person or group from holding all the power", "To save money", "Because the King requires it", "To make laws faster"], ""),
    (P3, "Who is Australia's Head of State?", ["The King of Australia, King Charles III", "The Prime Minister", "The Governor-General", "The Chief Justice"], ""),
    (P3, "Who appoints the Governor-General?", ["The King, on advice from the Prime Minister", "The people, by election", "The Senate", "The High Court"], ""),
    (P3, "Who signs Bills into law (Royal Assent)?", ["The Governor-General", "The Prime Minister", "The King", "The Speaker"], ""),
    (P3, "Who is Commander-in-Chief of the Australian Defence Force?", ["The Governor-General", "The Prime Minister", "The Minister for Defence", "The King"], ""),
    (P3, "What is a constitutional monarchy?", ["The King is Head of State but must act according to the Constitution", "The King makes all laws", "There is no King", "The Prime Minister is the monarch"], ""),
    (P3, "Who represents the King in each state?", ["The Governor", "The Premier", "The Mayor", "The Chief Minister"], ""),
    (P3, "Who is the leader of the Australian Government?", ["The Prime Minister", "The Governor-General", "The King", "The Premier"], ""),
    (P3, "Who is the leader of a state government?", ["The Premier", "The Governor", "The Prime Minister", "The Mayor"], ""),
    (P3, "Who is the leader of a territory government?", ["The Chief Minister", "The Premier", "The Administrator", "The Governor"], ""),
    (P3, "Who is the leader of a local government?", ["Mayor or Shire President", "Premier", "Governor", "Senator"], ""),
    (P3, "What are the two Houses of the Australian Parliament?", ["House of Representatives and the Senate", "House of Commons and House of Lords", "Upper Court and Lower Court", "Cabinet and Opposition"], ""),
    (P3, "Which House is also called the 'People's House' or 'Lower House'?", ["House of Representatives", "Senate", "High Court", "Cabinet"], ""),
    (P3, "Which House is called the 'States' House' or 'House of Review'?", ["The Senate", "House of Representatives", "The Cabinet", "Parliament House"], ""),
    (P3, "How many senators does each state elect?", ["12", "2", "6", "76"], "76 in total; ACT and NT elect 2 each."),
    (P3, "How many senators are there in total?", ["76", "150", "12", "100"], ""),
    (P3, "Who represents the King in the Northern Territory?", ["An Administrator", "A Governor", "A Premier", "A Senator"], ""),
    (P3, "Which level of government is responsible for defence?", ["Australian Government", "State government", "Local government", "Territory government"], ""),
    (P3, "Which level of government is primarily responsible for hospitals and schools?", ["State and territory governments", "Australian Government", "Local government", "The High Court"], ""),
    (P3, "Which level of government is responsible for rubbish collection?", ["Local government", "State government", "Australian Government", "The AEC"], ""),
    (P3, "Which level of government is responsible for immigration and citizenship?", ["Australian Government", "State government", "Local government", "Territory government"], ""),
    (P3, "Which level of government is responsible for police and ambulance services?", ["State and territory governments", "Local government", "Australian Government only", "The courts"], ""),
    (P3, "What are members of parliament who don't belong to a party called?", ["Independents", "Senators", "Ministers", "Councillors"], ""),
    (P3, "How is the Australian Government formed after a federal election?", ["By the party or coalition with a majority in the House of Representatives", "By the party with most senators", "By the Governor-General choosing a party", "By the High Court"], ""),
    (P3, "What is a coalition?", ["Two or more political parties joining together", "A court", "A type of election", "A group of senators"], ""),
    (P3, "What is the Cabinet?", ["Ministers with the most important portfolios – the key decision-making body", "All members of parliament", "The High Court judges", "The Opposition"], ""),
    (P3, "What is a proposal for a new law called?", ["A Bill", "An Act", "A referendum", "A motion"], ""),
    (P3, "Who decides if a person is guilty of a crime?", ["A court", "The police", "The government", "The victim"], ""),
    (P3, "In a criminal trial, if the jury finds a person guilty, who decides the penalty?", ["The judge", "The jury", "The police", "The Governor-General"], ""),
    (P3, "Which statement about judges is correct?", ["They are independent; the government cannot remove them for disagreeing with decisions", "They must follow the Prime Minister's instructions", "They are elected by the people", "Police tell them what to decide"], ""),
    (P3, "Which police force investigates crimes against federal law?", ["Australian Federal Police (AFP)", "State police", "The AEC", "Local council rangers"], ""),
    (P3, "Is it a crime to offer a bribe to a police officer?", ["Yes, even offering is a crime", "Only if the officer accepts", "No", "Only in some states"], ""),
    (P3, "If you break a law you didn't know about, can you be charged?", ["Yes, not knowing the law is no excuse", "No", "Only citizens can be charged", "Only after a warning"], ""),
    (P3, "State and territory governments collect taxes to pay for services such as…", ["Hospitals, schools and police", "Defence and immigration", "Rubbish collection and libraries", "Foreign affairs and airports"], "The ATO collects tax for the Australian Government, but state and territory governments and local councils also collect taxes to pay for their own services."),
    (P3, "Local councils collect taxes (rates) to pay for services such as…", ["Rubbish collection, libraries and local parks", "Hospitals, schools and police", "Defence and immigration", "Social security and postal services"], "The ATO collects tax for the Australian Government, but state and territory governments and local councils also collect taxes to pay for their own services."),
    (P3, "Who controls road and traffic rules?", ["State and territory governments", "Australian Government", "Local councils", "The AFP"], ""),
    (P3, "Is it legal to use a hand-held mobile phone while driving?", ["No", "Yes", "Only at traffic lights", "Only in rural areas"], ""),
    (P3, "Which of these is a form of domestic and family violence?", ["Isolating a family member from friends and family", "Disagreeing politely", "Going on holiday together", "Sharing household chores"], ""),
    # ---------------- Part 4 (values) ----------------
    (P4, "Australian values are based on…", ["Freedom, respect, fairness and equality of opportunity", "Wealth and status", "Religion and tradition", "Obedience to leaders"], ""),
    (P4, "Should you follow Australian law even if no one is watching?", ["Yes", "No", "Only if you are a citizen", "Only in public places"], ""),
    (P4, "Do Australian laws apply to everyone in Australia regardless of background?", ["Yes", "No, only to citizens", "Only to people born in Australia", "Not to visitors"], ""),
    (P4, "Can people peacefully protest against government actions in Australia?", ["Yes", "No", "Only with permission from the King", "Only citizens over 21"], "Tolerance of peaceful protest is essential to democracy."),
    (P4, "Is it acceptable to promote violence against a group because of their religion?", ["No, never", "Yes, if you disagree", "Yes, online", "Only at protests"], ""),
    (P4, "Can a person be forced to join an organisation?", ["No", "Yes", "Only trade unions", "Only political parties"], ""),
    (P4, "Do religious laws have legal status in Australia?", ["No", "Yes", "Only for religious people", "Only in some states"], ""),
    (P4, "Is polygamy (being married to more than one person at the same time) legal in Australia?", ["No", "Yes", "Only if religion allows it", "Only if all parties agree"], ""),
    (P4, "Is forced marriage legal in Australia?", ["No, it can result in imprisonment", "Yes, if families agree", "Only for over 18s", "Only in some states"], ""),
    (P4, "Should Buddhists and people of other faiths be treated the same as Christians under the law?", ["Yes", "No", "Only citizens", "Only in some states"], ""),
    (P4, "Can two men or two women marry in Australia?", ["Yes", "No", "Only in some states", "Only overseas"], ""),
    (P4, "Can a woman get a job ahead of a man if she has better qualifications and skills?", ["Yes", "No", "Only in the public service", "Only if no man applies"], ""),
    (P4, "Can a wife apply for divorce even if her husband wants to stay married?", ["Yes", "No", "Only with her husband's permission", "Only after 10 years"], ""),
    (P4, "Is physical violence against a spouse or partner ever acceptable?", ["No, it is a criminal offence", "Yes, in private", "Only if provoked", "Only within marriage"], ""),
    (P4, "When an organisation fills a job, who should it select?", ["The person with the best skills and experience", "A family member", "The wealthiest applicant", "A person of the same ethnicity"], ""),
    (P4, "What is the age of sexual consent in Australia?", ["16 or 17, depending on the state or territory", "14", "18 everywhere", "21"], ""),
    (P4, "Can a 20-year-old man have sexual relations with a 15-year-old girl?", ["No, it is against the law in all states and territories", "Yes, if she agrees", "Yes, if their families agree", "Only if they are married"], ""),
    (P4, "Should you obey a lawful request from the police?", ["Yes", "No", "Only if you agree", "Only if you are a citizen"], ""),
    (P4, "What does mutual respect and tolerance mean?", ["Listening to and respecting others' views even when they differ from yours", "Agreeing with everyone", "Avoiding people who are different", "Only respecting people of your own culture"], ""),
    (P4, "Is making racially abusive comments at a sporting event acceptable?", ["No, racism has no place in Australia", "Yes, it's part of sport", "Only if it's a joke", "Yes, it is free speech"], ""),
    (P4, "What is 'mateship'?", ["Helping each other, especially in times of need", "Only having Australian friends", "Joining a political party", "A type of marriage"], ""),
    (P4, "Which is an example of mateship?", ["Taking a meal to an elderly neighbour", "Ignoring a neighbour in need", "Refusing to volunteer", "Only helping family"], ""),
    (P4, "Should people living in Australia make an effort to learn English?", ["Yes", "No", "Only if they want a job", "Only children"], ""),
    (P4, "If you suspect someone is planning a serious crime, what should you do?", ["Report it to Australian government authorities as soon as possible", "Ignore it", "Deal with it yourself", "Tell only your family"], ""),
    (P4, "You suspect your friend or neighbour may be planning to commit a serious crime. What should you do?", ["Report it to Australian government authorities as soon as possible", "Keep it private because they are your friend", "Wait until the crime happens, then tell the police", "Confront them and stop them yourself"], "We each have a responsibility to help keep Australian society safe."),
    (P4, "If you know a child is being abused, what should you do?", ["Report it to the police", "Ignore it, it's a family matter", "Ask the parents to stop", "Wait until you have proof"], ""),
    (P4, "Is sharing sexual photos of someone online without consent acceptable?", ["No, it is cyber abuse and can be illegal", "Yes, if they are an adult", "Yes, if sent privately", "Only if they are your partner"], ""),
    (P4, "If an Australian citizen holds dual citizenship, which laws must they follow in Australia?", ["All Australian laws at all times", "Only the laws of their other country", "Whichever laws they choose", "Only federal laws"], ""),
    (P4, "Is it illegal for an Australian to have sexual activity with a child under 16 while overseas?", ["Yes", "No, local laws apply only", "Only in some countries", "Only for government employees"], ""),
    (P4, "Which is an example of undermining Australia's interests?", ["Sharing official government secrets on social media", "Voting in elections", "Volunteering", "Paying tax"], ""),
    (P4, "Should everyone try to support themselves and their families when able?", ["Yes", "No, the government will provide", "Only men", "Only citizens"], ""),
    (P4, "Should you respect other people's freedom of speech even when you disagree?", ["Yes, as long as their expression is lawful", "No", "Only if they agree with you", "Only for citizens"], ""),
]


# ---------------------------------------------------------------- images
# Pictures extracted from the official book (see scripts/extract_images.py) -> static/img/<key>.jpg
IMAGES = {
    "map": "States, territories and capital cities",
    "flag-nsw": "New South Wales flag",
    "flag-vic": "Victoria flag",
    "flag-qld": "Queensland flag",
    "flag-wa": "Western Australia flag",
    "flag-sa": "South Australia flag",
    "flag-tas": "Tasmania flag",
    "flag-act": "Australian Capital Territory flag",
    "flag-nt": "Northern Territory flag",
    "flag-australia": "Australian National Flag",
    "flag-aboriginal": "Australian Aboriginal Flag",
    "national-colours": "National colours: green and gold",
    "wattle": "Golden wattle",
    "opal": "Opal",
    "constitution": "The Australian Constitution",
    "king": "His Majesty King Charles III",
    "house-of-reps": "House of Representatives (green)",
    "senate": "The Senate (red)",
}

# flashcard front text -> images shown with the answer
CARD_IMAGES = {
    "Who are Australia's first inhabitants?": ["flag-aboriginal"],
    "How many states and mainland territories are there?": ["map"],
    "What is Australia's capital city?": ["map"],
    "Capital of New South Wales?": ["flag-nsw", "map"],
    "Capital of Victoria?": ["flag-vic", "map"],
    "Capital of Queensland?": ["flag-qld", "map"],
    "Capital of Western Australia?": ["flag-wa", "map"],
    "Capital of South Australia?": ["flag-sa", "map"],
    "Capital of Tasmania?": ["flag-tas", "map"],
    "Capital of the Northern Territory?": ["flag-nt", "map"],
    "Where is the ACT and what's there?": ["flag-act", "map"],
    "Colours of the Australian National Flag?": ["flag-australia"],
    "What does the Union Jack on the national flag represent?": ["flag-australia"],
    "How many points on the Commonwealth Star, and why?": ["flag-australia"],
    "What is the Southern Cross?": ["flag-australia"],
    "Australian Aboriginal Flag – colours and meaning?": ["flag-aboriginal"],
    "Australia's national flower?": ["wattle"],
    "Australia's national colours?": ["national-colours", "wattle"],
    "Australia's national gemstone?": ["opal"],
    "What is the Australian Constitution?": ["constitution"],
    "What did the Constitution establish?": ["constitution", "house-of-reps", "senate"],
    "Who is Australia's Head of State?": ["king"],
    "What is a constitutional monarchy?": ["king"],
    "Two Houses of the Australian Parliament?": ["house-of-reps", "senate"],
    "Other names for the House of Representatives?": ["house-of-reps"],
    "Other names for the Senate?": ["senate"],
    "How many senators?": ["senate"],
}

# quiz question text -> images shown after answering
QUESTION_IMAGES = {
    "How many states are there in Australia?": ["map"],
    "What is the capital city of Australia?": ["map"],
    "Which is the largest state?": ["map"],
    "Which is the smallest state?": ["map"],
    "Which is the smallest mainland state?": ["map"],
    "What is the capital city of Queensland?": ["flag-qld", "map"],
    "What is the capital city of the Northern Territory?": ["flag-nt", "map"],
    "What is the capital city of Tasmania?": ["flag-tas", "map"],
    "What separates Tasmania from the mainland?": ["map"],
    "What are the colours of the Australian National Flag?": ["flag-australia"],
    "What does the Commonwealth Star's seven points represent?": ["flag-australia"],
    "What does the yellow circle on the Australian Aboriginal Flag represent?": ["flag-aboriginal"],
    "What does the red half of the Aboriginal Flag represent?": ["flag-aboriginal"],
    "What is Australia's national flower?": ["wattle"],
    "What are Australia's national colours?": ["national-colours"],
    "What is Australia's national gemstone?": ["opal"],
    "What is the legal document that sets out the basic rules for the government of Australia?": ["constitution"],
    "Who is Australia's Head of State?": ["king"],
    "What are the two Houses of the Australian Parliament?": ["house-of-reps", "senate"],
    "Which House is also called the 'People's House' or 'Lower House'?": ["house-of-reps"],
    "Which House is called the 'States' House' or 'House of Review'?": ["senate"],
    "How many senators are there in total?": ["senate"],
}


# ---------------------------------------------------------------- state & territory icons
FLASHCARDS += [
    (P1, "What are the icons of New South Wales?", "The Sydney Harbour Bridge and the Sydney Opera House."),
    (P1, "What are the icons of Victoria?", "The Melbourne Cricket Ground (MCG), the 12 Apostles and the Royal Exhibition Building."),
    (P1, "What is Queensland world-famous for?", "The Great Barrier Reef, along its eastern coast. Queensland also has tropical rainforests, and the Torres Strait Islands lie to its north."),
    (P1, "What are the icons of Western Australia?", "The Ningaloo Coast, Margaret River and the Kimberley region."),
    (P1, "What are the icons of South Australia?", "The Barossa Valley and the Flinders Ranges."),
    (P1, "What are the icons of Tasmania?", "Cradle Mountain, Port Arthur and the Bay of Fires."),
    (P1, "What are the icons of the Northern Territory?", "Uluru, Kata Tjuta and Kings Canyon."),
    (P1, "Which national institutions are in Canberra (ACT)?", "Parliament House and the High Court of Australia."),
]

QUESTIONS += [
    (P1, "The Sydney Opera House and Sydney Harbour Bridge are icons of which state?", ["New South Wales", "Victoria", "Queensland", "Australian Capital Territory"], ""),
    (P1, "The 12 Apostles and the Melbourne Cricket Ground are icons of which state?", ["Victoria", "New South Wales", "South Australia", "Tasmania"], ""),
    (P1, "The Ningaloo Coast and the Kimberley region are icons of which state?", ["Western Australia", "Northern Territory", "Queensland", "South Australia"], ""),
    (P1, "The Flinders Ranges are an icon of which state?", ["South Australia", "Northern Territory", "Western Australia", "New South Wales"], ""),
    (P1, "Cradle Mountain and Port Arthur are icons of which state?", ["Tasmania", "Victoria", "New South Wales", "South Australia"], ""),
    (P1, "Kata Tjuta and Kings Canyon are icons of which state or territory?", ["Northern Territory", "Western Australia", "South Australia", "Queensland"], ""),
    (P1, "Where are Parliament House and the High Court of Australia located?", ["Canberra", "Sydney", "Melbourne", "Brisbane"], ""),
]

IMAGES |= {
    "nsw-opera-house": "Sydney Opera House",
    "nsw-harbour-bridge": "Sydney Harbour Bridge",
    "vic-mcg": "Melbourne Cricket Ground (MCG)",
    "vic-12-apostles": "The 12 Apostles",
    "vic-royal-exhibition": "Royal Exhibition Building",
    "qld-great-barrier-reef": "Great Barrier Reef",
    "wa-ningaloo": "Ningaloo Coast",
    "wa-margaret-river": "Margaret River",
    "wa-kimberley": "The Kimberley",
    "sa-barossa": "Barossa Valley",
    "sa-flinders-ranges": "Flinders Ranges",
    "tas-cradle-mountain": "Cradle Mountain",
    "tas-port-arthur": "Port Arthur",
    "tas-bay-of-fires": "Bay of Fires",
    "nt-uluru": "Uluru",
    "nt-kata-tjuta": "Kata Tjuta",
    "nt-kings-canyon": "Kings Canyon",
    "act-parliament-house": "Parliament House, Canberra",
    "act-high-court": "High Court of Australia",
}

_ICONS = {
    "nsw": ["nsw-harbour-bridge", "nsw-opera-house"],
    "vic": ["vic-mcg", "vic-12-apostles", "vic-royal-exhibition"],
    "qld": ["qld-great-barrier-reef"],
    "wa": ["wa-ningaloo", "wa-margaret-river", "wa-kimberley"],
    "sa": ["sa-barossa", "sa-flinders-ranges"],
    "tas": ["tas-cradle-mountain", "tas-port-arthur", "tas-bay-of-fires"],
    "nt": ["nt-uluru", "nt-kata-tjuta", "nt-kings-canyon"],
    "act": ["act-parliament-house", "act-high-court"],
}

CARD_IMAGES |= {
    "What are the icons of New South Wales?": _ICONS["nsw"],
    "What are the icons of Victoria?": _ICONS["vic"],
    "What is Queensland world-famous for?": _ICONS["qld"],
    "What are the icons of Western Australia?": _ICONS["wa"],
    "What are the icons of South Australia?": _ICONS["sa"],
    "What are the icons of Tasmania?": _ICONS["tas"],
    "What are the icons of the Northern Territory?": _ICONS["nt"],
    "Which national institutions are in Canberra (ACT)?": _ICONS["act"],
}

QUESTION_IMAGES |= {
    "Which state is home to the Great Barrier Reef?": _ICONS["qld"],
    "Uluru is an icon of which state or territory?": ["nt-uluru"],
    "The Barossa Valley is an icon of which state?": ["sa-barossa"],
    "The Sydney Opera House and Sydney Harbour Bridge are icons of which state?": _ICONS["nsw"],
    "The 12 Apostles and the Melbourne Cricket Ground are icons of which state?": ["vic-12-apostles", "vic-mcg"],
    "The Ningaloo Coast and the Kimberley region are icons of which state?": ["wa-ningaloo", "wa-kimberley"],
    "The Flinders Ranges are an icon of which state?": ["sa-flinders-ranges"],
    "Cradle Mountain and Port Arthur are icons of which state?": ["tas-cradle-mountain", "tas-port-arthur"],
    "Kata Tjuta and Kings Canyon are icons of which state or territory?": ["nt-kata-tjuta", "nt-kings-canyon"],
    "Where are Parliament House and the High Court of Australia located?": _ICONS["act"],
}

# The "Capital of …?" answers name each state's icons, so show their photos there too.
CARD_IMAGES |= {
    "Capital of New South Wales?": ["flag-nsw", *_ICONS["nsw"], "map"],
    "Capital of Victoria?": ["flag-vic", *_ICONS["vic"], "map"],
    "Capital of Queensland?": ["flag-qld", *_ICONS["qld"], "map"],
    "Capital of Western Australia?": ["flag-wa", *_ICONS["wa"], "map"],
    "Capital of South Australia?": ["flag-sa", *_ICONS["sa"], "map"],
    "Capital of Tasmania?": ["flag-tas", *_ICONS["tas"], "map"],
    "Capital of the Northern Territory?": ["flag-nt", *_ICONS["nt"], "map"],
    "Where is the ACT and what's there?": ["flag-act", *_ICONS["act"], "map"],
}


# ---------------------------------------------------------------- focus decks (Flashcards page)
# (key, title, [flashcard front text, ...]) — study one theme at a time, across parts.
DECKS = [
    ("capitals", "🗺️ States & capitals", [
        "What is Australia's capital city?",
        "Capital of New South Wales?",
        "Capital of Victoria?",
        "Capital of Queensland?",
        "Capital of Western Australia?",
        "Capital of South Australia?",
        "Capital of Tasmania?",
        "Capital of the Northern Territory?",
        "Where is the ACT and what's there?",
    ]),
    ("government", "🏛️ Government & leaders", [
        # form of government
        "What is a parliamentary democracy?",
        "What is a constitutional monarchy?",
        "Who is Australia's Head of State?",
        "Who appoints the Governor-General?",
        "Role of the Governor-General?",
        "Who represents the King at each level of government?",
        "Who represents the King in each state?",
        "Who represents the King in the Northern Territory?",
        "The three powers of government (separation of powers)?",
        # levels of government & their leaders
        "What are the three levels of government in Australia?",
        "Other names for the Australian Government?",
        "Who leads each level of government?",
        "Who is the leader of the Australian Government?",
        "Leader of a state government? Of a territory government?",
        "Leader of local government?",
        "What is a government minister?",
        "Difference between states and territories?",
        # parliament
        "Two Houses of the Australian Parliament?",
        "What is a Member of Parliament (MP)?",
        "What is a Senator?",
        "Other names for the House of Representatives?",
        "What is an electorate?",
        "Other names for the Senate?",
        "How many senators?",
        "How is the number of MPs and senators decided?",
        "Main political parties?",
        "How is the Australian Government formed?",
        "What is the Opposition?",
        "What is the Cabinet?",
        "What is a Bill?",
        "How does a Bill become law?",
        "What is Royal Assent?",
        # who does what
        "Australian Government responsibilities?",
        "State/territory government responsibilities?",
        "Local government responsibilities?",
        "What are local government areas called?",
        "Who elects local councillors?",
        "Who provides local government services in the ACT?",
    ]),
    ("icons", "📸 State & territory icons", [
        "What are the icons of New South Wales?",
        "What are the icons of Victoria?",
        "What is Queensland world-famous for?",
        "What are the icons of Western Australia?",
        "What are the icons of South Australia?",
        "What are the icons of Tasmania?",
        "What are the icons of the Northern Territory?",
        "Which national institutions are in Canberra (ACT)?",
    ]),
    ("symbols", "🇦🇺 Flags & symbols", [
        "Colours of the Australian National Flag?",
        "What does the Union Jack on the national flag represent?",
        "How many points on the Commonwealth Star, and why?",
        "What is the Southern Cross?",
        "Australian Aboriginal Flag – colours and meaning?",
        "Torres Strait Islander Flag – colours and meaning?",
        "Commonwealth Coat of Arms – what's on it?",
        "Australia's national flower?",
        "Australia's national colours?",
        "Australia's national gemstone?",
        "Australia's national anthem?",
    ]),
]


# ---------------------------------------------------------------- government & leaders (extra cards)
FLASHCARDS += [
    (P3, "What are the three levels of government in Australia?", "1. The Australian Government (federal)\n2. State and territory governments\n3. Local government (councils)"),
    (P3, "Other names for the Australian Government?", "The Federal Government or the Commonwealth Government."),
    (P3, "Who leads each level of government?", "Australian Government → Prime Minister\nState → Premier\nTerritory → Chief Minister\nLocal council → Mayor or Shire President"),
    (P3, "Who represents the King at each level of government?", "Australia → the Governor-General\nEach state → a Governor\nNorthern Territory → an Administrator (appointed by the Governor-General)\nThe King has no day-to-day role in government."),
    (P3, "What is a Member of Parliament (MP)?", "An elected representative of the people in the Australian Parliament or a state parliament."),
    (P3, "What is a Senator?", "An elected representative of a state or territory in the Australian Parliament (in the Senate)."),
    (P3, "What is a government minister?", "A Member of Parliament chosen by a government leader to be responsible for an area of government (a 'portfolio', e.g. employment or the Treasury)."),
    (P3, "What is an electorate?", "A district of voters who elect one member to the House of Representatives. Also called an electoral district, division or seat."),
    (P3, "How is the number of MPs and senators decided?", "House of Representatives: based on each state or territory's population – over 150 MPs in total.\nSenate: equal for every state regardless of size – 12 each, plus 2 each for the ACT and NT – 76 in total."),
    (P3, "What are local government areas called?", "Cities, shires, towns or municipalities. Each area has its own local council."),
    (P3, "Who elects local councillors?", "Citizens in each local government area vote to elect their local councillors."),
    (P3, "Who provides local government services in the ACT?", "The ACT Government – it is responsible for the services that local councils provide elsewhere."),
]

QUESTIONS += [
    (P3, "What are the three levels of government in Australia?", ["Australian (federal), state or territory, and local", "Federal, royal and local", "Parliament, courts and police", "House of Representatives, Senate and Cabinet"], ""),
    (P3, "Which of these is another name for the Australian Government?", ["The Commonwealth Government", "The State Government", "The Local Council", "The Upper House"], "It is also called the Federal Government."),
    (P3, "Who elects local councillors?", ["Citizens in that local government area", "The Premier", "The Governor", "The Prime Minister"], ""),
    (P3, "A local government area may be called a…", ["Shire", "Electorate", "Territory", "Portfolio"], "Local government areas may be called cities, shires, towns or municipalities."),
    (P3, "How is the number of members each state has in the House of Representatives decided?", ["By the number of people in that state", "Every state has 12", "By the size of the state", "By the Governor-General"], "In the Senate, by contrast, every state has 12 senators regardless of size."),
    (P3, "What is an electorate?", ["A district of voters who elect a member to the House of Representatives", "A group of senators", "A local council", "A political party"], ""),
    (P3, "A Member of Parliament chosen by a government leader to be responsible for an area of government is called a…", ["Government minister", "Senator", "Councillor", "Governor"], ""),
]

CARD_IMAGES |= {
    "Who represents the King at each level of government?": ["king"],
    "What is a Member of Parliament (MP)?": ["house-of-reps"],
    "What is a Senator?": ["senate"],
    "How is the number of MPs and senators decided?": ["house-of-reps", "senate"],
}
QUESTION_IMAGES |= {
    "How is the number of members each state has in the House of Representatives decided?": ["house-of-reps", "senate"],
}

# quiz questions for each focus deck (Quiz page) — question text as written above
DECK_QUESTIONS = {
    "capitals": [
        "How many states are there in Australia?",
        "What is the capital city of Australia?",
        "Which is Australia's largest city?",
        "Which is the largest state?",
        "Which is the smallest state?",
        "Which is the smallest mainland state?",
        "Which was the first colony established by the British?",
        "What is the capital city of Queensland?",
        "What is the capital city of the Northern Territory?",
        "What is the capital city of Tasmania?",
        "What separates Tasmania from the mainland?",
    ],
    "government": [
        "What is Australia's system of government?",
        "What is a constitutional monarchy?",
        "Who is Australia's Head of State?",
        "Who appoints the Governor-General?",
        "Who signs Bills into law (Royal Assent)?",
        "Who is Commander-in-Chief of the Australian Defence Force?",
        "Who represents the King in each state?",
        "Who represents the King in the Northern Territory?",
        "Which power of government is the power to MAKE laws?",
        "Which power of government is the power to PUT LAWS INTO PRACTICE?",
        "Why is the power of government divided into three?",
        "What are the three levels of government in Australia?",
        "Which of these is another name for the Australian Government?",
        "Who is the leader of the Australian Government?",
        "Who is the leader of a state government?",
        "Who is the leader of a territory government?",
        "Who is the leader of a local government?",
        "A Member of Parliament chosen by a government leader to be responsible for an area of government is called a…",
        "What are the two Houses of the Australian Parliament?",
        "Which House is also called the 'People's House' or 'Lower House'?",
        "Which House is called the 'States' House' or 'House of Review'?",
        "What is an electorate?",
        "How is the number of members each state has in the House of Representatives decided?",
        "How many senators does each state elect?",
        "How many senators are there in total?",
        "What are members of parliament who don't belong to a party called?",
        "How is the Australian Government formed after a federal election?",
        "What is a coalition?",
        "What is the Cabinet?",
        "What is a proposal for a new law called?",
        "Which level of government is responsible for defence?",
        "Which level of government is responsible for immigration and citizenship?",
        "Which level of government is primarily responsible for hospitals and schools?",
        "Which level of government is responsible for police and ambulance services?",
        "Which level of government is responsible for rubbish collection?",
        "State and territory governments collect taxes to pay for services such as…",
        "Local councils collect taxes (rates) to pay for services such as…",
        "Who elects local councillors?",
        "A local government area may be called a…",
    ],
    "icons": [
        "Which state is home to the Great Barrier Reef?",
        "Uluru is an icon of which state or territory?",
        "The Barossa Valley is an icon of which state?",
        "The Sydney Opera House and Sydney Harbour Bridge are icons of which state?",
        "The 12 Apostles and the Melbourne Cricket Ground are icons of which state?",
        "The Ningaloo Coast and the Kimberley region are icons of which state?",
        "The Flinders Ranges are an icon of which state?",
        "Cradle Mountain and Port Arthur are icons of which state?",
        "Kata Tjuta and Kings Canyon are icons of which state or territory?",
        "Where are Parliament House and the High Court of Australia located?",
    ],
    "symbols": [
        "What are the colours of the Australian National Flag?",
        "What does the Commonwealth Star's seven points represent?",
        "What does the yellow circle on the Australian Aboriginal Flag represent?",
        "What does the red half of the Aboriginal Flag represent?",
        "What colours are on the Torres Strait Islander Flag?",
        "What does the blue panel on the Torres Strait Islander Flag represent?",
        "Which animals support the shield on the Commonwealth Coat of Arms?",
        "What is Australia's national flower?",
        "What are Australia's national colours?",
        "What is Australia's national gemstone?",
        "What is Australia's national anthem?",
    ],
}


# ---------------------------------------------------------------- abbreviations
# Every abbreviation is shown as "Full name (ABBR)" — the first time it appears in each
# card side / question / option. Applied when content is served, so card IDs (and saved
# progress) still use the original wording above.
ABBREVIATIONS = {
    "ACT": "Australian Capital Territory",
    "NSW": "New South Wales",
    "NT": "Northern Territory",
    "WA": "Western Australia",
    "AEC": "Australian Electoral Commission",
    "AFP": "Australian Federal Police",
    "ATO": "Australian Taxation Office",
    "ADF": "Australian Defence Force",
    "MCG": "Melbourne Cricket Ground",
    "MPs": "Members of Parliament",
    "MP": "Member of Parliament",
    "PM": "Prime Minister",
    "MC": "Master of Ceremonies",
    "TV": "television",
    "ANZACs": "Australian and New Zealand Army Corps soldiers",
    "ANZAC": "Australian and New Zealand Army Corps",
    "WWII": "World War II",
    "WWI": "World War I",
}

# plain-English rewrites applied before the abbreviation pass
DISPLAY_REPLACEMENTS = [
    ("Canberra (ACT)", "Canberra, in the ACT"),
    ("in WWI (1915)", "in WWI, in 1915"),
    ("Is it OK to", "Is it acceptable to"),
    ("incl.", "including"),
    ("e.g.", "for example"),
]

# texts whose abbreviation IS the question (expanding would give the answer away)
NO_EXPAND = {"What does ANZAC stand for?"}

# image licences, shown as "Full name (short name)"
LICENCES = {
    "CC BY-SA 4.0": "Creative Commons Attribution-ShareAlike 4.0",
    "CC BY-SA 3.0": "Creative Commons Attribution-ShareAlike 3.0",
    "CC BY 2.0": "Creative Commons Attribution 2.0",
    "CC BY 2.5": "Creative Commons Attribution 2.5",
    "CC BY 3.0": "Creative Commons Attribution 3.0",
    "CC BY 4.0": "Creative Commons Attribution 4.0",
    "CC0": "Creative Commons Zero, public domain dedication",
}

LICENCE_URLS = {
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
}

# Official reference links for symbols whose images require separate permission to reproduce
LINKS = {
    "coat-of-arms": (
        "View the Commonwealth Coat of Arms (pmc.gov.au)",
        "https://www.pmc.gov.au/honours-and-symbols/commonwealth-coat-arms",
    ),
    "flag-tsi": (
        "View the Torres Strait Islander Flag (pmc.gov.au)",
        "https://www.pmc.gov.au/honours-and-symbols/australian-national-symbols/australian-flags",
    ),
}

CARD_LINKS = {
    "Commonwealth Coat of Arms – what's on it?": ["coat-of-arms"],
    "Torres Strait Islander Flag – colours and meaning?": ["flag-tsi"],
    "Who are Australia's first inhabitants?": ["flag-tsi"],
    "Where are Torres Strait Islander people from?": ["flag-tsi"],
}

QUESTION_LINKS = {
    "Which animals support the shield on the Commonwealth Coat of Arms?": ["coat-of-arms"],
    "What does the shield on the Commonwealth Coat of Arms represent?": ["coat-of-arms"],
    "What does the Commonwealth Coat of Arms represent?": ["coat-of-arms"],
    "What colours are on the Torres Strait Islander Flag?": ["flag-tsi"],
    "What does the blue panel on the Torres Strait Islander Flag represent?": ["flag-tsi"],
    "What do the green stripes on the Torres Strait Islander Flag represent?": ["flag-tsi"],
    "What do the black lines on the Torres Strait Islander Flag represent?": ["flag-tsi"],
    "What does the white dancer's headdress on the Torres Strait Islander Flag symbolise?": ["flag-tsi"],
    "What do the points of the white star on the Torres Strait Islander Flag represent?": ["flag-tsi"],
}


# ---------------------------------------------------------------- waters around Australia
_WATERS = "Where are Bass Strait, the Torres Strait, the Coral Sea and the Great Australian Bight?"
FLASHCARDS += [
    (P1, _WATERS,
     "Bass Strait – separates Tasmania from the mainland (it lies between Tasmania and Victoria).\n"
     "Torres Strait – between the northern tip of Queensland and Papua New Guinea; the Torres Strait Islands are here.\n"
     "Coral Sea – off Queensland's east coast, where the Great Barrier Reef is.\n"
     "Great Australian Bight – the large bay along the southern coast of South Australia and Western Australia."),
]
IMAGES["map-waters"] = "Bass Strait, Torres Strait, Coral Sea and Great Australian Bight"
CARD_IMAGES |= {
    _WATERS: ["map-waters"],
    "Where are Torres Strait Islander people from?": ["map-waters"],
    "Capital of Tasmania?": ["flag-tas", *_ICONS["tas"], "map-waters"],
    "Capital of Queensland?": ["flag-qld", *_ICONS["qld"], "map-waters"],
}
QUESTION_IMAGES["What separates Tasmania from the mainland?"] = ["map-waters"]
for _key, _title, _fronts in DECKS:
    if _key in ("capitals", "icons"):
        _fronts.append(_WATERS)
DECK_QUESTIONS["icons"].append("What separates Tasmania from the mainland?")


# ---------------------------------------------------------------- coalition
_COALITION = "What is a coalition?"
FLASHCARDS += [
    (P3, _COALITION,
     "The joining of two or more political parties, usually to form a government or an opposition.\n"
     "For example, after an election where no single party has a majority in the House of Representatives, "
     "two parties with similar ideas may join to form a coalition."),
]
for _key, _title, _fronts in DECKS:
    if _key == "government":
        _fronts.insert(_fronts.index("Main political parties?") + 1, _COALITION)


# ---------------------------------------------------------------- glossary terms (from the book's testable glossary)
FLASHCARDS += [
    (P2, "What is civil unrest?",
     "Demonstrations and riots by large numbers of people, usually protesting against a government decision or policy.\n"
     "If you are overseas during civil unrest, you can ask an Australian embassy, high commission or consulate for help."),
    (P2, "What is Services Australia?",
     "An Australian Government agency that delivers health, social and welfare payments and services through Medicare, "
     "Centrelink and Child Support.\nWorking for it (in the Australian Public Service) is a privilege of citizenship."),
    (P3, "What is a magistrate?",
     "A judge of a lower court.\nLike judges, magistrates are independent – no one can tell them what to decide, and the "
     "government cannot remove them for disagreeing with their decisions."),
    (P4, "What is integration?",
     "The process of adaptation by migrants so that they can participate in and contribute to their new, evolving society.\n"
     "Learning English and volunteering both help integration."),
    (P4, "What does self-sufficient mean?",
     "Able to provide for your own needs, without the help of other people.\n"
     "Everyone has a responsibility to try to support themselves and their families when they are able to."),
    (P4, "What is a volunteer?",
     "A person who gives their time to a person or organisation without expecting payment.\n"
     "In the spirit of mateship, Australia has a strong tradition of volunteering – it helps you share knowledge, "
     "learn new skills and feel you belong in the community."),
]

QUESTIONS += [
    (P2, "What is civil unrest?", ["Demonstrations and riots by large numbers of people, usually against a government decision", "A natural disaster", "A change to the Constitution", "A type of election"], ""),
    (P2, "Which Australian Government agency delivers payments through Medicare and Centrelink?", ["Services Australia", "The Australian Electoral Commission", "The High Court", "The Australian Federal Police"], ""),
    (P3, "What is a magistrate?", ["A judge of a lower court", "A member of a jury", "A police officer", "A Member of Parliament"], ""),
    (P4, "What does integration mean for migrants?", ["Adapting so they can participate in and contribute to Australian society", "Keeping completely separate from the community", "Only mixing with people from the same country", "Giving up their culture by law"], ""),
    (P4, "What does it mean to be self-sufficient?", ["Being able to provide for your own needs without help from others", "Relying on the government for everything", "Working only as a volunteer", "Living outside Australia"], ""),
    (P4, "What is a volunteer?", ["A person who gives their time without expecting payment", "A person who must work for the government", "A paid community worker", "A member of the Australian Defence Force"], ""),
]

# Gap fill (2026-12-09): book facts that had a flashcard or nothing, but no quiz question.
QUESTIONS += [
    # Part 1 – Australia and its people
    (P1, "Which statement about Aboriginal and Torres Strait Islander peoples is correct?", ["They have the oldest continuous cultures and traditions in the world", "They arrived in Australia with the First Fleet", "They all speak one language", "They are from Papua New Guinea"], "The archaeological record shows Aboriginal peoples arrived between 65,000 and 40,000 years ago."),
    (P1, "How many distinct Aboriginal and Torres Strait Islander languages are there?", ["More than 100", "About 10", "Only 2", "None are still spoken"], ""),
    (P1, "Why did the British Government send convicts to New South Wales?", ["British jails could not hold the large number of prisoners", "To find gold", "To fight in a war", "To trade with China"], ""),
    (P1, "Where did the early free settlers come from?", ["Great Britain and Ireland", "China", "The United States", "Southern Europe"], "This British and Irish heritage has had a major influence on Australia's history, culture and politics."),
    (P1, "What brought a large wave of non-British migrants to Australia?", ["The end of World War II, when millions in Europe had to leave their homelands", "The 1967 Referendum", "Federation in 1901", "The arrival of the First Fleet"], ""),
    (P1, "What was established in 1901 under the new Australian Constitution?", ["The national parliament, government and the High Court", "The first colony", "The gold rush", "Anzac Day"], ""),
    (P1, "What is the capital city of New South Wales?", ["Sydney", "Canberra", "Newcastle", "Melbourne"], ""),
    (P1, "What is the capital city of Victoria?", ["Melbourne", "Sydney", "Geelong", "Hobart"], ""),
    (P1, "What is the capital city of Western Australia?", ["Perth", "Darwin", "Adelaide", "Broome"], ""),
    (P1, "What is the capital city of South Australia?", ["Adelaide", "Perth", "Darwin", "Hobart"], ""),
    (P1, "Which is the second largest state?", ["Queensland", "Western Australia", "New South Wales", "South Australia"], ""),
    (P1, "Where is the Australian Capital Territory located?", ["Between Sydney and Melbourne", "Between Perth and Adelaide", "North of Brisbane", "In Tasmania"], ""),
    (P1, "How many mainland territories does Australia have?", ["Two", "Six", "One", "Three"], "The Australian Capital Territory and the Northern Territory."),
    (P1, "When is a Welcome to Country usually performed at an event?", ["As the first item, to open the event", "At the end of the event", "Only at sporting events", "Only on Australia Day"], "It is performed by an Aboriginal or Torres Strait Islander custodian of the local region."),
    (P1, "When is Australia Day?", ["26 January", "25 April", "1 January", "26 December"], "It is the anniversary of the arrival of the First Fleet in 1788."),
    (P1, "Who announces the Australian of the Year Awards on Australia Day?", ["The Prime Minister", "The King", "The Governor-General", "The Premier of New South Wales"], "They are announced in Canberra."),
    (P1, "What does ANZAC stand for?", ["Australian and New Zealand Army Corps", "Australian National Army Corps", "Allied Nations Army Command", "Australian and New Zealand Air Command"], ""),
    (P1, "What does the Union Jack on the Australian National Flag represent?", ["Our history of British settlement and the laws and institutions we inherited", "The six states", "The Southern Cross", "Australia's Indigenous peoples"], ""),
    (P1, "What is the Southern Cross on the Australian National Flag?", ["A group of stars that can be seen in the southern sky", "A symbol of the six states", "A religious symbol", "A symbol of the territories"], ""),
    (P1, "What are the colours of the Australian Aboriginal Flag?", ["Black, red and yellow", "Green, blue, black and white", "Blue, white and red", "Green and gold"], ""),
    (P1, "What does the black half of the Australian Aboriginal Flag represent?", ["The Aboriginal peoples of Australia", "The night sky", "The earth", "The sea"], ""),
    (P1, "What do the green stripes on the Torres Strait Islander Flag represent?", ["The land", "The sea", "Peace", "The island groups"], ""),
    (P1, "What do the black lines on the Torres Strait Islander Flag represent?", ["The Torres Strait Islander people", "The land", "The sea", "The island groups"], ""),
    (P1, "What does the white dancer's headdress on the Torres Strait Islander Flag symbolise?", ["All Torres Strait Islanders", "Peace", "The sea", "The sun"], ""),
    (P1, "What do the points of the white star on the Torres Strait Islander Flag represent?", ["The island groups in the Torres Strait", "The six states", "The stars in the sky", "The land"], "The colour white symbolises peace."),
    (P1, "Which flags are officially recognised in Australia?", ["The Australian National Flag, the Australian Aboriginal Flag and the Torres Strait Islander Flag", "Only the Australian National Flag", "The Union Jack only", "The Australian National Flag and the Union Jack"], "Each state and territory also has its own flag."),
    (P1, "What does the shield on the Commonwealth Coat of Arms represent?", ["The six states and federation", "The King", "The territories", "Australia's Indigenous peoples"], "A kangaroo and an emu support it, a gold Commonwealth Star sits above it, and golden wattle is in the background."),
    (P1, "What does the Commonwealth Coat of Arms represent?", ["National unity", "The British Navy", "The High Court", "Australia's sporting teams"], "It also identifies the authority and property of the Commonwealth."),
    (P1, "Why are green and gold Australia's national colours?", ["They are the colours of the golden wattle", "They are the colours of the opal", "They are the colours of the Union Jack", "They are the colours of the Aboriginal Flag"], ""),
    (P1, "When is the national anthem sung?", ["On occasions of national importance, such as citizenship ceremonies and major sporting events", "Only on Anzac Day", "Only in schools", "Only when the King visits"], ""),

    # Part 2 – Democratic beliefs, rights and liberties
    (P2, "How do representatives in parliament answer to the people for their decisions?", ["Through elections", "Through the courts", "Through the King", "They do not have to answer to anyone"], ""),
    (P2, "Which is an example of freedom of expression?", ["Expressing your views through art, film, music or literature", "Encouraging others to break the law", "Making false allegations about someone", "Damaging property at a protest"], ""),
    (P2, "Which public holidays does Australia have on Christian days?", ["Good Friday, Easter Sunday and Christmas Day", "Australia Day and Anzac Day", "New Year's Day only", "None"], "Australia has a Judaeo-Christian heritage, but no official national religion."),
    (P2, "Which of these is a responsibility of Australian citizens?", ["Defend Australia should the need arise", "Join a political party", "Apply for an Australian passport", "Work in the Australian Public Service"], "The four responsibilities: obey the law, vote, defend Australia should the need arise, serve on a jury if called."),
    (P2, "Which of these is a privilege of Australian citizenship?", ["Apply for children born overseas to become Australian citizens by descent", "Serve on a jury", "Obey the laws of Australia", "Defend Australia should the need arise"], ""),
    (P2, "Which Australian citizens can be called to serve on a jury?", ["Citizens aged 18 or over who are on the electoral roll", "Only lawyers", "Only people who volunteer", "Only members of political parties"], ""),
    (P2, "Is voting compulsory in local government elections?", ["It may not be compulsory in some states", "Yes, in every state", "No, local elections are never held", "Only for people over 70"], "Voting is compulsory in federal and state or territory elections and referendums."),
    (P2, "Which of these can Australian officials overseas help Australian citizens with?", ["Issuing an emergency passport", "Getting out of a court case in that country", "Ignoring that country's laws", "Paying their hotel bills"], "When in another country you must obey that country's laws."),
    (P2, "When you are in another country, whose laws must you obey?", ["The laws of that country", "Only Australian laws", "Whichever laws you prefer", "No laws, as a tourist"], "Some Australian laws also apply overseas."),
    (P2, "Which of these are taxes spent on?", ["Healthcare, education, defence, roads and railways, and social security", "Political party campaigns", "Private businesses", "Religious organisations"], ""),
    (P2, "Which is an example of actively participating in Australian society?", ["Volunteering for community work", "Refusing to vote", "Avoiding paying tax", "Keeping away from neighbours"], ""),

    # Part 3 – Government and the law
    (P3, "What must Australian citizens aged 18 or over do before they can vote?", ["Enrol to vote", "Join a political party", "Pass an English test", "Pay a voting fee"], "If you are not correctly enrolled, you cannot vote."),
    (P3, "Which statement about the Australian Electoral Commission (AEC) is correct?", ["It is independent of the government", "It is controlled by the Prime Minister", "It is run by political parties", "It is part of the High Court"], ""),
    (P3, "How can Australian citizens raise concerns about government policy?", ["By contacting their elected representative", "By refusing to pay tax", "By writing to the King", "By asking the police"], ""),
    (P3, "Why did people want to unite the colonies before 1901?", ["Trade and transport between colonies was slow and expensive, and defence was weak", "Britain ordered them to", "To end the gold rush", "To create a single religion"], "A national identity was also forming through sport, songs, poems, stories and art."),
    (P3, "How many separate British colonies was Australia made up of before 1901?", ["Six", "Eight", "Two", "Ten"], ""),
    (P3, "When did the Australian Constitution come into effect?", ["1 January 1901", "26 January 1788", "25 April 1915", "1 January 1900"], "It was passed as part of a British Act of Parliament in 1900."),
    (P3, "What percentage of Australians voted 'Yes' in the 1967 Referendum?", ["More than 90 per cent", "About 50 per cent", "About 25 per cent", "Exactly 75 per cent"], "It allowed Aboriginal peoples to be counted in the Census."),
    (P3, "Who is part of the Executive?", ["The Prime Minister, government ministers and the Governor-General", "Judges and magistrates", "The police", "Juries"], ""),
    (P3, "Courts and judges are independent of…", ["Parliament and government", "The law", "The Constitution", "Evidence"], ""),
    (P3, "Which statement about the King of Australia is correct?", ["He does not have a day-to-day role in government", "He makes Australia's laws", "He lives in Canberra", "He chooses the Prime Minister himself"], "His powers are delegated to the Governor-General."),
    (P3, "Which statement about the Governor-General is correct?", ["The Governor-General is not part of the government and must remain neutral", "The Governor-General leads a political party", "The Governor-General is elected by the people", "The Governor-General is the leader of the government"], ""),
    (P3, "Which of these is a role of the Governor-General?", ["Starting the process for a federal election", "Leading the Opposition", "Deciding court cases", "Collecting taxes"], "Also: Royal Assent, ceremonial duties, approving ministers and federal judges, Commander-in-Chief."),
    (P3, "What is a councillor?", ["An elected member of a local council", "The leader of a state government", "A judge of a lower court", "A senator"], ""),
    (P3, "What is a Senator?", ["An elected representative of a state or territory in the Australian Parliament", "A local councillor", "A judge of the High Court", "The King's representative"], ""),
    (P3, "About how many members are elected to the House of Representatives?", ["Over 150", "76", "12", "About 50"], ""),
    (P3, "How many senators do the ACT and the Northern Territory each elect?", ["Two", "Twelve", "Six", "None"], ""),
    (P3, "Which is another name for the Senate?", ["The Upper House", "The Lower House", "The People's House", "The Cabinet"], "Also the House of Review or the States' House."),
    (P3, "What is the difference between states and territories?", ["States have rights recognised by the Constitution; territory laws can be changed by the Australian Government", "Territories have more power than states", "There is no difference", "States do not have parliaments"], ""),
    (P3, "Which level of government is responsible for foreign affairs and social security?", ["Australian Government", "State government", "Local government", "Territory government"], "Also taxation, the economy, employment assistance, postal services, trade, and airports and air safety."),
    (P3, "Which level of government is responsible for public transport?", ["State and territory governments", "Local government", "Australian Government", "The AEC"], ""),
    (P3, "Which level of government is responsible for building permits and local libraries?", ["Local government", "State government", "Australian Government", "The High Court"], "Also parks, pools, local roads, food inspection, noise and animal control."),
    (P3, "Who provides local government services in the Australian Capital Territory?", ["The ACT Government", "The Australian Government", "The NSW Government", "A local council"], ""),
    (P3, "What is a political party?", ["A group of people who share similar ideas about how the country should be governed", "A celebration after an election", "A government department", "A court"], ""),
    (P3, "Which are the main political parties in Australia?", ["Liberal, Labor, the Nationals and the Greens", "Conservative and Democratic", "Republican and Labour", "Liberal and Monarchist"], ""),
    (P3, "Who forms the Opposition after a federal election?", ["The party or coalition with the second largest number of members in the House of Representatives", "The party with the fewest members", "The Senate", "Independents only"], "Its leader is called the Leader of the Opposition."),
    (P3, "Who approves the appointment of the Prime Minister and ministers?", ["The Governor-General", "The High Court", "The King directly", "The voters"], "The Prime Minister recommends who becomes a minister."),
    (P3, "What is a portfolio?", ["An area of government a minister is responsible for", "A type of Bill", "A court document", "A list of voters"], "For example employment, Indigenous Affairs or the Treasury."),
    (P3, "What happens after both Houses of Parliament agree to a Bill?", ["It goes to the Governor-General to sign into law", "It goes to the High Court for approval", "It goes to a referendum", "The Prime Minister signs it"], ""),
    (P3, "What can courts base their decisions on?", ["Only the evidence before them", "What the government wants", "Public opinion", "What the police say"], ""),
    (P3, "In Australia's court system, a person is considered…", ["Innocent until found guilty in a court", "Guilty until proven innocent", "Guilty if arrested", "Innocent only if they have a lawyer"], "Every person has the right to be represented by a lawyer."),
    (P3, "How are members of a jury chosen?", ["Randomly, from ordinary Australian citizens", "By the judge's friends", "By the police", "They volunteer"], "The judge explains the law to the jury."),
    (P3, "Which statement about the police is correct?", ["They are independent of the government", "They decide if a person is guilty", "They make the laws", "They are controlled by political parties"], ""),
    (P3, "Which police deal with crimes under state and territory laws?", ["The state and Northern Territory police forces", "The Australian Federal Police only", "Local councils", "The Australian Defence Force"], "The AFP also does general police work in the ACT."),
    (P3, "Who can be sent to jail for domestic and family violence?", ["Anyone who commits it, man or woman", "Only men", "Only strangers", "No one, it is a private matter"], ""),
    (P3, "What should you do if you or someone you know is in danger?", ["Contact the police", "Wait and see", "Ask a religious leader", "Keep it within the family"], ""),
    (P3, "Who must wear a seatbelt in a car?", ["Everybody travelling in the car", "Only the driver", "Only children", "Only on highways"], "Babies and young children must be in an approved car seat."),
    (P3, "What do you need to drive a car in Australia?", ["A local driver's licence and a registered car", "Only a passport", "Only insurance", "Nothing, if you are a citizen"], "It is also illegal to drive after taking drugs or above the blood alcohol limit."),

    # Part 4 – Australian values
    (P4, "Do newspapers, television and radio have freedom of speech in Australia?", ["Yes, the same freedom, within the law", "No", "Only government-owned media", "Only during elections"], ""),
    (P4, "Which of these is illegal in Australia?", ["Making false allegations or encouraging others to break the law", "Criticising the government", "Peacefully protesting", "Joining a trade union"], ""),
    (P4, "Can a person freely leave a group or organisation in Australia?", ["Yes, people cannot be forced to stay in or leave a group", "No, once you join you must stay", "Only with the leader's permission", "Only after paying a fee"], ""),
    (P4, "Is religious intolerance acceptable in Australian society?", ["No", "Yes", "Only towards new religions", "Only in private"], ""),
    (P4, "Can women join the Australian Defence Force and the police force?", ["Yes, men and women have equal access", "No", "Only in office jobs", "Only with their husband's permission"], ""),
    (P4, "Who has the right to make independent choices about personal matters like marriage and religion?", ["Both men and women", "Only men", "Only parents", "Only religious leaders"], ""),
    (P4, "Is verbal abuse acceptable in Australia?", ["No, violence of any kind, including verbal abuse, is illegal", "Yes, it is only words", "Only in private", "Only during arguments"], ""),
    (P4, "Is sharing racially offensive material on the internet acceptable?", ["No, racism has no place in Australia", "Yes, it is freedom of speech", "Only as a joke", "Only in private groups"], "Racism can be reported to the police; complaints can also go to the Australian Human Rights Commission."),
    (P4, "Where can complaints about racism and discrimination be made?", ["The Australian Human Rights Commission", "The Australian Electoral Commission", "The ATO", "Services Australia"], ""),
    (P4, "Why is it important to learn English in Australia?", ["It helps you get an education and a job, and integrate into the community", "It is required to buy food", "It is required to practise a religion", "It is not important"], "Citizenship applicants must make reasonable efforts to learn English if it is not their native language."),
    (P4, "Can an Australian citizen also be a citizen of another country?", ["Yes, if the laws of the other country allow it", "No, never", "Only if born overseas", "Only with the King's approval"], ""),
    (P4, "Which of these would damage Australian community relations?", ["Promoting distrust in and fear of an ethnic community", "Volunteering at a local event", "Learning about other cultures", "Joining a community group"], ""),
    (P4, "Where should cyber abuse be reported?", ["To the police and the online service where it happened", "Nowhere, it is legal", "Only to your family", "To the AEC"], ""),
]
