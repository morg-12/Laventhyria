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
        r2 "Thanks for that! I know it was pretty sudden and probably at least a bit annoying, but I really want to make sure that you keep yourself safe. Kys and all, you know?"
        pause 1.0
        r2 "Oh wait, is that not what that means?"
        p "I... don't think so?"
        r2 "Oh. Well, I guess we can ignore that and move on to the topic of our conversation for today!"
    menu:
        r2 "So, what do you want to talk about?"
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
                    p ""
        "Never mind.":
            $ gw.refused()