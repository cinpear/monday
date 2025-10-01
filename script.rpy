# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define mc = Character("Kara")
define r = Character("Ruby")
define o = Character("Amber")
define y = Character("Marigold")
define g = Character("Willow")
define b = Character("Celeste")
define p = Character("Violet")
define truck = Character("Truck-kun")
define alarm = Character("Alarm Clock")

# The game starts here.

transform bounce:
    easein 0.15 yoffset -20
    easeout 0.15 yoffset 0
    easein 0.085 yoffset -5
    easeout 0.085 yoffset 0

default math_taken = False
default science_taken = False
default english_taken = False
default history_taken = False
default GPA = 0

label start:

    scene bg room

    "The sun is shining and the birds are singing"
    "You, however, are not singing"

    "You are very late for school"

    alarm "Rrrrrrrrrringgggggggg!!!"

    "Your alarm clock is going off. Again. As it has been for the past 15 minutes."

    show kara normal at center
    show kara normal at bounce

    mc "Ah! Why today of all days!"
    mc "It's literally the first day of school."
    mc "This is goind to leave such a bad first impression."
    mc "Why couldn't it have been any other day."
    mc "Just my luck..."
    mc "Ughhhhhhhh, I'm so cooked."
    mc "Better runnnnnn!!!"
    mc "I don't want to be lateeeeee"

    scene bg street

    "And run you did"

    show kara toast at center
    show kara toast at bounce
    mc "I gotta run faster, I can't be late on the first day!"
    "However, you forgot to look both ways before crossing the street"


    show kara toast at left with move
    show truck normal at right
    show truck normal at bounce
    mc "AAAAAAAAAAAAAHHHHHHHHHHHHHHHHHHHHH!"
    "You've met Truck-kun"

    truck "Hello! Please make sure to stay safe out there~"
    truck "Don't be like Kara!"
    truck "Look both ways before crossing the street,"
    truck "Wear a helmet while riding bikes,"
    truck "And don't take candy from strangers!"
    "Crashhhhhhhhhhh"
    show truck normal at bounce

    scene black
    mc "Huh, it's peaceful."
    mc "Nothing hurts at all..."
    mc "Is this what death feels like?"
    mc "Does this mean I'm missing the first day of school?"
    mc "Does this mean I died before finishing high school??!??"
    mc "Does this mean I die before GTA 6???"

    scene bg heaven with fade
    show kara normal at center
    show kara normal at bounce
    mc "Oh, it's beautiful."
    mc "I guess this is heaven."
    mc "It wouldn't be that bad to spend the rest of eternity here..."
    mc "So what happens now?"

    scene black with fade

    mc "Where am I going now?"
    mc "What's happening..."

    scene bg room

    alarm "Rrrrrrrrrringgggggggg!!!"

    "Your alarm clock is going off. Again. As it has been for the past 15 minutes."

    show kara normal at center
    show kara normal at bounce
    mc "Ah! Why today of all days!"
    mc "It's literally the first day of school."
    mc "This is going to leave such a bad first impression."
    mc "Ughhhhhhhh, why couldn't it have been any other day."
    mc "Just my luck..."
    mc "Oh I'm so cooked."
    mc "Better runnnnnn!!!"
    mc "I don't want to be lateeeeee"

    scene bg street
    show red normal at center
    show red normal at bounce
    r "Hey Kara, hurry up!"
    r "You're going to be late to school!"
    r "Wouldn't want you to be late on the first day."
    r "That wouldn't be good~"
    show red normal at right with move
    show kara normal at left
    show kara normal at bounce
    mc "Sorry Ruby, I don't know what happened."
    mc "I just overslept I guess."
    mc "Let's run!"

    "And they take off, looking both ways before crossing the street :D"

    scene bg classroom
    "RRrrrrrrringg!"
    show orange normal at center
    show orange normal at bounce
    o "Just in time you two!"
    show orange normal at left with move
    show yellow normal at center
    show yellow normal at bounce
    y "You're really beating the bell and it's only the first day!"
    show red normal at right
    show red normal at bounce
    r "Well if it wasn't for Kara being so late this morning..." 
    r "I would've gotten here earlier! Hmph."
    hide red normal
    hide orange normal
    hide yellow normal
    show kara normal at center
    show kara normal at bounce
    mc "Sorry, I just had a strange dream I think."
    mc "I must've missed my alarm by accident..."

    scene black with fade
    "Lunchtime approaches quickly..."
    "aka the best time of the day"
    scene bg classroom with fade

    show yellow normal at left
    show yellow normal at bounce
    y "Whew those first four periods were tough!"
    show green normal at right
    show green normal at bounce
    g "It's only the first day of school..."
    g "It always takes a bit to get back into the swing of things..."

    hide yellow normal
    hide green normal

    show blue normal at right
    show blue normal at bounce
    b "Speak for yourself, I never get into the \"swing of things\"."
    show purple normal at left
    show purple normal at bounce
    p "That's probably because you prefer being home 24/7~"
    b "What an astute observation."

    hide blue normal
    hide purple normal

    show red normal at left
    show red normal at bounce
    r "I can't wait for the first day to be over."
    r "School is such a drag..."
    show orange normal at right
    show orange normal at bounce
    o "Eat up yall!"
    o "Gotta keep your energy up for the rest of the day."
    o "Three more class periods remaining~"

    "RRrrrrrringgg!"

    scene black with fade

    "And thus, the day ends..."

    scene bg classroom with fade
    
    show blue normal at center
    show blue normal at bounce
    b "Ruby, Violet, and I are going to head to the mall."
    b "Where are you guys headed off to?"

    hide blue normal

    show green normal at center
    show green normal at bounce
    g "I might go this new cafe I've been meaning to try."
    show green normal at left with move
    show yellow normal at right
    show yellow normal at bounce
    y "Oooh that looks so cool!"
    y "Mind if I tag along?"

    hide green normal
    hide yellow normal

    show orange normal at center
    show orange normal at bounce
    o "I need to help my mom out with her restaurant."
    o "Speaking of which-"
    o "Ah! I'm going to be soooo late, gotta dash!"
    o "See yall tomorrow!"

    hide orange normal

    show red normal at center
    show red normal at bounce
    r "Hey Kara, how about you? What do you plan to do now that the day's over?"
    show kara normal at left
    show kara normal at bounce
    mc "Oh I might just do some studying..."
    r "Well don't let us hold you up!"
    hide red normal

    show yellow normal at right
    show yellow normal at bounce
    y "Good luck!"
    mc "Goodbye!"

    hide yellow normal
    hide kara normal

    show bg room
    
    show kara normal at center
    show kara normal at bounce
    mc "Time to study"
    mc "What should I start with?"

    menu:
        "Math" if not math_taken:
            mc "Why don't I do some math?"
            jump lMath

        "Science" if not science_taken:
            mc "Why don't I do some science?"
            jump lScience

        "English" if not english_taken:
            mc "Why don't I do some english?"
            jump lEnglish

        "History" if not history_taken:
            mc "Why don't I do some history?"
            jump lHistory

label lMath:
    $ math_taken = True
    mc "Hmmm... what's 84 / 3(4 + 3)?"
    menu:
        "4":
            mc "Is it... 4?"
            jump mathWrong
        "196":
            mc "Is it... 196?"
            $ GPA = GPA + 1
            jump mathRight
        "35":
            mc "Is it... 35?"
            jump mathWrong
        "336":
            mc "Is it... 336?"
            jump mathWrong

label mathWrong:
    mc "Oh..."
    mc "It seems like I did it wrong..."
    mc "The right answer should be 196."
    mc "I'll try harder next time!"
    jump choices

label mathRight:
    mc "Oh!"
    mc "I got it right!"
    mc "The answer is 196!"
    mc "Good job!"
    jump choices

label lScience:
    $ science_taken = True
    mc "What's the powerhouse... of the cell?"
    menu:
        "The mitochondria":
            mc "The... mitochondria?"
            $ GPA = GPA + 1
            jump scienceRight
        "The battery":
            mc "The... battery?"
            jump scienceWrong
        "The ribosomes":
            mc "The... ribosomes?"
            jump scienceWrong
        "The lightbulb":
            mc "The... lightbulb?"
            jump scienceWrong

label scienceWrong:
    mc "Oh..."
    mc "It seems like I did it wrong..."
    mc "The right answer should be the mitochondria."
    mc "I'll try harder next time!"
    jump choices

label scienceRight:
    mc "Oh!"
    mc "I got it right!"
    mc "The answer is the mitochondira!"
    mc "Good job!"
    jump choices

label lEnglish:
    $ english_taken = True
    mc "What part of speech is the word \"stunning\"?"
    menu:
        "A verb":
            mc "It's... a verb?"
            jump englishWrong
        "An adjective":
            mc "It's... an adjective?"
            $ GPA = GPA + 1
            jump englishRight
        "A noun":
            mc "It's... a noun?"
            jump englishWrong
        "An adverb":
            mc "It's... an adverb?"
            jump englishWrong

label englishWrong:
    mc "Oh..."
    mc "It seems like I did it wrong..."
    mc "The right answer should be that it's an adjective."
    mc "I'll try harder next time!"
    jump choices

label englishRight:
    mc "Oh!"
    mc "I got it right!"
    mc "The answer is that it's an adjective!"
    mc "Good job!"
    jump choices

label lHistory:
    $ history_taken = True
    mc "Who... was the first emperor of Rome?"
    menu:
        "Agustus":
            mc "I think it was... Agustus?"
            $ GPA = GPA + 1
            jump historyRight
        "Julius Ceaser":
            mc "I think it was... Julius Ceaser?"
            jump historyWrong
        "Tiberius":
            mc "I think it was... Tiberius?"
            jump historyWrong
        "Romulus":
            mc "I think it was... Romulus?"
            jump historyWrong

label historyWrong:
    mc "Oh..."
    mc "It seems like I did it wrong..."
    mc "The right answer should be Agustus."
    mc "I'll try harder next time!"
    jump choices

label historyRight:
    mc "Oh!"
    mc "I got it right!"
    mc "The answer is Agustus!"
    mc "Good job!"
    jump choices

label choices:
    mc "What should I study next..."
    menu:
        "Math" if not math_taken:
            mc "Why don't I do some math?"
            jump lMath

        "Science" if not science_taken:
            mc "Why don't I do some science?"
            jump lScience

        "English" if not english_taken:
            mc "Why don't I do some english?"
            jump lEnglish

        "History" if not history_taken:
            mc "Why don't I do some history?"
            jump lHistory
        
        "I'm done studying" if math_taken and science_taken and english_taken and history_taken:
            mc "Im done studying!"
            mc "I hope this is helpful for the rest of the year..."
            jump end_game

label end_game:
    show bg classroom
    "It's the last day of school"
    "It's time to receive your report cards"
    show kara normal at center
    show kara normal at bounce
    mc "I wonder what grade I'll get this year..."
    if GPA == 4:
        hide kara normal
        show bg a
        mc "Yay!! I'm an A student!"
        mc "The best of the best, I'm a true Asian."
        mc "I passed!"
    elif GPA == 3:
        hide kara normal
        show bg b
        mc "That's good! I'm a B student!"
        mc "Still room for improvement, but pretty good!"
        mc "I passed!"
    elif GPA == 2:
        hide kara normal
        show bg c
        mc "Oh phew, I'm a C student!"
        mc "Thank god I studied a bit~"
        mc "I passed!"
    elif GPA == 1:
        hide kara normal
        show bg d
        mc "Oh nooooo, I'm a D student."
        mc "I should work harder next year and stop bed rotting..."
        mc "I failed :("
    else:
        hide kara normal
        show bg f
        mc "Rats... I'm an F student."
        mc "Chat don't be like me."
        mc "I failed :("

    return
