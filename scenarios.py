def get_roast(user_input):
    # Normalize the input to handle any capitalization or extra spaces
    clean_plan = user_input.strip().lower()

    roast_map = {
        "showering": [
            "You’re really acting like a shower is going to wash away the mid energy you’ve been radiating all week.",
            "Water bills are up and your vibes are down; this is officially a catastrophic waste of resources.",
            "Imagine thinking basic hygiene is a 'move'—you are truly cooked and the delulu is real."
        ],
        "brushing": [
            "Brushing your teeth won't change the fact that every word coming out of your mouth today has been a flop.",
            "Minty fresh breath won't hide the absolute decay of your social battery at this intensity.",
            "You're out here fighting plaque while your life goals are fighting for oxygen in the trenches."
        ],
        "cooking": [
            "Calling this 'cooking' is a stretch; you’re basically just performing a high-stakes science experiment on your stomach.",
            "The smoke alarm is the only thing in this house that’s actually hype for your culinary era.",
            "You’re entering the kitchen with main character energy but leaving with a DoorDash order and a burnt pan."
        ],
        "writing": [
            "Your word count is high but the quality is giving 'first draft of a fever dream' and honestly, it’s mid.",
            "That cursor is blinking because it’s as confused by your plot points as your future readers will be.",
            "You’re out here trying to be the next great novelist while your grammar is still in its flop era."
        ],
        "reading": [
            "Staring at words for three hours doesn't count as a hobby if you've been on page five the entire time.",
            "You’re buying books just for the aesthetic, which is high-key peak delulu behavior.",
            "The only thing you're actually reading right now is the room, and the room says you're being pretentious."
        ],
        "drinking": [
            "Hydration is cool, but your obsession with that emotional support water bottle is getting weird.",
            "If that’s caffeine, your heart rate is about to reach 'Total Ruin' before you even finish the cup.",
            "You’re sipping like you’ve got everything under control when we all know your life is a chaotic loading screen."
        ],
        "eating": [
            "Watching you eat this is like watching a slow-motion car crash of nutritional decisions.",
            "You’re acting like this is a gourmet experience, but it’s actually just a struggle meal in 4k.",
            "The calories are up but the vibes are down—this is officially a mid-tier snack choice."
        ],
        "coding": [
            "Your code has more bugs than a 2026 summer camp; it’s not a feature, it’s a catastrophic failure.",
            "Stack Overflow is tired of carrying your entire career while you just copy-paste your way into a flop.",
            "You call it 'debugging,' but everyone else calls it 'staring at a screen until your brain hits 404'."
        ],
        "going to a certain place": [
            "Traveling there is a bold move considering your sense of direction is currently in its flop era.",
            "You’re going to show up late with 'main character' energy only to find out you're the background extra.",
            "The destination is hype, but your itinerary is giving 'unorganized chaos' and I’m concerned."
        ],
        "shopping": [
            "Your bank account is screaming in the group chat while you’re out here buying things you’ll never wear.",
            "That outfit isn't a 'slay,' it’s a cry for help from someone who is deeply delulu about their style.",
            "Retail therapy won't fix the fact that your decision-making skills are at a 'Total Ruin' intensity."
        ],
        "exams": [
            "Your brain cells are currently on a coffee break while your GPA is fighting for its life in the trenches.",
            "That study guide is looking more like a 'random guess guide' because you are objectively unprepared.",
            "You’re entering the exam room with big dreams and leaving with a side-character transcript."
        ],
        "chatting": [
            "The 'read' receipts are on, but your personality is currently 'off'—this conversation is a flop.",
            "You’re typing paragraphs to someone who is replying with 'k'—the delulu is reaching new heights.",
            "Your yapping levels are at 100% while the actual substance of your texts is sitting at a cool zero."
        ],
        "talking": [
            "You’re talking a lot for someone who has absolutely nothing of value to contribute to the vibe.",
            "The sound of your own voice is the only thing you're interested in right now, and it’s giving mid.",
            "Every sentence you start is a new opportunity for people to realize you’re just winging it."
        ],
        "typing": [
            "The WPM is high, but the accuracy is low—just like your general approach to life lately.",
            "You’re typing like you’re in a hacker movie, but you’re actually just failing to log into your email.",
            "That mechanical keyboard is loud, but your actual output is suspiciously quiet and low-effort."
        ],
        "playing": [
            "Your gaming skills are so mid that the NPCs are actually starting to feel sorry for you.",
            "You’re blaming the lag for your lack of talent, which is the most basic 'cooked' excuse in the book.",
            "Losing this hard wasn't part of the plan, but here you are, a professional at catching 'L's."
        ],
        "studying": [
            "Staring at a highlighter for an hour is not 'studying,' it’s just colorful procrastination.",
            "You’ve got fifteen tabs open and zero information actually entering your brain—it’s a catastrophic flop.",
            "You’re 'in the zone,' but the zone is actually just a YouTube spiral that has nothing to do with your degree."
        ],
        "family gatherings": [
            "Your relatives are about to ask about your life goals, and we both know the answer is just a loading screen.",
            "Trying to blend in here is a flop because your 'mysterious' vibe is actually just awkward silence.",
            "The food is the only thing at this gathering that isn't mid, which is a direct roast to your social battery."
        ],
        "opening up to a person": [
            "Sharing your feelings right now is a catastrophic move because your emotional maturity is still in beta.",
            "You’re giving them the 'real you,' but the real you is currently under-construction and missing core features.",
            "Expectations: deep connection. Reality: they’re going to leave you on read because this is too much."
        ],
        "expressing yourself in a new place": [
            "The 'ice break' is actually just you falling into freezing water while everyone else watches in 4k.",
            "Your attempts at being relatable are coming off as a glitch in the simulation of social interaction.",
            "You’re trying to be the main character in a room full of people who don't even know your name yet."
        ],
        "travelling in a public vehicle": [
            "Your 'main character' window stare is ruined by the fact that the bus is forty minutes late.",
            "Sitting in public transit while your life is in 'Total Ruin' is a poetic but ultimately mid vibe.",
            "The person next to you is judging your playlist, and honestly, based on your taste, they’re right."
        ],
        "trying to blend in": [
            "You’re trying so hard to fit in that you’ve actually become a background texture in your own life.",
            "The different interests of others are highlight-reels, while your interest is just 'existing'—it’s a flop.",
            "Camouflage doesn't work when your awkward energy is vibrating at a frequency everyone can hear."
        ],
        "different views with friends": [
            "You’re out here fighting for your life in the group chat over a take that is objectively mid.",
            "Friendship is magic until your 'different views' reveal that you’re actually just being difficult.",
            "The vibe shift is real, and you’re the one who caused the catastrophic drop in social equity."
        ]
    }

    # Default fallback for unmapped inputs
    default_roast = [
        f"Doing '{user_input}' is a move so mid that the AI didn't even bother to pre-write a roast for it.",
        "The chaos is high, the success rate is zero, and your reputation is officially cooked.",
        "You’re really out here thinking this is a vibe when it's actually just a glitch in the simulation."
    ]

    points = roast_map.get(clean_plan, default_roast)
    
    # Return formatted HTML bullet points
    return f"<ul><li>{points[0]}</li><li>{points[1]}</li><li>{points[2]}</li></ul>"