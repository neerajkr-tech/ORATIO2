# ============================================================
# ORATIO LESSON SERVICE
# ============================================================

# ============================================================
# LESSON CREATOR
# ============================================================

def make_lesson(
    number,
    level,
    title,
    difficulty,
    description,
    english,
    target,
    vocabulary,
    examples
):
    return {
        "id": number,
        "number": number,
        "level": level,
        "title": title,
        "difficulty": difficulty,
        "description": description,
        "english": english,
        "target": target,
        "vocabulary": vocabulary,
        "examples": examples
    }


# ============================================================
# ENGLISH LESSONS
# ============================================================

ENGLISH_LESSONS = [

    make_lesson(
        1,
        "Beginner",
        "Introducing Yourself",
        10,
        "Learn basic introductions and personal information.",
        "Hello. My name is Alex. I am a student. I live in India.",
        "Hello. My name is Alex. I am a student. I live in India.",
        [
            {"word": "Hello", "meaning": "A greeting"},
            {"word": "Student", "meaning": "A person who studies"},
            {"word": "Live", "meaning": "To have your home in a place"}
        ],
        [
            "My name is John.",
            "I am a student.",
            "I live in Kerala."
        ]
    ),

    make_lesson(
        2,
        "Beginner",
        "Daily Activities",
        15,
        "Talk about things you do every day.",
        "I wake up at seven o'clock. I brush my teeth and eat breakfast. Then I go to college.",
        "I wake up at seven o'clock. I brush my teeth and eat breakfast. Then I go to college.",
        [
            {"word": "Wake up", "meaning": "Stop sleeping"},
            {"word": "Breakfast", "meaning": "The first meal of the day"},
            {"word": "College", "meaning": "An institution for higher education"}
        ],
        [
            "I wake up early.",
            "I eat breakfast.",
            "I go to college."
        ]
    ),

    make_lesson(
        3,
        "Beginner",
        "Family",
        20,
        "Learn to describe family members.",
        "I have a small family. My father works in an office and my mother is a teacher.",
        "I have a small family. My father works in an office and my mother is a teacher.",
        [
            {"word": "Family", "meaning": "People related to you"},
            {"word": "Father", "meaning": "Male parent"},
            {"word": "Mother", "meaning": "Female parent"}
        ],
        [
            "This is my father.",
            "She is my mother.",
            "I have one brother."
        ]
    ),

    make_lesson(
        4,
        "Beginner",
        "Food and Drinks",
        25,
        "Talk about food preferences.",
        "I like rice, vegetables and fruit. I usually drink water with my meals.",
        "I like rice, vegetables and fruit. I usually drink water with my meals.",
        [
            {"word": "Vegetable", "meaning": "A plant used as food"},
            {"word": "Fruit", "meaning": "Sweet edible part of a plant"},
            {"word": "Usually", "meaning": "Most of the time"}
        ],
        [
            "I like vegetables.",
            "I drink water.",
            "My favorite food is rice."
        ]
    ),

    make_lesson(
        5,
        "Beginner",
        "Places and Directions",
        30,
        "Learn basic directions and locations.",
        "The library is next to the classroom. The cafeteria is behind the main building.",
        "The library is next to the classroom. The cafeteria is behind the main building.",
        [
            {"word": "Next to", "meaning": "Beside something"},
            {"word": "Behind", "meaning": "At the back of something"},
            {"word": "Library", "meaning": "A place containing books"}
        ],
        [
            "The bank is near the shop.",
            "Turn left.",
            "The school is opposite the park."
        ]
    ),

    make_lesson(
        6,
        "Intermediate",
        "Past Experiences",
        40,
        "Describe events that happened in the past.",
        "Last year, I visited a new city with my friends. We explored several interesting places.",
        "Last year, I visited a new city with my friends. We explored several interesting places.",
        [
            {"word": "Visited", "meaning": "Went to a place"},
            {"word": "Explored", "meaning": "Travelled around to learn about a place"},
            {"word": "Experience", "meaning": "Something that happens to you"}
        ],
        [
            "I visited Delhi last year.",
            "We explored the city.",
            "It was an interesting experience."
        ]
    ),

    make_lesson(
        7,
        "Intermediate",
        "Future Plans",
        45,
        "Talk about plans and future intentions.",
        "Next year, I plan to improve my programming skills and apply for an internship.",
        "Next year, I plan to improve my programming skills and apply for an internship.",
        [
            {"word": "Plan", "meaning": "An intention for the future"},
            {"word": "Improve", "meaning": "Become better"},
            {"word": "Apply", "meaning": "Formally request something"}
        ],
        [
            "I will study tomorrow.",
            "I plan to travel.",
            "I want to improve my English."
        ]
    ),

    make_lesson(
        8,
        "Intermediate",
        "Opinions",
        50,
        "Express opinions and support them with reasons.",
        "In my opinion, learning a language requires regular practice because communication improves through repetition.",
        "In my opinion, learning a language requires regular practice because communication improves through repetition.",
        [
            {"word": "Opinion", "meaning": "What someone thinks"},
            {"word": "Regular", "meaning": "Happening repeatedly"},
            {"word": "Communication", "meaning": "Exchange of information"}
        ],
        [
            "In my opinion, this is useful.",
            "I believe practice is important.",
            "I agree with your idea."
        ]
    ),

    make_lesson(
        9,
        "Intermediate",
        "Problem Solving",
        55,
        "Explain problems and possible solutions.",
        "When students struggle with pronunciation, regular speaking practice can help them become more confident.",
        "When students struggle with pronunciation, regular speaking practice can help them become more confident.",
        [
            {"word": "Struggle", "meaning": "Have difficulty doing something"},
            {"word": "Pronunciation", "meaning": "The way a word is spoken"},
            {"word": "Confident", "meaning": "Feeling sure about yourself"}
        ],
        [
            "The problem is difficult.",
            "We need a solution.",
            "Practice can improve confidence."
        ]
    ),

    make_lesson(
        10,
        "Intermediate",
        "Storytelling",
        60,
        "Create a short structured story.",
        "One evening, I was walking home when I noticed a small dog near the road. I stopped and helped it find its owner.",
        "One evening, I was walking home when I noticed a small dog near the road. I stopped and helped it find its owner.",
        [
            {"word": "Noticed", "meaning": "Became aware of something"},
            {"word": "Owner", "meaning": "A person who possesses something"},
            {"word": "Stopped", "meaning": "Ceased moving"}
        ],
        [
            "One evening, something happened.",
            "I noticed a problem.",
            "Finally, everything was solved."
        ]
    ),

    make_lesson(
        11,
        "Advanced",
        "Technology and Society",
        65,
        "Discuss how technology affects society.",
        "Artificial intelligence is transforming education by enabling personalized learning experiences.",
        "Artificial intelligence is transforming education by enabling personalized learning experiences.",
        [
            {"word": "Transform", "meaning": "Change significantly"},
            {"word": "Personalized", "meaning": "Designed for a particular person"},
            {"word": "Enable", "meaning": "Make something possible"}
        ],
        [
            "Technology changes education.",
            "AI enables personalized learning.",
            "Digital tools improve access."
        ]
    ),

    make_lesson(
        12,
        "Advanced",
        "Environment",
        70,
        "Discuss environmental problems and solutions.",
        "Environmental protection requires cooperation between governments, businesses and individuals.",
        "Environmental protection requires cooperation between governments, businesses and individuals.",
        [
            {"word": "Environmental", "meaning": "Related to the natural world"},
            {"word": "Protection", "meaning": "Keeping something safe"},
            {"word": "Cooperation", "meaning": "Working together"}
        ],
        [
            "Climate change affects everyone.",
            "Environmental protection is important.",
            "People must cooperate."
        ]
    ),

    make_lesson(
        13,
        "Advanced",
        "Education and Learning",
        75,
        "Discuss modern education and lifelong learning.",
        "Education should encourage learners to think critically, solve problems and continue learning throughout their lives.",
        "Education should encourage learners to think critically, solve problems and continue learning throughout their lives.",
        [
            {"word": "Critically", "meaning": "Using careful and logical judgement"},
            {"word": "Lifelong", "meaning": "Continuing throughout life"},
            {"word": "Encourage", "meaning": "Give support or confidence"}
        ],
        [
            "Students should think critically.",
            "Learning can continue throughout life.",
            "Teachers encourage curiosity."
        ]
    ),

    make_lesson(
        14,
        "Advanced",
        "Professional Communication",
        80,
        "Use formal language in professional situations.",
        "Effective professional communication requires clarity, appropriate tone and careful organization of information.",
        "Effective professional communication requires clarity, appropriate tone and careful organization of information.",
        [
            {"word": "Effective", "meaning": "Successful in producing a result"},
            {"word": "Appropriate", "meaning": "Suitable for a situation"},
            {"word": "Organization", "meaning": "Arranging information systematically"}
        ],
        [
            "Please find the requested information attached.",
            "I would appreciate your response.",
            "Thank you for your consideration."
        ]
    ),

    make_lesson(
        15,
        "Advanced",
        "Debate and Argument",
        85,
        "Present arguments and respond to opposing views.",
        "A strong argument should be supported by reliable evidence while acknowledging reasonable opposing perspectives.",
        "A strong argument should be supported by reliable evidence while acknowledging reasonable opposing perspectives.",
        [
            {"word": "Argument", "meaning": "A reason supporting an idea"},
            {"word": "Evidence", "meaning": "Information supporting a claim"},
            {"word": "Perspective", "meaning": "A particular way of viewing something"}
        ],
        [
            "The evidence supports this argument.",
            "Another perspective should be considered.",
            "I understand the opposing view."
        ]
    ),

    make_lesson(
        16,
        "Advanced",
        "Critical Thinking",
        90,
        "Analyse information and reach reasoned conclusions.",
        "Critical thinking involves evaluating evidence, identifying assumptions and reaching conclusions based on logical reasoning.",
        "Critical thinking involves evaluating evidence, identifying assumptions and reaching conclusions based on logical reasoning.",
        [
            {"word": "Evaluate", "meaning": "Judge the value or quality"},
            {"word": "Assumption", "meaning": "Something accepted as true without proof"},
            {"word": "Conclusion", "meaning": "A judgement reached after consideration"}
        ],
        [
            "We should evaluate the evidence.",
            "The conclusion must be logical.",
            "Do not make unsupported assumptions."
        ]
    ),

    make_lesson(
        17,
        "Advanced",
        "Academic Discussion",
        93,
        "Participate in formal academic discussions.",
        "Academic discussions require precise language, evidence-based reasoning and respectful engagement with different interpretations.",
        "Academic discussions require precise language, evidence-based reasoning and respectful engagement with different interpretations.",
        [
            {"word": "Precise", "meaning": "Exact and accurate"},
            {"word": "Interpretation", "meaning": "An explanation of meaning"},
            {"word": "Engagement", "meaning": "Active participation"}
        ],
        [
            "The evidence suggests another interpretation.",
            "This argument requires further analysis.",
            "I respectfully disagree."
        ]
    ),

    make_lesson(
        18,
        "Advanced",
        "Advanced Fluency",
        96,
        "Develop natural and sophisticated communication.",
        "Fluent communication requires flexibility, precise vocabulary, appropriate expressions and the ability to adapt language to different contexts.",
        "Fluent communication requires flexibility, precise vocabulary, appropriate expressions and the ability to adapt language to different contexts.",
        [
            {"word": "Flexibility", "meaning": "Ability to adapt"},
            {"word": "Sophisticated", "meaning": "Highly developed or complex"},
            {"word": "Context", "meaning": "The situation surrounding something"}
        ],
        [
            "Language should adapt to context.",
            "Fluency requires flexibility.",
            "Precise vocabulary improves communication."
        ]
    )
]


# ============================================================
# MALAYALAM LESSONS
# ============================================================

MALAYALAM_LESSONS = [

    make_lesson(
        1,
        "Beginner",
        "സ്വയം പരിചയപ്പെടാം",
        10,
        "അടിസ്ഥാന പരിചയപ്പെടുത്തലുകളും വ്യക്തിഗത വിവരങ്ങളും പഠിക്കാം.",
        "Hello. My name is Alex. I am a student. I live in India.",
        "ഹലോ. എന്റെ പേര് അലക്സ് ആണ്. ഞാൻ ഒരു വിദ്യാർത്ഥിയാണ്. ഞാൻ ഇന്ത്യയിലാണ് താമസിക്കുന്നത്.",
        [
            {"word": "ഹലോ", "meaning": "അഭിവാദ്യം"},
            {"word": "വിദ്യാർത്ഥി", "meaning": "പഠിക്കുന്ന വ്യക്തി"},
            {"word": "താമസിക്കുക", "meaning": "ഒരു സ്ഥലത്ത് ജീവിക്കുക"}
        ],
        [
            "എന്റെ പേര് ജോൺ ആണ്.",
            "ഞാൻ ഒരു വിദ്യാർത്ഥിയാണ്.",
            "ഞാൻ കേരളത്തിലാണ് താമസിക്കുന്നത്."
        ]
    ),

    make_lesson(
        2,
        "Beginner",
        "ദൈനംദിന പ്രവർത്തനങ്ങൾ",
        15,
        "ദിവസവും ചെയ്യുന്ന കാര്യങ്ങളെക്കുറിച്ച് പഠിക്കാം.",
        "I wake up early. I eat breakfast. Then I go to college.",
        "ഞാൻ നേരത്തെ എഴുന്നേൽക്കും. ഞാൻ പ്രഭാതഭക്ഷണം കഴിക്കും. പിന്നീട് ഞാൻ കോളേജിൽ പോകും.",
        [
            {"word": "എഴുന്നേൽക്കുക", "meaning": "ഉറക്കത്തിൽ നിന്ന് എഴുന്നേൽക്കുക"},
            {"word": "പ്രഭാതഭക്ഷണം", "meaning": "ദിവസത്തിലെ ആദ്യ ഭക്ഷണം"},
            {"word": "കോളേജ്", "meaning": "ഉന്നത വിദ്യാഭ്യാസ സ്ഥാപനം"}
        ],
        [
            "ഞാൻ നേരത്തെ എഴുന്നേൽക്കും.",
            "ഞാൻ പ്രഭാതഭക്ഷണം കഴിക്കും.",
            "ഞാൻ കോളേജിൽ പോകും."
        ]
    ),

    make_lesson(
        3,
        "Beginner",
        "കുടുംബം",
        20,
        "കുടുംബാംഗങ്ങളെ വിവരിക്കാൻ പഠിക്കാം.",
        "I have a small family. My father works in an office and my mother is a teacher.",
        "എനിക്ക് ഒരു ചെറിയ കുടുംബമുണ്ട്. എന്റെ അച്ഛൻ ഓഫീസിൽ ജോലി ചെയ്യുന്നു. എന്റെ അമ്മ അധ്യാപികയാണ്.",
        [
            {"word": "കുടുംബം", "meaning": "ബന്ധമുള്ള ആളുകളുടെ കൂട്ടം"},
            {"word": "അച്ഛൻ", "meaning": "പുരുഷ മാതാപിതാവ്"},
            {"word": "അമ്മ", "meaning": "സ്ത്രീ മാതാപിതാവ്"}
        ],
        [
            "ഇത് എന്റെ അച്ഛനാണ്.",
            "ഇത് എന്റെ അമ്മയാണ്.",
            "എനിക്ക് ഒരു സഹോദരനുണ്ട്."
        ]
    ),

    make_lesson(
        4,
        "Beginner",
        "ഭക്ഷണവും പാനീയങ്ങളും",
        25,
        "ഭക്ഷണത്തെക്കുറിച്ചും ഇഷ്ടങ്ങളെക്കുറിച്ചും സംസാരിക്കാൻ പഠിക്കാം.",
        "I like rice, vegetables and fruit. I usually drink water with my meals.",
        "എനിക്ക് ചോറ്, പച്ചക്കറികൾ, പഴങ്ങൾ എന്നിവ ഇഷ്ടമാണ്. ഞാൻ സാധാരണയായി ഭക്ഷണത്തോടൊപ്പം വെള്ളം കുടിക്കും.",
        [
            {"word": "പച്ചക്കറി", "meaning": "ഭക്ഷണമായി ഉപയോഗിക്കുന്ന സസ്യഭാഗം"},
            {"word": "പഴം", "meaning": "ഭക്ഷ്യയോഗ്യമായ മധുരമുള്ള സസ്യഭാഗം"},
            {"word": "സാധാരണയായി", "meaning": "മിക്ക സമയത്തും"}
        ],
        [
            "എനിക്ക് പച്ചക്കറികൾ ഇഷ്ടമാണ്.",
            "ഞാൻ വെള്ളം കുടിക്കുന്നു.",
            "എന്റെ ഇഷ്ടപ്പെട്ട ഭക്ഷണം ചോറാണ്."
        ]
    ),

    make_lesson(
        5,
        "Beginner",
        "സ്ഥലങ്ങളും ദിശകളും",
        30,
        "അടിസ്ഥാന ദിശകളും സ്ഥലങ്ങളും പഠിക്കാം.",
        "The library is next to the classroom. The cafeteria is behind the main building.",
        "ലൈബ്രറി ക്ലാസ് മുറിയുടെ അടുത്താണ്. കഫറ്റീരിയ പ്രധാന കെട്ടിടത്തിന്റെ പിന്നിലാണ്.",
        [
            {"word": "അടുത്ത്", "meaning": "അരികിൽ"},
            {"word": "പിന്നിൽ", "meaning": "പിറകുവശത്ത്"},
            {"word": "ലൈബ്രറി", "meaning": "പുസ്തകങ്ങൾ ഉള്ള സ്ഥലം"}
        ],
        [
            "ബാങ്ക് കടയുടെ അടുത്താണ്.",
            "ഇടത്തേക്ക് തിരിയുക.",
            "സ്കൂൾ പാർക്കിന് എതിർവശത്താണ്."
        ]
    )
,
    make_lesson(6, "Intermediate", "കഴിഞ്ഞ അനുഭവങ്ങൾ", 40, "കഴിഞ്ഞകാല സംഭവങ്ങളെക്കുറിച്ച് സംസാരിക്കാം.", "Last year, I visited a new city with my friends.", "കഴിഞ്ഞ വർഷം ഞാൻ സുഹൃത്തുക്കളോടൊപ്പം ഒരു പുതിയ നഗരം സന്ദർശിച്ചു.", [{"word":"സന്ദർശിക്കുക","meaning":"ഒരു സ്ഥലത്തേക്ക് പോകുക"},{"word":"കഴിഞ്ഞ വർഷം","meaning":"ഇതിന് മുമ്പുള്ള വർഷം"},{"word":"അനുഭവം","meaning":"നമുക്ക് സംഭവിക്കുന്ന ഒരു കാര്യം"}], ["ഞാൻ കഴിഞ്ഞ മാസം കൊച്ചി സന്ദർശിച്ചു.", "ഞങ്ങൾ നഗരം ചുറ്റി കണ്ടു.", "അത് നല്ലൊരു അനുഭവമായിരുന്നു."]),
    make_lesson(7, "Intermediate", "ഭാവി പദ്ധതികൾ", 45, "ഭാവിയിലെ പദ്ധതികളെക്കുറിച്ച് സംസാരിക്കാം.", "Next year, I plan to improve my English.", "അടുത്ത വർഷം ഞാൻ എന്റെ ഇംഗ്ലീഷ് മെച്ചപ്പെടുത്താൻ പദ്ധതിയിടുന്നു.", [{"word":"പദ്ധതി","meaning":"ഭാവിയിൽ ചെയ്യാൻ ഉദ്ദേശിക്കുന്ന കാര്യം"},{"word":"മെച്ചപ്പെടുത്തുക","meaning":"കൂടുതൽ നല്ലതാക്കുക"},{"word":"അടുത്ത വർഷം","meaning":"വരാനിരിക്കുന്ന വർഷം"}], ["ഞാൻ നാളെ പഠിക്കും.", "ഞാൻ യാത്ര ചെയ്യാൻ പദ്ധതിയിടുന്നു.", "എന്റെ ഇംഗ്ലീഷ് മെച്ചപ്പെടുത്തണം."]),
    make_lesson(8, "Intermediate", "അഭിപ്രായങ്ങൾ", 50, "അഭിപ്രായങ്ങൾ പറയാനും കാരണം വിശദീകരിക്കാനും പഠിക്കാം.", "In my opinion, regular practice is important.", "എന്റെ അഭിപ്രായത്തിൽ, സ്ഥിരമായ പരിശീലനം പ്രധാനമാണ്.", [{"word":"അഭിപ്രായം","meaning":"ഒരാൾ ചിന്തിക്കുന്ന കാര്യം"},{"word":"സ്ഥിരമായ","meaning":"തുടർച്ചയായി നടക്കുന്ന"},{"word":"പരിശീലനം","meaning":"ഒരു കഴിവ് മെച്ചപ്പെടുത്താൻ ആവർത്തിച്ച് ചെയ്യുന്നത്"}], ["എന്റെ അഭിപ്രായത്തിൽ ഇത് നല്ലതാണ്.", "പരിശീലനം പ്രധാനമാണെന്ന് ഞാൻ വിശ്വസിക്കുന്നു.", "നിങ്ങളുടെ ആശയത്തോട് ഞാൻ യോജിക്കുന്നു."]),
    make_lesson(9, "Advanced", "പ്രശ്നപരിഹാരം", 55, "പ്രശ്നങ്ങളും അവയ്ക്കുള്ള പരിഹാരങ്ങളും വിശദീകരിക്കാം.", "Regular speaking practice can improve confidence.", "സ്ഥിരമായ സംസാര പരിശീലനം ആത്മവിശ്വാസം മെച്ചപ്പെടുത്താൻ സഹായിക്കും.", [{"word":"പ്രശ്നം","meaning":"പരിഹരിക്കേണ്ട ബുദ്ധിമുട്ട്"},{"word":"പരിഹാരം","meaning":"ഒരു പ്രശ്നം പരിഹരിക്കുന്ന മാർഗം"},{"word":"ആത്മവിശ്വാസം","meaning":"സ്വന്തം കഴിവിലുള്ള വിശ്വാസം"}], ["ഈ പ്രശ്നം ബുദ്ധിമുട്ടാണ്.", "നമുക്ക് ഒരു പരിഹാരം വേണം.", "പരിശീലനം ആത്മവിശ്വാസം വർധിപ്പിക്കും."]),
    make_lesson(10, "Advanced", "കഥപറച്ചിൽ", 60, "ലളിതമായ ഒരു കഥ ക്രമത്തിൽ പറയാൻ പഠിക്കാം.", "One evening, I helped a lost dog find its owner.", "ഒരു വൈകുന്നേരം, ഉടമയെ നഷ്ടപ്പെട്ട ഒരു നായയെ അതിന്റെ ഉടമയെ കണ്ടെത്താൻ ഞാൻ സഹായിച്ചു.", [{"word":"വൈകുന്നേരം","meaning":"ദിവസത്തിന്റെ സായാഹ്ന സമയം"},{"word":"ഉടമ","meaning":"ഒരു വസ്തുവിനെയോ മൃഗത്തെയോ കൈവശം വയ്ക്കുന്ന വ്യക്തി"},{"word":"സഹായിക്കുക","meaning":"ആവശ്യത്തിലുള്ള ഒരാളെ സഹായിക്കുക"}], ["ഒരു ദിവസം ഒരു സംഭവം ഉണ്ടായി.", "ഞാൻ ഒരു പ്രശ്നം ശ്രദ്ധിച്ചു.", "അവസാനം പ്രശ്നം പരിഹരിച്ചു."])

]


# ============================================================
# SPANISH LESSONS
# ============================================================

SPANISH_LESSONS = [

    make_lesson(
        1,
        "Beginner",
        "Presentarse",
        10,
        "Aprende a presentarte y dar información personal.",
        "Hello. My name is Alex. I am a student. I live in India.",
        "Hola. Me llamo Alex. Soy estudiante. Vivo en India.",
        [
            {"word": "Hola", "meaning": "Un saludo"},
            {"word": "Estudiante", "meaning": "Una persona que estudia"},
            {"word": "Vivir", "meaning": "Tener el hogar en un lugar"}
        ],
        [
            "Me llamo John.",
            "Soy estudiante.",
            "Vivo en Kerala."
        ]
    ),

    make_lesson(
        2,
        "Beginner",
        "Actividades diarias",
        15,
        "Habla sobre las cosas que haces todos los días.",
        "I wake up at seven o'clock. I eat breakfast. Then I go to college.",
        "Me despierto a las siete. Desayuno. Después voy a la universidad.",
        [
            {"word": "Despertarse", "meaning": "Dejar de dormir"},
            {"word": "Desayuno", "meaning": "Primera comida del día"},
            {"word": "Universidad", "meaning": "Institución de educación superior"}
        ],
        [
            "Me despierto temprano.",
            "Desayuno.",
            "Voy a la universidad."
        ]
    ),

    make_lesson(
        3,
        "Beginner",
        "La familia",
        20,
        "Aprende a describir a los miembros de tu familia.",
        "I have a small family. My father works in an office and my mother is a teacher.",
        "Tengo una familia pequeña. Mi padre trabaja en una oficina y mi madre es profesora.",
        [
            {"word": "Familia", "meaning": "Personas relacionadas contigo"},
            {"word": "Padre", "meaning": "Progenitor masculino"},
            {"word": "Madre", "meaning": "Progenitora femenina"}
        ],
        [
            "Este es mi padre.",
            "Ella es mi madre.",
            "Tengo un hermano."
        ]
    ),

    make_lesson(
        4,
        "Beginner",
        "Comida y bebidas",
        25,
        "Habla sobre tus preferencias de comida.",
        "I like rice, vegetables and fruit. I usually drink water with my meals.",
        "Me gusta el arroz, las verduras y la fruta. Normalmente bebo agua con mis comidas.",
        [
            {"word": "Verdura", "meaning": "Planta utilizada como alimento"},
            {"word": "Fruta", "meaning": "Parte comestible y dulce de una planta"},
            {"word": "Normalmente", "meaning": "La mayoría de las veces"}
        ],
        [
            "Me gustan las verduras.",
            "Bebo agua.",
            "Mi comida favorita es el arroz."
        ]
    ),

    make_lesson(
        5,
        "Beginner",
        "Lugares y direcciones",
        30,
        "Aprende direcciones y lugares básicos.",
        "The library is next to the classroom. The cafeteria is behind the main building.",
        "La biblioteca está al lado del aula. La cafetería está detrás del edificio principal.",
        [
            {"word": "Al lado", "meaning": "Junto a algo"},
            {"word": "Detrás", "meaning": "En la parte posterior"},
            {"word": "Biblioteca", "meaning": "Lugar donde hay libros"}
        ],
        [
            "El banco está cerca de la tienda.",
            "Gira a la izquierda.",
            "La escuela está enfrente del parque."
        ]
    )
,
    make_lesson(6, "Intermedio", "Experiencias pasadas", 40, "Habla sobre acontecimientos del pasado.", "Last year, I visited a new city with my friends.", "El año pasado visité una ciudad nueva con mis amigos.", [{"word":"Visitar","meaning":"Ir a un lugar"},{"word":"Año pasado","meaning":"El año anterior"},{"word":"Experiencia","meaning":"Algo que te sucede"}], ["Visité Kochi el mes pasado.", "Exploramos la ciudad.", "Fue una buena experiencia."]),
    make_lesson(7, "Intermedio", "Planes futuros", 45, "Habla sobre planes e intenciones futuras.", "Next year, I plan to improve my English.", "El próximo año, planeo mejorar mi inglés.", [{"word":"Plan","meaning":"Una intención para el futuro"},{"word":"Mejorar","meaning":"Hacerse mejor"},{"word":"Próximo","meaning":"Que viene después"}], ["Estudiaré mañana.", "Planeo viajar.", "Quiero mejorar mi español."]),
    make_lesson(8, "Intermedio", "Opiniones", 50, "Expresa opiniones y explica tus razones.", "In my opinion, regular practice is important.", "En mi opinión, la práctica regular es importante.", [{"word":"Opinión","meaning":"Lo que una persona piensa"},{"word":"Regular","meaning":"Que ocurre de forma constante"},{"word":"Práctica","meaning":"Actividad repetida para mejorar una habilidad"}], ["En mi opinión, esto es útil.", "Creo que practicar es importante.", "Estoy de acuerdo con tu idea."]),
    make_lesson(9, "Avanzado", "Resolver problemas", 55, "Explica problemas y posibles soluciones.", "Regular speaking practice can improve confidence.", "La práctica regular de conversación puede mejorar la confianza.", [{"word":"Problema","meaning":"Una dificultad que necesita solución"},{"word":"Solución","meaning":"Una forma de resolver un problema"},{"word":"Confianza","meaning":"Seguridad en uno mismo"}], ["El problema es difícil.", "Necesitamos una solución.", "La práctica puede mejorar la confianza."]),
    make_lesson(10, "Avanzado", "Contar historias", 60, "Crea y cuenta una historia breve y ordenada.", "One evening, I helped a lost dog find its owner.", "Una tarde, ayudé a un perro perdido a encontrar a su dueño.", [{"word":"Tarde","meaning":"Parte del día antes de la noche"},{"word":"Perdido","meaning":"Que no sabe dónde está"},{"word":"Dueño","meaning":"Persona que posee algo"}], ["Una tarde ocurrió algo.", "Noté un problema.", "Finalmente, todo se solucionó."])

]


# ============================================================
# GET ALL LESSONS
# ============================================================

def get_all_lessons(language="English"):

    if language == "Malayalam":
        return MALAYALAM_LESSONS

    if language == "Spanish":
        return SPANISH_LESSONS

    return ENGLISH_LESSONS


# ============================================================
# GET ONE LESSON
# ============================================================

def get_lesson_by_id(
    lesson_id,
    language="English"
):

    lessons = get_all_lessons(language)

    for lesson in lessons:

        if lesson["id"] == int(lesson_id):
            return lesson

    return None