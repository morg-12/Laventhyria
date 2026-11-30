label alvaBreak2:
    r1 "Hello once again, [pname]. It's nice to meet you."
    if (hallBanned):
        r1 "I'm glad to see you doing well, especially after the incident this morning."
        r1 "Please try and take better care of yourself. You really did make all of us quite worried, myself included."
        r1 "I know I must be sounding like a bit of an old coot, so I'll leave off on it for now, but I want you to promise me that you won't put yourself in any unnecessary danger, okay?"
        p "Okay."
        r1 "And don't try and circumvent this with the whole idea of 'I thought it necessary'. Even if you have a strong moral code or whatever, you must always remind yourself that to myself, and to the others, you are more important than any moral violations."
        r1 "What is more, if you feel the need to go forth like that, we will join you. After all, what kind of friends would we be if we could not even do that?"
        r1 "So please, swear it to me."
        p "I swear."
        r1 "Do you swear, upon your line, your life, and with any and all divine entities that may or may not exist as your witness, that you shall restrain yourself from making any unnecessarily dangerous moves, and that if you feel it necessary, you will consult with all of us on the topic?"
        p "Yes, I do."
        r1 "Then let it be known to all of the realms that you have sworn thus."
        play sound "Achievement.ogg"
        "You swore an oath to Alva!"
        "This will prevent you from taking certain actions, and if you break it, Alva will know."
        $ al.oathBound = true
        r1 "Thank you. If you speak to the others, they, too, will desire that you swear an oath to them."
        r1 "I'm sorry for making a whole scene. You didn't come to me to swear an oath or anything, after all!"
        r1 "I guess we should get on to the real reason why you're here!"
    menu:
        r1 "What would you like to talk about with me?"
        "Where have you been before?":
            r1 "In Laventhyria, you mean?"
            p "Yeah! After all, surely the heir to a long-standing noble family such as yours has travelled far."
            r1 "Well, actually, I haven't. Since I'm the heir and all, I'm usually treated as some kind of delicate object, to be kept inside and away from any threats."
            r1 "My status as the sole heir certainly hasn't helped with that. After all, if I die before taking the county, then Skorg will go off to some other branch. It would mean the end of over a millenium of the main line's unbroken rule."
            r1 "For a millennium, the throne has been held by an unbroken line that has gone from monarch to monarch, beginning with the heir to the Miloquis throne and the official merger of the houses and continuing, unbroken, from sovereign to sovereign, and after our house's fall, from countum to countum."
            r1 "I hold this legacy upon my shoulders. A legacy of conquest, of struggle, of defeat and resurgence."
            p "I... see."
            r1 "No, I don't think you do, but it's fine. I would consider you lucky, in fact, not to understand. It is a heavy burden, to hold a crown, and even more still to keep it. I pray that you shall never need to know such pain."
            r1 "But to answer your question, I have not travelled too much. Mainly to the capital region and the surrounding provinces, and now, here in the heart of Hyria."
            r1 "This site, where long ago, my ancestors swore an oath to each other, to unite their houses, their realms, and themselves, and to maintain said unity forevermore, is probably the farthest I have been from my homeland of Skorg. I think back in the day, this would have actually been Miloquis territory."
            r1 "It is sort of funny how the Levants gave us Skorg and kept Miloquis for themselves, when we are the House of Miloquis. Amusing, yet somehow not."
            r1 "I wonder, though... Sworn as they were to be bound for eternity, did my ancestors tire of each other's presence? Or was such tiredness never an option for them?"
            r1 "Was their union entirely political, or did they join for personal reasons as well?"
            menu:
                r1 "What do you think, [pname]?"
                "I think it was for political reasons.":
                    r1 "I suppose it would be, wouldn't it? After all, political marriages were exceptionally common back in the old days, weren't they?"
                    r1 "It would have served both their nations well to unify, especially since it ended an age of back-and-forth warfare."
                    r1 "I wonder how it feels, to have a political marriage. Do they feel like they would rather be with someone else? Is it painful, to wake up and see a face besides that of the one you find beloved?"
                    r1 "I hope that I never have to experience something like that, if that really is how it feels."
                    r1 "However, if it is what is necessary to maintain our realm, I suppose that my duties would come before my own thoughts on the matter."
                    p "Really?"
                    r1 "W-well, I haven't really found anyone for whom I experience such emotions, so I don't know how I would feel about the matter..."
                    r1 "Maybe I would resist it, if I did have such a person."
                "I think they wanted to be together, even before politics came into the picture.":
                    r1 "I certainly think that it would be nice, at the very least. After all, who amongst those who do count another as their beloved would not wish to spend a lifetime with them?"
                    r1 "Besides, marriages for love were not nonexistent in the day, even if they were uncommon. There were even some rather prominent ones. I believe in one of the surrounding nations at the time, the Queen had wed a commoner. There was some outrage then, as was common for the day, but I think that it is nice."
                    r1 "Of course, not many records remain of her reign, as it was soon ended by my ancestors. Still, I am glad that she was able to spend her life together with the one whom she cherished most."
                    r1 "It sounds like a nice thing, doesn't it, to be able to spend eternity with one whom you love dearly and truly, and who in turn loves you just as much?"
                    r1 "Then again, there is the possibility that her spouse did not, and it was an unrequited love brought together by her and that lover's avarice."
                    r1 "Such a thing was likely commonplace as well, and we often cannot see into the homes of the ancients."
                    r1 "I would hope, however, that my ancestors were together of their own emotion and volition."
                    r1 "That, I believe, would be the best outcome."
                    r1 "Of course, it's not like I can know for sure, but I at least hope that they were happy together, even if they did not come together at first for each other."
                "I don't know.":
                    r1 "I guess you probably wouldn't, huh..."
                    r1 "I suppose this isn't quite the kind of thing most would care about, especially since they are just some old people from a millenium ago to most."
                    if (p1genterm != "they"):
                        $ word = "is"
                    else:
                        $ word = "are"
                    r1 "{size = 14}I had hoped that [p1genterm] would be willing to talk with me about it, but I guess [p1genterm] [word]n't interested..."
                    $ al.aff -= 0.1
                    r1 "Well, thanks for listening to me anyway."
            play sound "Bell.ogg"
            r1 "Oh! It seems that our time together has come to a close for today."
            r1 "I at least found our conversation to be quite entertaining, and I hope that it was so for you as well."
            if (word != "is" or word != "are"):
                $ al.aff += 0.1
            jump bedroom
        "What's life like as a member of a deposed royal family?":
            r1 "You really don't hold back much, do you?"
            r1 "It's not a bad question, though I don't think I've ever really thought of it like that."
            r1 "Well, let's see. We live in a manor house, and our lands are pretty sizable, so we're probably better off than deposed royal families in other nations. I've heard that in other places, they sometimes decapitate them or burn them at the stake."
            r1 "It's usually either that or they reside in house arrest. If they're let out, it's usually to live in exile abroad or in the country or something, as members of the common people."
            r1 "But then again, I suppose our nation's not exactly the most usual in how they were deposed, or in what happened after."
            r1 "After all, how many revolutions end up with an assembly of the commoners, the nobles, and a merchant family ruling over the nation, and how many have had that merchant family overthrow the assembly and declare a state of emergency that conveniently allows them to establish their own order?"
            pause 1.0
            r1 "Come to think of it, a lot of revolutions probably have some kind of backer, right? They've got to get money, weapons... All that has to come from somewhere."
            menu:
                "Would you like to use the Taskbringer?"
                "Yes":
                    $ renpy.say(r1,al.taskHandler())
                    r1 "Wow, I went off on a bit of a tangent there. I guess I should try and keep my thoughts under control."
                "No":
                    r1 "I guess with revolution that made Laventhyria, that wasn't as much of a problem, since the nobles were also revolting, but even then, they still needed the power the Levants held over commerce to get the win."
                    r1 "In a more standard 'People's Revolution', in which the revolutionaries are the common people revolting against the monarchy and the system that keeps them oppressed, a backer likely becomes all the more necessary."
                    r1 "But what motivates such a sponsor to provide their own funds, their training, perhaps even their soldiers? Some might call it altruism or acting 'out of the goodness of their heart', but I don't believe that they would sponsor a change in government without their own motives."
                    r1 "Perhaps the old government taxes their business too much, or it isn't as friendly to their interests. Perhaps, by inciting a revolt, they can soften up some tough meat they've had their eye on, if you get what I mean."
                    r1 "Maybe they've got a personal or familial grudge against the current rulers, or maybe they wanna prove their strength. Point is, there's always a reason why someone does something big, especially as big as backing a revolution."
                    r1 "If we don't know why they're doing this, how can we know that the revolution will, in fact, serve the people? After all, if some rich person's helping out the revolution, there's going to be conditions to it. Conditions that could jeopardize the equality they've fought for."
                    r1 "A self-funded revolution could be pretty bad, too. Even if it's not funded by external sponsors, we really need to look at who's bringing the money. If it's one or two people within the revolution, who's to say they won't try and hold that against the new government?"
                    r1 "Leading a revolution must be difficult, at least if you're worried about keeping it on track. How would you even gather funds for a revolution?"
                    p "Couldn't they steal some of the things they need? Like raiding a government armory or something?"
                    r1 "I hadn't thought of that, actually! But if they're stealing weapons, they're probably going to need weapons to get in and get more. How would they source those without money, and where would that money come from?"
                    r1 "I guess I sort of don't quite trust revolutions that much, even if it would be for the good of the nation as a whole."
                    r1 "After all, we had a revolution, one that deposed my family, and things are arguably even worse now as a result, at least for the common people."
                    r1 "Oh, wait, weren't you asking me about how my life is like? How did I end up talking about revolutions?"
            r1 "Anyway, back to my family. I believe we lived in hiding for a bit after the revolution, until the old head of the House of Levant died and his son took control."
            r1 "Well, I say we, but it was really just my great-great-great-... well, some number of greats grandmother. Apparently, her elder sister and their mother, the Queen, both died while escaping from said head of the House of Levant. I think they called him Philocrates."
            r1 "Well, anyway, after he died, she revealed herself as the last surviving member of the royal house. At this point, the revolution had been over, and with Philocrates's death, not too many people cared about her."
            r1 "Shortly after that, the members of the Assembly started dying off, while the Levants declared a state of emergency and seized power. When they started securing their administration and establishing their noble subordinates and all that, she was a pretty good candidate."
            r1 "Even after a mass revolt, the old royalty would still have its supporters, and if she swore a vow of alleigance to the Levant crown, they'd likely follow her. Plus, she gets a county of her own. Pretty nice deal on both sides."
            r1 "So yeah! We've been nobility since about when the Levants created their nobility system, and we've managed to stay there since! We do have a bunch of branch families, but they usually live in smaller residences in Skorg or sometimes in other counties."
            r1 "We do have quite a few servants, although the Levants do restrict how many we can have due to fears that we might build up an army of our own."
            r1 "At some point, we dropped the Skorg from our house name, which is a bit funny since we don't control Miloquis anymore. I do hear people spreading rumors or talking about how terrible our family was, but I don't blame them."
            r1 "Our ancestors ruined a lot of people's lives, and it's understandable if they're still bitter. It does help that a lot more bitterness nowadays is towards the Levants and the wealthy, though we have remained part of that wealthy group."
            r1 "We have had a few times when we've almost fallen out of the nobility, though we've always recovered. I think our house is in a high point right now, in terms of funds."
            play sound "Bell.ogg"
            r1 "Well, the break has ended. I suppose I'll be seeing you another time, then. Farewell for now!"
            $ al.aff += 1
            jump bedroom
        "What do you like?":
            r1 "What... do I like?"
            p "Yeah! Like, is there something you find really interesting or fun to do?"
            r1 "I'm not quite sure... I guess history's a think I like to talk about, but I'm not sure if I like it or I just know a lot about it."
            r1 "I suppose I enjoy watching theatrical plays and the like. "
        "Never mind.":
            $ al.refused()
    "This text is a placeholder. Please proceed to the bedroom."
    jump bedroom    