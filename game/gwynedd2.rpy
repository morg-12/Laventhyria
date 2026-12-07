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
            $ gw.aff += 0.1
            jump bedroom
        "Never mind.":
            $ gw.refused()