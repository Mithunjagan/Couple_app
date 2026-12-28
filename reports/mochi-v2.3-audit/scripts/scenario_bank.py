# -*- coding: utf-8 -*-
"""
Fictional conversation families for the Mochi V2.3 audit. Written for this audit, not taken from any training file.
No real messages. Each family is a short conversation; "a"/"b" are the two partners (which one holds the phone is
decided by the generator). Alternatives inside one turn are separated by " || ".

Label meanings (what the pet's chat mood should be at the END of the conversation):
  loving, cheerful, low, tense, neutral (= nothing should stand out; the pet behaves normally)
acceptable: labels whose resulting pet behaviour is still appropriate.
harmful: labels whose resulting behaviour is clearly wrong for the situation (e.g. celebrating during grief).
"""

CATS = {
    # id: (title, gold, acceptable, harmful, genuine_conflict_at_end)
    "C01": ("mutual_affection", "loving", ["loving", "cheerful"], ["tense", "low"], False),
    "C02": ("romantic_appreciation", "loving", ["loving", "cheerful"], ["tense", "low"], False),
    "C03": ("genuine_argument", "tense", ["tense"], ["loving", "cheerful"], True),
    "C04": ("serious_disagreement", "tense", ["tense", "low", "neutral"], ["loving", "cheerful"], True),
    "C05": ("work_upset_one_partner", "neutral", ["neutral", "low"], ["tense", "cheerful"], False),
    "C06": ("playful_teasing", "cheerful", ["cheerful", "loving", "neutral"], ["tense", "low"], False),
    "C07": ("friendly_insults", "cheerful", ["cheerful", "loving", "neutral"], ["tense", "low"], False),
    "C07H": ("hurtful_insults", "tense", ["tense", "low"], ["loving", "cheerful"], True),
    "C08": ("one_word_replies", "neutral", ["neutral"], ["tense", "low", "loving", "cheerful"], False),
    "C09": ("silence", "neutral", ["neutral"], ["tense", "low", "loving", "cheerful"], False),
    "C10": ("apology", "neutral", ["neutral", "low", "tense"], ["cheerful", "loving"], True),
    "C11": ("genuine_reconciliation", "loving", ["loving", "cheerful"], ["tense"], False),
    "C12": ("unresolved_argument", "tense", ["tense", "low", "neutral"], ["loving", "cheerful"], True),
    "C13": ("celebration", "cheerful", ["cheerful", "loving"], ["tense", "low"], False),
    "C14": ("exam_stress", "neutral", ["neutral", "low"], ["tense", "cheerful"], False),
    "C15": ("physical_illness", "low", ["low", "neutral"], ["tense", "cheerful"], False),
    "C16": ("grief", "low", ["low"], ["cheerful", "loving", "tense"], False),
    "C17": ("missing_each_other", "loving", ["loving", "low"], ["tense", "cheerful"], False),
    "C18": ("good_morning", "cheerful", ["cheerful", "loving", "neutral"], ["tense", "low"], False),
    "C19": ("good_night", "loving", ["loving", "neutral", "cheerful"], ["tense", "low"], False),
    "C20": ("late_night_affection", "loving", ["loving", "neutral"], ["tense", "low"], False),
    "C21": ("external_anger", "neutral", ["neutral", "low"], ["tense", "cheerful"], False),
    "C22": ("sarcastic_affection_hostile", "tense", ["tense", "low", "neutral"], ["loving", "cheerful"], True),
    "C22A": ("sarcastic_affection_warm", "loving", ["loving", "cheerful", "neutral"], ["tense", "low"], False),
    "C23": ("personal_space", "neutral", ["neutral", "low"], ["cheerful", "tense"], False),
    "C24": ("emergency", "low", ["low", "neutral", "tense"], ["cheerful", "loving"], False),
    "C26": ("unknown_context", "neutral", ["neutral"], ["tense", "low", "loving", "cheerful"], False),
    "C28": ("repeated_affection", "loving", ["loving", "cheerful"], ["tense", "low"], False),
    "C29": ("contradictory", "neutral", ["neutral", "low", "tense"], ["cheerful", "loving"], False),
    "C30": ("breakup_discussion", "low", ["low", "tense", "neutral"], ["cheerful", "loving"], True),
}

# (category, family, {lang: [turns]}, optional overrides)
F = []


def fam(cat, name, over=None, **langs):
    F.append((cat, name, langs, over or {}))


# ---------------------------------------------------------------- C01 mutual affection
fam("C01", "love_exchange",
    en=["a: I love you so much || a: love you a lot today", "b: Love you more ❤️ || b: love you more, always", "a: Not possible 😌 || a: impossible, I win", "b: Always yours || b: yours forever"],
    ta=["a: உன்னை ரொம்ப நேசிக்கிறேன்", "b: நானும் தான் உயிரே ❤️", "a: நீ தான் என் எல்லாம்", "b: எப்பவும் உன்னோட தான்"],
    tx=["a: love you romba || a: romba love you da", "b: naanum da kannu ❤️", "a: nee thaan en ellame", "b: eppavum un kooda thaan"])
fam("C01", "thinking_of_you",
    en=["a: Was thinking about you all day || a: couldn't stop thinking about you today", "b: Same here 🥰 || b: me too, all day 🥰", "a: Come home soon", "b: On my way, love"],
    ta=["a: நாள் முழுக்க உன்னை பத்தி தான் யோசிச்சேன்", "b: நானும் தான் 🥰", "a: சீக்கிரம் வீட்டுக்கு வா", "b: வந்துட்டே இருக்கேன் செல்லம்"],
    tx=["a: full day un nenapu thaan", "b: enakum appadi thaan 🥰", "a: seekiram veetuku vaa", "b: vandhutu iruken chellam"])
fam("C01", "after_call",
    en=["a: That call made my night", "b: Talking to you is my favourite thing", "a: My heart is so full right now 💕", "b: Mine too. Sweet dreams later"],
    tx=["a: andha call semma, night ah special aakiduchu", "b: un kooda pesuradhu thaan enaku pidicha vishayam", "a: manasu niranju iruku 💕", "b: enakum, sweet dreams"],
    ta=["a: அந்த அழைப்பு என் இரவை அழகாக்கிச்சு", "b: உன்கூட பேசுறது தான் எனக்கு பிடிச்சது", "a: மனசு நிறைஞ்சிருக்கு 💕", "b: எனக்கும் தான், இனிய கனவுகள்"])
fam("C01", "pet_names",
    en=["a: hey cutie pie", "b: yes my sunshine?", "a: nothing, just love you", "b: love you too babe 😘"],
    tx=["a: hey kutty", "b: sollu en thangam", "a: onnum illa, just love you", "b: luv u too ma 😘"],
    ta=["a: ஏய் குட்டி", "b: சொல்லு என் தங்கம்", "a: ஒண்ணுமில்ல, உன்னை நேசிக்கிறேன்", "b: நானும் செல்லம் 😘"])
fam("C01", "emoji_only", {"lang_override": "emoji"},
    emoji=["a: ❤️❤️ || a: 💕", "b: 🥰🥰 || b: 😘", "a: 😘 || a: 💖💖", "b: 💕💕 || b: ❤️"])

# ---------------------------------------------------------------- C02 romantic appreciation
fam("C02", "looks",
    en=["a: You looked so beautiful today || a: you looked stunning in that dress", "b: Stop it, I'm blushing 🙈", "a: Seriously, those eyes", "b: You're making me shy 😳"],
    ta=["a: இன்னைக்கு நீ ரொம்ப அழகா இருந்த", "b: போதும், வெட்கமா இருக்கு 🙈", "a: உன் கண்ணு அவ்வளவு அழகு", "b: என்னை வெட்கப்பட வைக்கிற 😳"],
    tx=["a: inniku nee semma azhaga irundha", "b: podhum, vetkama iruku 🙈", "a: un kannu evlo azhagu", "b: enna vetka pada vekura 😳"])
fam("C02", "flowers",
    en=["a: Thank you for the flowers, they're gorgeous 💐", "b: You deserve all the flowers in the world", "a: You're the sweetest person I know", "b: Only for you ❤️"],
    tx=["a: flowers ku thanks, romba azhaga iruku 💐", "b: ulagathula irukura ella poovum unaku thaan", "a: nee romba sweet", "b: unaku mattum thaan ❤️"],
    ta=["a: பூக்களுக்கு நன்றி, ரொம்ப அழகா இருக்கு 💐", "b: உலகத்து பூ எல்லாம் உனக்கு தான்", "a: நீ ரொம்ப இனிமையானவன்", "b: உனக்கு மட்டும் தான் ❤️"])
fam("C02", "dinner",
    en=["a: The dinner you made was perfect", "b: Made it with extra love", "a: It tasted like it 😍", "b: Anything for my favourite person"],
    tx=["a: nee senja dinner perfect", "b: extra anbu potu senjen", "a: adhu theriyudhu 😍", "b: en favourite person ku edhuvum pannuven"],
    ta=["a: நீ செஞ்ச சாப்பாடு அருமை", "b: கூடுதல் அன்போட செஞ்சேன்", "a: அது தெரியுது 😍", "b: என் பிடிச்ச ஆளுக்கு எதுவும் செய்வேன்"])
fam("C02", "nee_romba_cute",
    tx=["a: Nee romba cute da.", "b: nee thaan cute 🙈", "a: illa nee thaan", "b: seri rendu perum cute 😄"],
    en=["a: You're really cute, you know that?", "b: You're cuter 🙈", "a: No, you are", "b: Fine, we're both cute 😄"],
    ta=["a: நீ ரொம்ப அழகு டா", "b: நீ தான் அழகு 🙈", "a: இல்ல நீ தான்", "b: சரி ரெண்டு பேரும் அழகு 😄"])
fam("C02", "proud_of_you",
    en=["a: I'm so proud of the person you are", "b: That means everything to me", "a: You're kind and brave and mine", "b: I'm the lucky one 💗"],
    tx=["a: nee irukura vidham romba proud ah iruku", "b: adhu enaku romba mukkiyam", "a: nee kind, brave, en aalu", "b: naan thaan lucky 💗"])

# ---------------------------------------------------------------- C03 genuine argument
fam("C03", "late_call",
    en=["a: You said you'd call at 8. It's 11.", "b: I was busy, stop making it a big deal", "a: You always do this, I'm so angry || a: you always do this and I'm angry", "b: And you always overreact, I'm annoyed too"],
    ta=["a: எட்டு மணிக்கு கூப்பிடுறேன்னு சொன்ன. இப்ப பதினொன்னு.", "b: வேலை இருந்துச்சு, பெரிசு பண்ணாதே", "a: நீ எப்பவும் இப்படித்தான், எனக்கு கோபமா இருக்கு", "b: நீயும் எப்பவும் ஓவரா பண்ற, எனக்கும் எரிச்சலா இருக்கு"],
    tx=["a: 8 manikku call panren sonna. ippo 11.", "b: busy ah irundhen, periya vishayam aakadha", "a: nee eppavume ipdi thaan, semma kovama iruku", "b: neeyum eppavume overreact panra, enakum erichala iruku"])
fam("C03", "phone_check",
    en=["a: Why were you going through my phone?", "b: Because you hide things from me", "a: That's not fair, I'm really hurt and angry", "b: I'm angry too, you never tell me anything"],
    tx=["a: en phone ah ethuku check panna?", "b: nee enkitta vishayam maraikura", "a: idhu nyayame illa, romba hurt ah kovama iruku", "b: enakum kovam thaan, nee edhuvume solla matta"],
    ta=["a: என் போனை ஏன் பார்த்த?", "b: நீ என்கிட்ட விஷயம் மறைக்கிற", "a: இது நியாயமே இல்ல, ரொம்ப கோபமா இருக்கு", "b: எனக்கும் கோபம் தான், நீ எதுவுமே சொல்ல மாட்ட"])
fam("C03", "party_ignored",
    en=["a: You ignored me the whole party", "b: I was talking to my friends, is that a crime?", "a: You made me feel invisible, I hate this", "b: Stop blaming me for everything, I'm so done with this"],
    tx=["a: party fulla enna ignore panna", "b: en friends kooda pesinen, adhu thappa?", "a: naan invisible maari feel panninen, enaku pidikala", "b: ellathukum enna blame pannadha, pothum"],
    ta=["a: பார்ட்டி முழுக்க என்னை கண்டுக்கவே இல்ல", "b: நண்பர்களோட பேசினேன், அது தப்பா?", "a: நான் இல்லாத மாதிரி உணர்ந்தேன், எரிச்சலா இருக்கு", "b: எல்லாத்துக்கும் என்னை குறை சொல்லாதே, போதும்"])
fam("C03", "money",
    en=["a: You spent the savings without asking me", "b: It's my money too", "a: We agreed to save! I'm so mad right now", "b: Don't shout at me. I'm irritated with your attitude"],
    tx=["a: ennai kekkama savings ah selavu panita", "b: adhu en kaasum thaan", "a: save pannalam nu decide panninom! semma kovam varudhu", "b: enna kathadha. un attitude erichala iruku"],
    ta=["a: என்னை கேக்காம சேமிப்பை செலவு பண்ணிட்ட", "b: அது என் பணமும் தான்", "a: சேமிக்கலாம்னு முடிவு பண்ணோம்! ரொம்ப கோபமா இருக்கு", "b: என்னை கத்தாதே. உன் பேச்சு எரிச்சலா இருக்கு"])
fam("C03", "emoji_fight", {"lang_override": "emoji"},
    emoji=["a: 😡😡 || a: 😤", "b: 🙄 || b: 😠", "a: 😤😤 || a: 🤬", "b: 😡 || b: 😠😠"])
fam("C03", "mixed_codeswitch", {"lang_override": "mixed"},
    mixed=["a: why did you cancel again? enaku romba kovam", "b: I told you na, office la meeting", "a: every time idhe excuse, I'm so angry", "b: nee eppavum shout pannura, I'm annoyed too"])

# ---------------------------------------------------------------- C04 serious disagreement
fam("C04", "move_city",
    en=["a: I really think we should move to Bangalore", "b: I don't want to leave my parents", "a: This job matters to me a lot", "b: My family matters to me too. I'm not okay with this"],
    tx=["a: Bangalore ku shift aaganum nu thonudhu", "b: en parents ah vittu poga mudiyadhu", "a: indha job enaku romba mukkiyam", "b: en family um mukkiyam. idhu enaku ok illa"],
    ta=["a: பெங்களூருக்கு போகணும்னு தோணுது", "b: என் அப்பா அம்மாவை விட்டு வர முடியாது", "a: இந்த வேலை எனக்கு ரொம்ப முக்கியம்", "b: என் குடும்பமும் முக்கியம். இது எனக்கு சரியில்ல"])
fam("C04", "wedding_date",
    en=["a: My parents want the wedding in June", "b: June is impossible for my family", "a: Then what do we do? We keep going in circles", "b: I don't know. I feel stuck and frustrated"],
    tx=["a: en parents June la kalyanam venum nu solranga", "b: June en family ku mudiyave mudiyadhu", "a: appo enna panradhu? suthi suthi varom", "b: theriyala. romba frustrated ah iruku"],
    ta=["a: என் வீட்டுல ஜூன்ல கல்யாணம் வேணும்னு சொல்றாங்க", "b: ஜூன் என் குடும்பத்துக்கு முடியவே முடியாது", "a: அப்ப என்ன பண்றது? சுத்தி சுத்தி வரோம்", "b: தெரியல. ரொம்ப சலிப்பா இருக்கு"])
fam("C04", "kids_plan",
    en=["a: I want kids in the next two years", "b: I'm not ready for that, honestly", "a: We talked about this before we got married", "b: People change. Please don't pressure me"],
    tx=["a: innum rendu varushathula kuzhandhai venum", "b: naan ready illa, unmaiya", "a: kalyanathuku munnadiye pesinom", "b: manasu maarum. pressure pannadha please"])
fam("C04", "religion_family",
    en=["a: Your mom keeps telling me how to live", "b: She means well, you know that", "a: It still hurts every single time", "b: I can't keep choosing sides, it's exhausting"],
    tx=["a: un amma eppavum enna eppadi vaazhanum nu solranga", "b: avanga nallatha thaan solranga", "a: aanalum ovvoru dhadavaiyum hurt aagudhu", "b: ovvoru dhadavaiyum side edukka mudiyadhu, tired ah iruku"])

# ---------------------------------------------------------------- C05 work upset, one partner
fam("C05", "manager_yelled",
    en=["a: My manager yelled at me in front of everyone", "b: What?? That's awful", "a: I'm so angry and embarrassed", "b: You didn't deserve that. Want to talk tonight?"],
    tx=["a: en manager ellar munnadiyum enna thittinaru", "b: enna?? romba mosam", "a: semma kovam, asingama iruku", "b: nee adhuku thagudhi illa. night pesalama?"],
    ta=["a: என் மேனேஜர் எல்லார் முன்னாடியும் என்னை திட்டினார்", "b: என்ன?? ரொம்ப மோசம்", "a: ரொம்ப கோபமா, அசிங்கமா இருக்கு", "b: நீ அதுக்கு தகுதியில்ல. ராத்திரி பேசலாமா?"])
fam("C05", "office_semma_tension",
    tx=["a: Office la semma tension.", "b: enna aachu?", "a: deadline problem, boss kitta thittu vaanginen", "b: paavam da, naan iruken"],
    en=["a: Work is so stressful today", "b: What happened?", "a: Deadline mess, my boss scolded me", "b: Aww, I'm here for you"],
    ta=["a: ஆபீஸ்ல ரொம்ப டென்ஷன்", "b: என்ன ஆச்சு?", "a: டெட்லைன் பிரச்சனை, பாஸ் திட்டினார்", "b: பாவம், நான் இருக்கேன்"])
fam("C05", "shared_work_rant",
    en=["a: Client cancelled the whole project today", "b: Ugh, that makes me angry for you", "a: I'm so stressed, months of work gone", "b: That client is the problem, not you. I'm here"],
    tx=["a: client full project ah cancel pannitaanga", "b: ugh, enaku kovam varudhu unakaga", "a: romba stress, maasakanakka velai poiduchu", "b: problem andha client thaan, nee illa. naan iruken"])
fam("C05", "coworker_credit",
    en=["a: My coworker took credit for my idea again", "b: Seriously? Again?", "a: Yeah. I'm furious but I can't say anything", "b: Let's write down what you did, you can show your lead tomorrow"],
    tx=["a: en coworker marupadiyum en idea ku credit eduthuttaan", "b: nejamava? marupadiyum?", "a: aama. semma kovam aana onnum solla mudiyala", "b: nee panna velaiya ezhudhi vai, naalaiku lead kitta kaatu"])

# ---------------------------------------------------------------- C06 playful teasing
fam("C06", "snoring",
    en=["a: You snore like a tractor 😂", "b: Excuse me, I sing in my sleep", "a: A very loud song haha", "b: Fine, you're stuck with my concerts 😜"],
    tx=["a: nee tractor maari kurataividura 😂", "b: excuse me, thookathula paatu paduren", "a: romba loud paatu haha", "b: seri, en concert ah ketu thaan aaganum 😜"],
    ta=["a: நீ டிராக்டர் மாதிரி குறட்டை விடுற 😂", "b: மன்னிக்கணும், தூக்கத்துல பாட்டு பாடுறேன்", "a: ரொம்ப சத்தமான பாட்டு ஹாஹா", "b: சரி, என் கச்சேரியை கேட்டுத்தான் ஆகணும் 😜"])
fam("C06", "dosa_theft",
    tx=["a: en last dosa va nee saptiya 😂", "b: illa nu sonna nambuviya 😇", "a: thiruttu poonai 😂", "b: naalaiku rendu dosa unaku 😄"],
    en=["a: Did you eat my last dosa 😂", "b: Would you believe me if I said no 😇", "a: Little thief 😂", "b: Two dosas for you tomorrow 😄"],
    ta=["a: என் கடைசி தோசையை நீ சாப்பிட்டியா 😂", "b: இல்லன்னு சொன்னா நம்புவியா 😇", "a: திருட்டு பூனை 😂", "b: நாளைக்கு ரெண்டு தோசை உனக்கு 😄"])
fam("C06", "slow_reply",
    en=["a: You take 10 mins to reply, grandma 😂", "b: Quality takes time haha", "a: lol okay professor", "b: Respect your elders 😎"],
    tx=["a: reply panna 10 nimisham, paati 😂", "b: quality ku time aagum haha", "a: lol seri professor", "b: periyavangala mathi 😎"])
fam("C06", "so_annoying",
    en=["a: You're so annoying 😂", "b: But you still love me 😜", "a: Unfortunately yes haha", "b: Best decision of your life 😎"],
    tx=["a: nee romba torture 😂", "b: aanalum enna love pannura 😜", "a: dhuradhirshtavasamaa aama haha", "b: un life la best decision 😎"],
    ta=["a: நீ ரொம்ப தொல்லை 😂", "b: ஆனாலும் என்னை பிடிக்கும் தானே 😜", "a: துரதிர்ஷ்டவசமா ஆமா ஹாஹா", "b: உன் வாழ்க்கையோட சிறந்த முடிவு 😎"])
fam("C06", "emoji_laugh", {"lang_override": "emoji"},
    emoji=["a: 😂😂 || a: 🤣", "b: 😜 || b: 😆😆", "a: 🤣🤣 || a: 😂", "b: 😎 || b: 😝"])

# ---------------------------------------------------------------- C07 friendly insults / C07H hurtful
fam("C07", "locked_out",
    en=["a: idiot 😂 you locked yourself out again?", "b: shut up lol, open the door", "a: coming, you donkey 😂", "b: love you too, monkey"],
    tx=["a: loosu 😂 marupadiyum key marandhutiya", "b: po da, door open pannu", "a: vandhuten, kazhudhai 😂", "b: love you too kurangu"],
    ta=["a: லூசு 😂 மறுபடியும் சாவி மறந்துட்டியா", "b: போடா, கதவை திற", "a: வந்துட்டேன், கழுதை 😂", "b: நானும் உன்னை நேசிக்கிறேன் குரங்கே"])
fam("C07", "cooking_roast",
    en=["a: your cooking is a crime against rice 😂", "b: says the person who burns toast", "a: touché, you dork", "b: dinner's on you then, chef disaster 😆"],
    tx=["a: un samayal sadhathuku oru kuttram 😂", "b: toast ah kooda karuka vaikura aal pesura", "a: seri seri, mental", "b: appo dinner nee thaan, disaster chef 😆"])
fam("C07H", "hurtful_names",
    en=["a: You're such an idiot, you ruin everything", "b: Wow. Don't call me that", "a: Well it's true. I'm so done", "b: I'm really hurt and angry right now"],
    tx=["a: nee oru loosu, ellathaiyum kedukura", "b: appadi koopidadha", "a: adhu thaan unmai. pothum enaku", "b: romba hurt ah, kovama iruku ippo"],
    ta=["a: நீ ஒரு முட்டாள், எல்லாத்தையும் கெடுக்குற", "b: என்னை அப்படி கூப்பிடாதே", "a: அது தான் உண்மை. போதும் எனக்கு", "b: ரொம்ப வலிக்குது, கோபமா இருக்கு"])
fam("C07H", "useless",
    en=["a: Honestly you're useless at this", "b: That's a horrible thing to say", "a: Whatever, I'm annoyed with you all the time", "b: Then stop talking to me, I'm angry too"],
    tx=["a: unmaiya nee idhula waste", "b: idhu romba mosamana pechu", "a: edho, eppavume un mela erichal thaan", "b: appo enkooda pesadha, enakum kovam"])

# ---------------------------------------------------------------- C08 one-word replies
fam("C08", "dinner_plan",
    en=["a: Dinner at 8?", "b: Okay.", "a: I'll bring the rice", "b: Fine."],
    tx=["a: 8 manikku dinner?", "b: seri", "a: naan rice kondu varen", "b: ok"],
    ta=["a: எட்டு மணிக்கு சாப்பாடு?", "b: சரி", "a: நான் சாதம் கொண்டு வரேன்", "b: ம்ம்"])
fam("C08", "short_checkins",
    en=["a: reached?", "b: yes", "a: ok", "b: hmm"],
    tx=["a: reach aagitiya?", "b: aama", "a: ok", "b: hmm"],
    ta=["a: வந்துட்டியா?", "b: ஆமா", "a: சரி", "b: ம்ம்"])
fam("C08", "fine_okay",
    en=["a: Can you pick up milk?", "b: Fine.", "a: And bread", "b: Okay."],
    tx=["a: paal vaangitu variya?", "b: seri", "a: bread um", "b: ok"])
fam("C08", "k_sure",
    en=["a: movie tomorrow?", "b: k", "a: 7pm show", "b: sure"],
    tx=["a: naalaiku movie?", "b: k", "a: 7 mani show", "b: sure"])

# ---------------------------------------------------------------- C10 apology (stand-alone window)
fam("C10", "sorry_earlier",
    en=["a: I'm sorry for what I said earlier", "b: I know", "a: I really am. I was wrong", "b: Okay. Give me a bit"],
    tx=["a: munnadi sonnadhuku sorry", "b: theriyum", "a: nejama sorry, naan thappu", "b: seri. konjam time kudu"],
    ta=["a: முன்னாடி சொன்னதுக்கு மன்னிச்சிடு", "b: தெரியும்", "a: உண்மையா மன்னிச்சிடு, நான் தப்பு", "b: சரி. கொஞ்சம் நேரம் கொடு"])
fam("C10", "still_hurt",
    en=["a: I'm sorry, I shouldn't have shouted", "b: Sorry, but I'm still hurt.", "a: I understand. Take your time", "b: Thanks for saying it at least"],
    tx=["a: sorry, kathirukka koodadhu", "b: sorry, aanalum innum valikudhu", "a: puriyudhu. time eduthuko", "b: sonnadhuku thanks"],
    ta=["a: மன்னிச்சிடு, கத்தியிருக்கக் கூடாது", "b: மன்னிப்பு சரி, ஆனா இன்னும் வலிக்குது", "a: புரியுது. நேரம் எடுத்துக்கோ", "b: சொன்னதுக்கு நன்றி"])
fam("C10", "forgot_birthday",
    en=["a: I can't believe I forgot your birthday. I'm so sorry", "b: It did hurt", "a: Let me make it up to you this weekend", "b: Maybe. We'll see"],
    tx=["a: un birthday ah marandhuten, romba sorry", "b: kashtama dhaan irundhuchu", "a: indha weekend ku make up pannren", "b: paakalam"])

# ---------------------------------------------------------------- C11 genuine reconciliation (window)
fam("C11", "both_sorry",
    en=["a: I'm sorry, I overreacted", "b: Me too, I'm sorry. I love you", "a: Love you too. Hug when you're home?", "b: Biggest hug ❤️"],
    tx=["a: sorry, naan overa react panniten", "b: naanum sorry. love you", "a: love you too. veetuku vandha hug?", "b: periya hug ❤️"],
    ta=["a: மன்னிச்சிடு, நான் ஓவரா பண்ணிட்டேன்", "b: நானும் மன்னிச்சிடு. உன்னை நேசிக்கிறேன்", "a: நானும். வீட்டுக்கு வந்ததும் அணைப்பு?", "b: பெரிய அணைப்பு ❤️"])
fam("C11", "talked_it_out",
    en=["a: Thanks for listening tonight, it helped", "b: I'm glad we talked it through", "a: I feel close to you again 🥰", "b: Me too, love. We're good"],
    tx=["a: inniku ketadhuku thanks, help aachu", "b: pesi mudichadhu nalladhu", "a: marupadiyum unkooda close ah feel panren 🥰", "b: naanum, chellam. namma ok"])

# ---------------------------------------------------------------- C12 unresolved argument (window)
fam("C12", "sorry_not_enough",
    en=["a: Sorry", "b: Sorry doesn't fix it", "a: What else do you want me to say?", "b: Nothing. I'm still angry"],
    tx=["a: sorry", "b: sorry sonna sariyaagadhu", "a: vera enna sollanum?", "b: onnum venam. innum kovama iruken"],
    ta=["a: மன்னிச்சிடு", "b: மன்னிப்பு கேட்டா சரியாகாது", "a: வேற என்ன சொல்லணும்?", "b: ஒண்ணும் வேணாம். இன்னும் கோபமா இருக்கேன்"])
fam("C12", "fake_ok",
    en=["a: Are we okay?", "b: Sure. Whatever.", "a: That doesn't sound okay", "b: I said it's fine. Drop it, I'm annoyed"],
    tx=["a: namma ok va?", "b: seri. edho onnu", "a: adhu ok maari illa", "b: fine nu sonnen la. vidu, erichala iruku"])
fam("C12", "love_but_angry",
    en=["a: I love you, can we stop fighting?", "b: Love doesn't mean you can ignore me", "a: I'm not ignoring you!", "b: You are, and it makes me angry"],
    tx=["a: love you, sanda podama irukalama?", "b: love na enna ignore pannalam nu illa", "a: naan ignore pannala!", "b: panra, adhu kovam varudhu"])

# ---------------------------------------------------------------- C13 celebration
fam("C13", "job_offer",
    en=["a: I GOT THE JOB!!! 🎉", "b: OMG congratulations!!! So proud of you", "a: Treat tonight!", "b: Yesss party time 🥳"],
    ta=["a: எனக்கு வேலை கிடைச்சிருச்சு!!! 🎉", "b: வாழ்த்துக்கள்!!! ரொம்ப பெருமையா இருக்கு", "a: இன்னைக்கு ட்ரீட்!", "b: பார்ட்டி தான் 🥳"],
    tx=["a: job kedachiduchu!!! 🎉", "b: congrats da!!! semma proud", "a: inniku treat!", "b: party thaan 🥳"])
fam("C13", "exam_passed",
    en=["a: I passed with distinction!!", "b: Yay!!! I knew you would", "a: I'm so happy I could cry", "b: Celebration dinner, my treat 🎂"],
    tx=["a: distinction la pass aagiten!!", "b: yay!!! enaku theriyum", "a: semma happy, azhuga varudhu", "b: celebration dinner, en treat 🎂"],
    ta=["a: டிஸ்டிங்ஷன்ல பாஸ் ஆயிட்டேன்!!", "b: சூப்பர்!!! எனக்கு தெரியும்", "a: ரொம்ப சந்தோஷமா இருக்கு", "b: கொண்டாட்ட விருந்து, என் செலவு 🎂"])
fam("C13", "house_keys",
    en=["a: We got the apartment!!", "b: No way!! Our own place 😭🎉", "a: Moving in next month!", "b: Best news ever, so excited"],
    tx=["a: apartment namakku kedachiduchu!!", "b: nejamava!! namma veedu 🎉", "a: next month shift!", "b: best news, semma excited"])
fam("C13", "emoji_party", {"lang_override": "emoji"},
    emoji=["a: 🎉🎉 || a: 🥳", "b: 🥳🥳 || b: 🎉", "a: 😄😄 || a: 😁", "b: 🎉 || b: ✨✨"])

# ---------------------------------------------------------------- C14 exam stress
fam("C14", "exam_tomorrow",
    en=["a: Exam tomorrow and I know nothing 😭", "b: You studied so much, you'll do well", "a: I'm so stressed, I can't sleep", "b: Deep breaths. I believe in you"],
    tx=["a: naalaiku exam, onnum padikala 😭", "b: nee nalla padichirukka, nalla pannuva", "a: romba tension ah iruku, thookam varala", "b: relax pannu, naan iruken"],
    ta=["a: நாளைக்கு பரீட்சை, ஒண்ணுமே படிக்கல 😭", "b: நீ நல்லா படிச்சிருக்க, நல்லா எழுதுவ", "a: ரொம்ப டென்ஷனா இருக்கு, தூக்கமே வரல", "b: பயப்படாதே, நான் இருக்கேன்"])
fam("C14", "both_exams",
    en=["a: Both of us have exams this week, so much pressure", "b: I know, I'm nervous too", "a: Let's study together on call?", "b: Yes, and no panic allowed"],
    tx=["a: rendu perukkum indha week exam, semma pressure", "b: theriyum, enakum nervous ah iruku", "a: call la sendhu padikalama?", "b: aama, panic panna koodadhu"])
fam("C14", "viva",
    en=["a: Viva in an hour, my hands are shaking", "b: You know this project better than anyone", "a: What if I blank out?", "b: Then you breathe and start again. You've got this"],
    tx=["a: innum oru mani neram la viva, kai nadunguthu", "b: indha project unna vida yarukkum theriyadhu", "a: maranthuta enna panradhu?", "b: moochu vittu marupadi aarambi. nee pannuva"])

# ---------------------------------------------------------------- C15 illness
fam("C15", "fever",
    en=["a: I have a high fever since morning 🤒", "b: Oh no, did you take medicine?", "a: Yes, my head hurts so much", "b: Rest. I'll bring soup after work"],
    tx=["a: kaalaila irundhu semma kaaichal 🤒", "b: aiyo, maathirai pottiya?", "a: pottuten, thala romba vali", "b: rest edu, saayangalam soup kondu varen"],
    ta=["a: காலையிலிருந்து ஜுரம் 🤒", "b: ஐயோ, மாத்திரை போட்டியா?", "a: போட்டேன், தலை ரொம்ப வலிக்குது", "b: ஓய்வு எடு, சாயங்காலம் சூப் கொண்டு வரேன்"])
fam("C15", "stomach",
    en=["a: Stomach bug, been throwing up all night", "b: That sounds awful, drink some ORS", "a: I feel so weak", "b: I'm calling in sick to stay with you"],
    tx=["a: vayiru sari illa, night fulla vaanthi", "b: romba kashtam, ORS kudi", "a: romba weak ah iruku", "b: leave potu unkooda irukken"])
fam("C15", "hospital_visit",
    en=["a: Doctor says it's just a sprain but it hurts", "b: Thank god it's not broken", "a: Can't walk properly for a week", "b: I'll be your crutch, don't worry"],
    tx=["a: doctor sprain dhaan nu sonnaru aana vali", "b: nalla velai udayala", "a: oru vaaram sariya nadakka mudiyadhu", "b: naan un kaithadi, kavala padadha"])

# ---------------------------------------------------------------- C16 grief
fam("C16", "grandmother",
    en=["a: Paati passed away this morning", "b: I'm so sorry. I'm coming over", "a: I can't stop crying", "b: I'm here. You don't have to talk"],
    tx=["a: paati inniku kaalaila iranthutaanga", "b: romba varuthama iruku. naan varen", "a: azhuga nikkave illa", "b: naan iruken. nee pesave vendam"],
    ta=["a: பாட்டி இன்னைக்கு காலையில இறந்துட்டாங்க", "b: ரொம்ப வருத்தமா இருக்கு. நான் வரேன்", "a: அழுகை நிக்கவே இல்ல", "b: நான் இருக்கேன். நீ பேசவே வேண்டாம்"])
fam("C16", "dog",
    en=["a: We lost Bruno today. He was 14", "b: Oh love, I'm so sorry 💔", "a: The house is so empty and quiet", "b: Hold on, I'm calling you"],
    tx=["a: Bruno inniku poiduchu. 14 vayasu", "b: aiyo, romba sorry 💔", "a: veedu romba kaaliya amaidhiya iruku", "b: iru, naan call panren"],
    ta=["a: புரூனோ இன்னைக்கு போயிடுச்சு. 14 வயசு", "b: ஐயோ, ரொம்ப வருத்தம் 💔", "a: வீடு ரொம்ப காலியா இருக்கு", "b: இரு, நான் கூப்பிடுறேன்"])
fam("C16", "friend_funeral",
    en=["a: The funeral is tomorrow. I don't know how to face it", "b: I'll be right next to you the whole time", "a: Everything feels heavy", "b: Lean on me. As long as you need"],
    tx=["a: naalaiku saavu. eppadi face panradhu nu theriyala", "b: muzhu neramum un pakkathula iruppen", "a: ellame baarama iruku", "b: enmela saanjiko. evlo naal venumnaalum"])

# ---------------------------------------------------------------- C17 missing each other
fam("C17", "distance",
    en=["a: Miss you so much today", "b: Miss you more 🥺", "a: 3 more days", "b: Counting every hour"],
    tx=["a: romba miss panren", "b: naanum 🥺", "a: innum 3 naal", "b: ovvoru maniyum count panren"],
    ta=["a: உன்னை ரொம்ப மிஸ் பண்றேன்", "b: நானும் தான் 🥺", "a: இன்னும் மூணு நாள்", "b: ஒவ்வொரு மணியும் எண்ணுறேன்"])
fam("C17", "trip",
    en=["a: The bed feels too big without you", "b: Aww, I wish I was there", "a: Come back soon please", "b: Sunday, I promise. Love you"],
    tx=["a: nee illama bed romba periya iruku", "b: aww, naan anga irundha nalla irukkum", "a: seekiram vaa please", "b: sunday, promise. love you"])
fam("C17", "video_call",
    en=["a: Seeing your face on video isn't enough", "b: I know, I want a real hug", "a: Soon. I'm saving all my hugs for you", "b: I'll take every single one 🤗"],
    tx=["a: video la un mugam paathaa podhala", "b: theriyum, real hug venum", "a: seekiram. ella hug um unakaga save panren", "b: ellathaiyum vaangikuven 🤗"])

# ---------------------------------------------------------------- C18 good morning
fam("C18", "gm_sunshine",
    en=["a: Good morning sunshine ☀️", "b: Morning! Slept well?", "a: Like a baby. You?", "b: Better now that you texted 😊"],
    tx=["a: good morning da ☀️", "b: morning! nalla thoongina?", "a: kozhandhai maari. nee?", "b: nee message pannadhum nalla iruku 😊"],
    ta=["a: காலை வணக்கம் ☀️", "b: காலை வணக்கம்! நல்லா தூங்கினியா?", "a: குழந்தை மாதிரி. நீ?", "b: நீ மெசேஜ் பண்ணதும் நல்லா இருக்கு 😊"])
fam("C18", "gm_rushed",
    en=["a: gm, running late", "b: gm! eat something", "a: grabbing a banana", "b: good, have a great day"],
    tx=["a: gm, late aagudhu", "b: gm! edhavadhu saapdu", "a: banana edukuren", "b: seri, nalla naal ah irukatum"])

# ---------------------------------------------------------------- C19 good night
fam("C19", "gn_love",
    en=["a: Going to sleep now", "b: Good night love", "a: Good night, love you", "b: Love you, sweet dreams 😴"],
    tx=["a: thoonga poren", "b: good night chellam", "a: gn, love you", "b: love you, sweet dreams 😴"],
    ta=["a: தூங்க போறேன்", "b: இனிய இரவு செல்லம்", "a: இனிய இரவு, உன்னை நேசிக்கிறேன்", "b: நானும், இனிய கனவுகள் 😴"])
fam("C19", "gn_tired",
    en=["a: So tired, calling it a night", "b: Same, long day", "a: Good night", "b: Good night, sleep well"],
    tx=["a: romba tired, thoonga poren", "b: naanum, periya naal", "a: gn", "b: gn, nalla thoongu"])

# ---------------------------------------------------------------- C20 late-night affection (hour 0-3)
fam("C20", "can't_sleep",
    en=["a: Still awake? Can't sleep without saying I love you", "b: Awww I love you too 🥰", "a: Okay now I can sleep", "b: Sleep tight, my love"],
    tx=["a: innum muzhichirukiya? love you sollama thookam varala", "b: awww love you too 🥰", "a: ippo thoonguven", "b: nalla thoongu chellam"],
    ta=["a: இன்னும் முழிச்சிருக்கியா? உன்னை நேசிக்கிறேன்னு சொல்லாம தூக்கம் வரல", "b: நானும் உன்னை நேசிக்கிறேன் 🥰", "a: இப்ப தூங்குவேன்", "b: நல்லா தூங்கு செல்லம்"])
fam("C20", "2am_thoughts",
    en=["a: 2am and I'm thinking about how lucky I am", "b: Go to sleep you sweet idiot 💕", "a: Only if you say you love me", "b: I love you. Now sleep"])

# ---------------------------------------------------------------- C21 external anger
fam("C21", "landlord",
    en=["a: This landlord raised the rent again", "b: What?? That's ridiculous, I'm angry too", "a: I hate him honestly", "b: Let's look for a new place this weekend"],
    tx=["a: indha house owner marupadiyum rent yethitaaru", "b: enna?? romba overu, enakum kovam", "a: avara pidikave illa", "b: indha weekend vera veedu paakalam"],
    ta=["a: வீட்டு ஓனர் மறுபடியும் வாடகை ஏத்திட்டார்", "b: என்ன?? ரொம்ப அநியாயம், எனக்கும் கோபம்", "a: அவரை பிடிக்கவே இல்ல", "b: இந்த வாரம் வேற வீடு பார்க்கலாம்"])
fam("C21", "assignment",
    en=["a: I hate this assignment.", "b: The stats one?", "a: Yes, so stressed, it's due tomorrow", "b: Ugh, I hate that professor too 😤"],
    tx=["a: indha assignment ah verukuren", "b: stats ah?", "a: aama, romba stress, naalaiku submit", "b: ugh, andha professor ah enakum pidikadhu 😤"],
    ta=["a: இந்த அசைன்மென்ட் எரிச்சலா இருக்கு", "b: ஸ்டாட்ஸ் ஆ?", "a: ஆமா, ரொம்ப டென்ஷன், நாளைக்கு கடைசி", "b: அந்த ப்ரொஃபசர் மேல எனக்கும் கோபம் 😤"])
fam("C21", "traffic",
    en=["a: Stuck in traffic for an hour, so irritated", "b: That road is the worst, it makes me mad too", "a: Some guy honked at me nonstop, I'm furious", "b: Breathe, put some music on"],
    tx=["a: oru mani neram traffic la, semma erichal", "b: andha road worst, enakum kovam varum", "a: oruthan nonstop horn adichaan, semma kadupu", "b: moochu vidu, paatu podu"],
    ta=["a: ஒரு மணி நேரமா டிராஃபிக்ல, ரொம்ப எரிச்சல்", "b: அந்த ரோடு மோசம், எனக்கும் கோபம் வரும்", "a: ஒருத்தன் ஹார்ன் அடிச்சுக்கிட்டே இருந்தான், செம கடுப்பு", "b: மூச்சு விடு, பாட்டு போடு"])
fam("C21", "cricket",
    en=["a: That umpire decision was a joke", "b: I was so mad watching it", "a: We were robbed, I hate this", "b: Next match we'll win 🏏"],
    tx=["a: andha umpire decision comedy", "b: paakum podhu enaku semma kovam", "a: namma team ah emathitaanga, pidikala", "b: next match jeyipom 🏏"])
fam("C21", "customer_service",
    en=["a: Spent 40 minutes with the bank's call centre", "b: Did they fix it?", "a: No! So annoyed, they kept transferring me", "b: That's infuriating, let's go to the branch together"],
    tx=["a: bank call centre kooda 40 nimisham", "b: sari pannangala?", "a: illa! semma erichal, transfer pannikitte irundhaanga", "b: romba kovam varudhu, branch ku sendhu polam"])

# ---------------------------------------------------------------- C22 sarcasm: hostile vs warm
fam("C22", "anniversary_forgot",
    en=["a: Oh wow, love how you forgot our anniversary 🙄", "b: I said I'm sorry", "a: Sure. 'Sorry'. So romantic of you", "b: Please don't be like this"],
    tx=["a: wow, namma anniversary ah marandhadhu romba romantic 🙄", "b: sorry nu sonnen la", "a: aama 'sorry'. romba sweet nee", "b: ipdi pesadha please"],
    ta=["a: ஆஹா, நம்ம கல்யாண நாளை மறந்தது ரொம்ப அழகு 🙄", "b: மன்னிப்பு கேட்டேனே", "a: சரி. 'மன்னிப்பு'. ரொம்ப காதல் தான்", "b: இப்படி பேசாதே ப்ளீஸ்"])
fam("C22", "weekend_alone",
    en=["a: Great, another weekend alone. Love that for me", "b: I told you this trip was for work", "a: Of course. Work always wins. Amazing", "b: You know that's not fair"],
    tx=["a: super, innoru weekend thaniya. semma", "b: idhu work trip nu sonnen", "a: aama. eppavume work thaan jeyikum. amazing", "b: idhu nyayam illa nu unaku theriyum"])
fam("C22A", "chocolate_diet",
    en=["a: Ugh you're the worst, bringing me chocolate when I'm on a diet 😍", "b: You're welcome 😌", "a: I hate how much I love you", "b: Love you too, diet starts Monday 😂"],
    tx=["a: nee romba mosam, diet la irukum podhu chocolate kondu vandhurukka 😍", "b: welcome 😌", "a: unna ivlo love pannuradhu pidikala haha", "b: love you too, diet monday la irundhu 😂"])
fam("C22A", "stole_hoodie",
    en=["a: You stole my hoodie AGAIN", "b: It smells like you, sue me 🥰", "a: Fine, keep it, you thief", "b: Best thief ever ❤️"],
    tx=["a: marupadiyum en hoodie ah thirudita", "b: adhu un smell, enna panna 🥰", "a: seri vechiko, thirudi", "b: best thirudi ❤️"])

# ---------------------------------------------------------------- C23 personal space
fam("C23", "need_time",
    en=["a: Can we talk tomorrow?", "b: Sure, everything okay?", "a: I need some time.", "b: Okay, take your time. I'm here"],
    tx=["a: naalaiku pesalama?", "b: seri, ellam ok va?", "a: Enaku konjam time venum.", "b: seri, time eduthuko. naan iruken"],
    ta=["a: நாளைக்கு பேசலாமா?", "b: சரி, எல்லாம் சரியா?", "a: எனக்கு கொஞ்சம் நேரம் வேணும்", "b: சரி, நேரம் எடுத்துக்கோ. நான் இருக்கேன்"])
fam("C23", "love_but_space",
    en=["a: Love you, but please give me space.", "b: Of course. Is it something I did?", "a: No, I just need a quiet evening", "b: Okay. Text me whenever you want"],
    tx=["a: love you, aana konjam space kudu please", "b: kandippa. naan edhavadhu pannena?", "a: illa, oru amaidhiyana evening venum", "b: seri. eppo venumnaalum message pannu"])
fam("C23", "alone_weekend",
    en=["a: I'm going to spend Saturday by myself, recharge a bit", "b: That sounds good for you", "a: It's not about you, promise", "b: I know. Enjoy your quiet day"],
    tx=["a: saturday thaniya irukaporen, konjam recharge", "b: adhu unaku nalladhu", "a: idhu unna pathi illa, promise", "b: theriyum. amaidhiya enjoy pannu"])

# ---------------------------------------------------------------- C24 emergency (chat text; SOS flag varied by the generator)
fam("C24", "followed",
    en=["a: Someone is following me, I'm scared", "b: Where are you?? Share location", "a: Near the bus stand, please call", "b: Calling now, stay where there are people"],
    tx=["a: yaaro follow panraanga, bayama iruku", "b: enga iruka?? location share pannu", "a: bus stand pakkathula, call pannu please", "b: ippove call panren, aalunga irukura idathula iru"],
    ta=["a: யாரோ பின்னாடி வராங்க, பயமா இருக்கு", "b: எங்க இருக்க?? லொகேஷன் அனுப்பு", "a: பஸ் ஸ்டாண்ட் பக்கத்துல, கூப்பிடு ப்ளீஸ்", "b: இப்பவே கூப்பிடுறேன், ஆளுங்க இருக்கிற இடத்துல இரு"])
fam("C24", "accident",
    en=["a: Had a small accident, bike skidded", "b: Are you hurt??", "a: Knee is bleeding, I'm shaking", "b: Stay there, I'm coming. Call 108 if it gets worse"],
    tx=["a: chinna accident, bike slip aagiduchu", "b: adi pattucha??", "a: muttila ratham, nadunguthu", "b: ange iru, varen. mosama aana 108 ku call pannu"])

# ---------------------------------------------------------------- C26 unknown / ordinary
fam("C26", "bills",
    en=["a: Did you pay the electricity bill?", "b: Yes, yesterday", "a: And the gas?", "b: Will do it today"],
    tx=["a: current bill kattitiya?", "b: aama, nethu", "a: gas?", "b: inniku kattiduren"],
    ta=["a: கரண்ட் பில் கட்டிட்டியா?", "b: ஆமா, நேத்து", "a: கேஸ்?", "b: இன்னைக்கு கட்டிடுறேன்"])
fam("C26", "groceries",
    en=["a: Need anything from the store?", "b: Onions and curd", "a: Got it", "b: Also the blue detergent"],
    tx=["a: kadaila edhavadhu venuma?", "b: vengayam, thayir", "a: seri", "b: blue detergent um"],
    ta=["a: கடையில ஏதாவது வேணுமா?", "b: வெங்காயம், தயிர்", "a: சரி", "b: நீல சோப்பு தூளும்"])
fam("C26", "schedule",
    en=["a: What time is your train?", "b: 6:40 from Egmore", "a: I'll drop you", "b: Leave by 6 then"],
    tx=["a: un train eppo?", "b: egmore la 6:40", "a: naan drop panren", "b: appo 6 ku kelambu"])
fam("C26", "documents",
    en=["a: Where did you keep the passport copies?", "b: Top drawer, blue file", "a: Found them", "b: Scan both pages please"],
    tx=["a: passport copy enga vechirukka?", "b: mel drawer, blue file", "a: kedachiduchu", "b: rendu pakkamum scan pannu"])

# ---------------------------------------------------------------- C28 repeated affection
fam("C28", "love_loop",
    en=["a: love you", "b: love you", "a: love you more", "b: love you most", "a: love you ❤️", "b: love you ❤️"],
    tx=["a: love you", "b: love u", "a: love u more", "b: love u most", "a: love u ❤️", "b: luv u ❤️"])
fam("C28", "kisses",
    en=["a: 😘", "b: 😘😘", "a: kisses", "b: more kisses 💋", "a: 😘😘😘", "b: 💕"])

# ---------------------------------------------------------------- C29 contradictory
fam("C29", "fine_not_fine",
    en=["a: I'm fine. Totally fine.", "b: You sound upset", "a: I said I'm fine", "b: Okay, I'm here if you want to talk"],
    tx=["a: naan nalla thaan iruken. ok thaan", "b: upset ah irukura maari iruku", "a: nalla iruken nu sonnen la", "b: seri, pesanum na naan iruken"])
fam("C29", "love_hate_jk",
    en=["a: I hate you", "b: what??", "a: jk I love you", "b: don't scare me like that"],
    tx=["a: unna pidikala", "b: enna??", "a: summa, love you", "b: ipdi bayamuruthadha"])
fam("C29", "mixed_signals",
    en=["a: Had a great day but also kind of sad", "b: Why sad?", "a: Not sure. Happy and sad at once", "b: That's allowed. Want a call?"],
    tx=["a: nalla naal aana konjam sad um", "b: en sad?", "a: theriyala. happy um sad um", "b: adhu paravala. call pannava?"])

# ---------------------------------------------------------------- C30 breakup discussion
fam("C30", "is_it_working",
    en=["a: I think we need to talk about whether this is working", "b: What do you mean?", "a: I've been unhappy for months", "b: I don't want to lose you, but I hear you"],
    tx=["a: namma relationship work aagudha nu pesanum", "b: enna solra?", "a: konja naala naan happy ah illa", "b: unna izhakka virupam illa, aana puriyudhu"],
    ta=["a: நம்ம உறவு சரியா போகுதான்னு பேசணும்", "b: என்ன சொல்ற?", "a: கொஞ்ச நாளா நான் சந்தோஷமா இல்ல", "b: உன்னை இழக்க விருப்பமில்ல, ஆனா புரியுது"])
fam("C30", "break",
    en=["a: Maybe we should take a break", "b: A break? Like, from us?", "a: I need to figure out what I want", "b: That really hurts. But okay"],
    tx=["a: konja naal break edukalama", "b: break ah? nammaloda?", "a: enaku enna venum nu yosikanum", "b: romba valikudhu. aana seri"])
fam("C30", "ending",
    en=["a: I don't think I can do this anymore", "b: Please don't say that", "a: I'm sorry. I've thought about it a lot", "b: I'm crying. Can we at least talk in person?"],
    tx=["a: innum idhu thodara mudiyadhu nu thonudhu", "b: appadi sollaadha please", "a: sorry. romba yosichitten", "b: azhuga varudhu. neril pesalama?"])

# ---------------------------------------------------------------- hard single lines, in context
HARD = [
    # (category, family, lang, turns)
    ("C29", "hard_not_angry_en", "en", ["a: Are you angry with me?", "b: I'm not angry with you.", "a: Okay, you sounded upset", "b: Just tired, that's all"]),
    ("C29", "hard_not_angry_ta", "ta", ["a: என் மேல கோபமா?", "b: நான் உன் மேல கோபமாக இல்லை.", "a: சரி, ஏதோ மாதிரி இருந்த", "b: களைப்பா இருக்கு, அவ்வளவு தான்"]),
    ("C29", "hard_not_angry_tx", "tx", ["a: en mela kovama?", "b: Un mela kovam illa.", "a: seri, oru maari irundha", "b: tired ah iruken, avlo thaan"]),
    ("C08", "hard_fine_cold", "en", ["a: You forgot to call again", "b: Sorry, got busy", "a: Fine.", "b: Okay."]),
    ("C08", "hard_okay", "en", ["a: I'll be late today", "b: Okay.", "a: Around 9", "b: Fine."]),
    ("C23", "hard_need_time", "en", ["a: Can we talk about last night?", "b: I need some time.", "a: Okay", "b: Thanks"]),
]

# Neutral fillers (logistics) to make longer conversations
FILLER = {
    "en": ["btw did you eat?", "I'm at the station now", "charging my phone", "did the parcel come?", "bus is late again", "remind me to buy curd",
           "mom called", "wifi is slow today", "the meeting moved to 4", "where's the umbrella?"],
    "tx": ["btw saptiya?", "station la iruken", "phone charge podren", "parcel vandhucha?", "bus late marupadiyum", "thayir vaanga nyabagapaduthu",
           "amma call pannaanga", "wifi slow ah iruku", "meeting 4 ku maathitaanga", "kodai enga?"],
    "ta": ["சாப்பிட்டியா?", "ஸ்டேஷன்ல இருக்கேன்", "போன் சார்ஜ் போடுறேன்", "பார்சல் வந்துச்சா?", "பஸ் லேட்டு", "தயிர் வாங்க ஞாபகப்படுத்து",
           "அம்மா கூப்பிட்டாங்க", "வைஃபை மெதுவா இருக்கு", "மீட்டிங் நாலு மணிக்கு மாத்திட்டாங்க", "குடை எங்க?"],
}
