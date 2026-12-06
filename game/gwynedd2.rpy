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
        
    jump bedroom