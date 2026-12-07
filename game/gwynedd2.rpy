label gwyBreak2:
    $ gw.show("idle",genpos,dis,true)
    if (gw.denied):
        $ gw.refuse()
    r2 "Hi again, [pname]!"
    if (hallBanned):
        r2 "Good to see you in good health, especially after what happened this morning."
        $ gw.show("pout",genpos,None,false)
        r2 "What were you thinking, going off into that hallway all alone like that?"
        p "I guess I was thinking that the hallways would be normal. I mean, people hang out in them all the time, right? Besides, who could've predicted the evil entity that wants you dead?"
        r2 "Fair enough, but you still went off into the hallways without letting anyone know that you were doing that AND you put yourself in grave danger, regardless of whether you meant to or not."
        r2 "You really made us get worried about you, you know!"
        p "I'm sorry..."
        r2 "If you're sorry, then please promise me that you won't put yourself in unnecessary danger."
        r2 "And no trying to play around it with 'I thought it necessary at the time'. You know what unnecessary means."
        r2 "Besides, if it's really necessary, we'll be here to help you. That's what friends are for, after all!"
        r2 "So can you promise me that?"
        p "Okay."
        r2 "No breaking it, okay? Or I'll be REALLY mad."
        play sound "Achievement.ogg"
        "You made a promise to Gwynedd!"
        "This will prevent you from taking certain actions, and if you break it, Gwynedd will know."
        $ gw.oathBound = true
        $ gw.show("idle",genpos,none,false)
        r2 "Thanks for that! I know it was pretty sudden and probably at least a bit annoying, but I really want to make sure that you keep yourself safe. Kys and all, you know?"
        pause 1.0
        r2 "Oh wait, is that not what that means?"
        p "I... don't think so?"
        r2 "Oh. Well, I guess we can ignore that and move on to the topic of our conversation for today!"
    menu:
        r2 "So, what do you want to talk about? If you want to go somewhere, that's fine too!"
        "What do you like to do?":
            r2 "Ah, like in my spare time?"
            p "Yup! I thought it would be nice to get to know you better, seeing as we'll be in the same class for this entire school year."
            r2 "I appreciate that! It's nice to know hat you do want to get to know me better."
            r2 "Let's see here..."
            r2 "I enjoy reading a lot. Mostly fiction, but it is fun to learn about things by reading too."
            p "Oh, that's nice! What genres do you particularly like?"
            r2 "Hmm... I think I like reading fantasy and historical fiction. I really like reading romance novels too, although it can be difficult to find good ones sometimes."
            r2 "I guess my favorite implementations of romance usually occur when there's really interesting worldbuilding or characters to go along with it."

            r2 "For example, if there's an interesting magic system or bureaucracy in a kingdom or something, I'm probably going to get hooked."
            r2 "I also really like when the romance is really cute and stuff. I'm not entirely sure on my criteria for what counts as cute, though. I guess it's fun to see them gradually fall, rather than it being really fast and stuff."
            r2 "It can get annoying when they take forever to actually get together, though."
            r2 "Oh! I remembered that there's this nice book I found recently. I think it's about a romance that forms between the heir to the Levant merchant family and the Skorgmiloquis heir during the revolution five hundred years ago!"
            p "Wait, really? That sounds pretty interesting!"
            r2 "Yeah! The really cool part for me is how the Levant heir, Ate Levant, struggles between her job that she was gven by her father, that being to ensnare the crown princess, Menodora, and her growing feelings for her."
            r2 "Of course, there's no records of there being a member of the House of Levant named Ate, but I do find it pretty cool how the author even added in an explanation for that in the ending parts."
            p "Oh, how so?"
            r2 "Well... Oh, it's a bit of a long story, but I'll try and go through it quickly. It's Menodora's birthday, and she's really deeply in love with Ate. Ate also likes her quite a bit, although she doesn't yet know how much."
            r2 "Ate gifts Menodora some throwing knives, since Ate's been trying to help Menodora discover her talents to help with her insecurities and together, they found out that she's a pretty precise thrower."
            r2 "Then Philocrates Levant, Ate's father and the father of the first king of Laventhyria after the state of emergency (which is actually supported by historical records) and his forces show up and capture Menodora. He gloats about how she fell right into his trap and Ate was only pretending to love her."
            r2 "So Menodora's heartbroken, and after Ate talks with her father, acting like the obedient agent of her faher's will she usually is, she feels really guilty about how much she hurt Menodora. Her father's ultimate goal in capturing Menodora was to use her to get to the Queen, and that's what happens. He now has the Queen under his control."
            r2 "So it's a pretty bad situation. Menodora's heeartbroken and in the prisons, and she's blaming herself for all the stuff that's happening to her mom and sister. Then Ate, who's been crying, comes in and confesses everything to Menodora, reminding her that she's an incredible person. Menodora breaks out of jail using the iron necklace Ate gave her and sneaks in through her window."
            r2 "From there, the two make a plan to save Menodora's mom and sister. They get them out, but they're being chased by the guards. The queen sacrifices herself so they can get away, but they're surrounded. Menodora throws a knife into Philocrates's eye, and they escape. As they're doing so, Philocrates curses Ate's name and tells his people to erase every trace of her."
            menu:
                p "Wow."
                "That was a pretty interesting story!":
                    r2 "I do like it quite a bit. It has some pretty interesting action scenes, and I really like how Ate teases Menodora throughout their interactions. It's such a fun sort of relationship, at least in stories."
                "I do believe that that was the most inane and tiresome drivel I have heard in my life.":
                    r2 "I suppose it's not for everyone. What I like is probably different from what you do. I do know that I have a tendency to focus a bit too much on my own enjoyment of something and not enough on its actual quality, so you're probably right on it being garbage."
                    

            
        "About that incident..." if gw.oathBound:
            r2 "Yeah, I guess it does make sense to talk about what happened with that."
            p "Yup."
            p "It was pretty scary. Let's see..."
            $ renpy.say(p,"I "+ pHallRoute[0]+".")
            if (len(pHallRoute)==1 and escItem != ""):
                $ renpy.say(p,"However, I decided to [escItem].")
            elif (len(pHallRoute) > 1):
                $ renpy.say(p,"I took out a [escItem] from the bag.")
                if (escItem == "rubber duck" and pHallRoute[1].find("in my hand")!= -1):
                    p "When I pushed the detonator, it [pHallRoute[1]]"
                elif (escItem == "rubber duck"):
                    p "I [pHallRoute[1]]"
                if (len(pHallRoute)>2):
                    p "In the end, I [pHallRoute[2].]"
            r2 "It certainly sounds like it was a harrowing experience. Was there anything you found particularly notable about the experience?"
            p "Well, it kept talking about how I was some kind of traitor or something. Some kind of deceiver who came from another realm to despoil this one, or something along those lines, and how something as despicable as myself needed to die."
            r2 "Well, that's certainly bizarre. Why would it think that? You're just an ordinary noble here. Or, well, as ordinary as a noble can be."
            p "I'm not too sure myself. Maybe it's possible that it thinks my soul looks foreign or something like that?"
            r2 "What does a foreign soul even look like?"
            p "You know about as well as I do, but it's the only theory I can sort of think of as being plausible..."
            r2 "It's all a very weird situation, that's for sure."
            r2 "But it really just emphasizes how important it is that we not let you go back into that hallway, or at least not alone."
            r2 "After all, that thing wants you dead."
            if (pHallWin):
                $ word = "You may have gotten away this time, but "
            else:
                $ word = "It failed to kill you this time, but "
            r2 "[word]next time, you may not be so lucky. As such, we need to make sure that there isn't a next time."
            r2 "I know Alva and Hoshi are both planning to ask you to promise that you won't go back in there alone too."
            p "Oh, really?"
            r2 "Yup! I think it's a good idea, since like I said, there's a creature that's trying to kill you in this school."
            r2 "Please, if you're going to go into the hallway, go with one or more of us. After all, it went to all that trouble to get you alone. Maybe it'll stay away if one of us is there. And if not, well, we can probably help fight it off better."
            r2 "I think Lily mentioned some kind of 'Divine Light' that's helpful against ghosts and apparitions, and she's trying to get her hands on some, so if we can get it, that'll be a useful tool."
            r2 "Anyway, that was a pretty enlightening conversation! I wonder what we should talk about next."
            play sound "Bell.ogg"
            r2 "I guess we'll be talking tomorrow, then! See you!"
            p "Bye!"
            $ gw.aff += 0.05
            jump bedroom
        "Never mind.":
            $ gw.refused()