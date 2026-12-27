label gwyneddBreak2:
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
            r2 "Yeah! The really cool part for me is how the Levant heir, Ate Levant, struggles between her mission that she was gven by her father, that being to ensnare the crown princess, Menodora, and her growing feelings for her."
            call screen taskbringer
            menu:
                "Would you like to use the Taskbringer?"
                "Yes":
                    $ renpy.say(r2,gw.taskHandler())
                    r2 "I thought you wanted to hear about my interests, though..."
                    $ gw.aff -= 0.2
                    r2 "Well, it's an interesting book."
                "No":
                    r2 "Of course, there's no records of there being a member of the House of Levant named Ate, so that part's almost certainly made up, but I do find it pretty cool how the author even added in an explanation for that in the ending parts."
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
                            r2 "Of course, it's not perfect. There's quite a bit of stuff that needs a bit of extrapolation to explain, and I feel like the Levant guards are WAY too incompetent for the personal guard of an incredibly wealthy merchant house."
                            r2 "Overall, though, I do like it quite a bit. It probably does dramaticize the inner workings of the revolution a lot, though. I mean, how is it that Philocrates is so powerful in the revolution that he literally tells them when it's time to start the revolt, but after it ends, he can't even get the Assembly to name the country after his house?"
                            r2 "I guess one thing I do like quite a bit is how, if you think about it, both Menodora and Ate are on their own journeys to find themselves, and each helps the other along on that journey. It's a really nice portrayal of a relationship, in my opinion."
                            r2 "{size = 18}I think that's the kind of relationship I'd like to have...{/size}"
                            $ gw.aff += 0.1
                        "I do believe that that was some of the most inane and tiresome drivel I have heard in my life.":
                            r2 "I suppose it's not for everyone. What I like is probably different from what you do. I do know that I have a tendency to focus a bit too much on my own enjoyment of something and not enough on its actual quality, so you're probably right on it being garbage."
                            r2 "It is nice when someone likes something that you do and you can talk about it, but I suppose speaking from opposing viewpoints can be entertaining as well."
                            r2 "It does hurt a bit when someone so ruthlessly criticizes something I like, but I should probably try and improve my view of it. After all, you're just stating your views on the thing. It's not like you're trying to hurt me {b}or{/b} the story with your criticism, and that's really something I need to realize, both with things like this and with criticism of my work."
                            r2 "Thanks for helping me realize that a bit more."
                            $ gw.aff += 0.05
                            # r2 "Oh, right! I guess I would like to ask something, if you're willing to answer."
                            # $ renpy.input("What parts of the story did you find unappealing?")
                            # Possible feedback question about the story, probably better implemented through something out of game.
                        "I do have some questions about it...":
                            r2 "That makes sense. After all, I was trying not to take up too much of your time talking about it, so I skipped over a lot."
                            jump storyquestions
            jump storyend
        "What's your favorite thing about the nobility?":
            r2 "My favorite thing? Wow, you're not making this easy, are you?"
            p "Nope! I thought it could be fun to challenge you a bit, you know? See how you feel about different things, or something like that."
            r2 "Hmm... I guess my favorite thing about the nobility would have to be you."
            $ gw.hide(dis,True)
            $ player.show("pout",genpos,dis,true)
            p "You're supposed to take the question seriously!"
            $ player.hide(dis,True)
            $ gw.show("idle",genpos,dis,true)
            r2 "Oh, is someone embarassed?"
            r2 "Well, I guess if we're going for something more serious, I'll have to think."
            r2 "I guess the noble governing over the region where my family lives isn't exactly the worst person. They tend to rule mostly fairly over judgements brought to them. Oh, and if I say governor later on, it's in reference to them."
            r2 "Or that's what I know of, at least. According to official statistics (which could be fudged to make them look better), about a third of the noble-commoner disputes brought to the governing noble are ruled in favor of the commoner, with 40% ruled in favor of the noble and approximately 26.7% being thrown out."
            r2 "Of the 26.7% thrown out, about 60% are with a noble as the defendant and 40% have a noble plaintiff."
            p "Wow, you've really studied these things, huh?"
            r2 "I mean, yeah! I do want to know how much the person governing where my family lives seems to care about my family, so it's pretty important that I know this kind of stuff."
            r2 "The tax rate in their domain is pretty low, relatively. I think it's around 10% on annual income for us, 9% on sales, and 1.2% on property, assessed at full market value."
            r2 "If I remember correctly, the income tax scales based on how much annual income you have, too. So for our family, which makes about a hundred fifty thousand levants annually, we're taxed 10% of our income." 
            r2 "However, someone who makes closer to three hundred thousand levants annually would have a 19% income tax, while someone making a million's gotta pay about 25% of their income."
            r2 "Of course, the people who're making that much will have their own ways of evading the tax, but the government offices do actively look for and shut down tax loopholes."
            r2 "We've also got some unemployment services and the like."
            r2 "The local government provides people or families determined to have low income with checks that they can redeem at the local bank for money to keep themselves and/or their families alive."
            r2 "They also get involved with ending a family's mortgage if they're found to be struggling to pay it off. They do, however, institute a smaller mortgage, which I'm not as much of a fan of."
            r2 "They do need to keep funds coming in, so I can sort of see why they're doing it, but it does feel a little bit wrong."
            r2 "They do also seem to have differing levels of property taxation based on the home's value and on the reported income of the occupier. Of course, it's reported income, so there's always the risk of those kinds of people underreporting to get out of it."
            r2 "From what I hear, though, they're pretty good at noticing when something doesn't add up. Like, say, if someone's throwing parties with the upper class, but reports only making five hundred thousand levants annually. They've got some pretty strict penalties in place for those who do it, too."
            r2 "The nobles and wealthy commoners don't exactly have much room to complain, either, since tax evasion is defrauding the government, and if you try and oppose restrictions, you look either like a defrauder yourself or like you support people defrauding the government."
            r2 "Defrauding the government is considered treason, both legally and socially, and since a lot of the nobility is very nationalist, they would look down upon anyone who supported treasonous acts. Even if you don't get punished for the crime, you'd be shunned for life, basically."
            r2 "It's a pretty effective barrier to keep nobles from opposing these taxation laws and the wealthy in general from trying to evade taxes. After all, if you're caught tax evading, not only will you be stripped of your title, holdings, and 90% of your fortune and banned from entering the nobility for two censuses, but your house's name will be spat upon for years."
            r2 "Even if you do manage to drag yourself back up after all that, you'll never again be accepted amongst the nobility. Or at least, not unless you change your house name. Even then, the government keeps close tabs on anyone found to have commited treason in some form, so a name change won't get you past your ban."
            r2 "And opposing these anti-tax evasion measures will draw the ire of your fellow nobles, and they'll be unlikely to view you favorably in the future. You might not notice it at first, but people will start not inviting you to parties, or you'll be blacklisted from noble societies."
            r2 "Eventually, you'll find yourself all alone, and anyone who dares associate with you will suffer the consequences. I'm sure many nobles would consider this a fate worse than death, second only to being stripped of your titles and holdings."
            r2 "As for the wealthy commoners, they're probably striving to become nobles themselves. As such, they obviously don't want to mess up their chances of getting into the upper circles before they're even in. If a common house is caught tax evading, 90% of their fortune is confiscated by the local governor and they are banned for two censuses."
            r2 "For both nobles and commoners, the income confiscated is split between the local governor and the Levants, the central government. It's split 70-20, with the governor doing with the 70% as they wish. In our case, our local noble puts 90% of it into the government's welfare programs, taking 10% for themselves."
            r2 "Coming back to our local noble, their strategy of using the nobility's disdain towards treason to keep the wealthy from protesting the punishment for tax evasion certainly seems like it would be an effective one, in my experience. The power of social norms sure is formidable, huh?"
            $ gw.hide(dis,true)
            $ player.show("idle",lefpos,dis,true)
            $ gw.show("idle",ripos,dis,true)
            p "That it is, that it is."
            r2 "If a lower income family is found to be underreporting income, the government investigates their situation before taking action, though."
            p "That's certainly different from how they treat higher income families, but it makes sense, I suppose."
            r2 "Yeah. After all, higher income families are probably more likely to want to underreport so they can hoard up their money, while lower income families are probably doing it because they don't have enough income to survive if they lose that money to taxes."
            r2 "Of course, not every low income family underreports because of that, and it's possible that they might just be pretending to be low income while hoarding up their assets, but the local government does try and investigate that before throwing fingers around, at least for the lower income ones."
            r2 "It's still tax evasion, but if the government finds that they're doing it out of desperation instead of greed, they give them checks to hopefully help them get to a state where they can pay their taxes without having to hide things."
            r2 "It's a good system, and it's made our governor pretty popular with the people. I mean, it's not like there's much we could've done if they were unpopular, but I still appreciate them using their power to help the people they govern."
            r2 "If the whole nation had people like them governing, maybe there wouldn't be a revolutionary movement. I'm not sure if that's good or bad, though."
            r2 "The revolution intends to rise up against oppression from the nobility and elevate the common people from their position below the wealthy and the noble to stand on equal footing with them, so if we didn't have a revolution, we'd still be treated as inferior citizens."
            r2 "On the other hand, the revolution, or at least the Revolutionary Pirates, are rather destructive in their methods, so that could potentially result in a strengthening of hostile feelings towards the nobility in the populace. If we had better nobles, we wouldn't have that kind of hatred festering, or at least not nearly to the same extent."
            r2 "Then again, the governing nobles being good is no guarantee about their relatives, who would also be of noble descent. Even if every noble governor serves their subjects perfectly, there's no guarantee that other nobles won't be insufferable snobs. That could aggravate the populace just as much as a bad government."
            r2 "Besides, even under the best of nobles, nobles would still have their special privileges. If you revoked those, there would surely be riots and revolts across the nation entire. And if the governing nobles are good, that doesn't guarantee the goodness of the Levants. In fact, the Levants would probably take advantage of that lack of demands to further enrich themselves."
            r2 "So even if the governors are good, there's no guarantee that the monarchy or the other nobles will be good, and if either is bad, the populace will be sad. And mad."
            r2 "Then a revolutionary movement would probably develop, even with those excellent governors. Maybe it would be less on the destructive side in comparison to the current one, but we don't know that for sure."
            r2 "Besides, with the current nobility system, we'd still probably get more governing nobles in, and I don't know how it would be posible that every single head of a wealthy family in the nation is an amazing person. Even if it was, their heirs might not be good. Quite simply, it would be quite difficult to imagine a perfect nobility."
            r2 "Even if their heirs and their heirs and so on were all good, there'd still probably be that whole issue of the influx of nobles. The nation would still have to keep up its rate of aggressive expansion to keep from falling apart from without and within, and that would mean we'd still have the constant war that the people have grown weary of."
            r2 "So I guess it's possible that the entire nation having better governors wouldn't do anything to stop a revolution from forming. It would make life better for the people, though, at least for a little while. That would probably be nice."
            r2 "Regardless, that's a massive fantasy, and there's no way that it's even remotely feasible. Besides, our governor's not perfect. There is, of course, the issue of the bias in rulings. It's a lot less than with other governors, but it's certainly still evident."
            r2 "Plus, while many of the systems related to welfare are pretty even, the judicial system can be pretty bad, and there's definitely issues with the police system. It's said that a commoner caught stealing from a noble store could face up to twenty years, while a noble caught stealing from a common store usually gets off with a slap on the wrist."
            r2 "These kinds of things do usually become legal cases, but with quite a bit of the judicial system being heavily biased toward the noble side of the disputes, it's unlikely you'll get anywhere with your case at first."
            r2 "That said, the noble typically gets involved in these kinds of cases if they get appealed, and they're quite a bit less biased, but I feel like we shouldn't need the governing noble to get involved for the judicial system to not heavily bias against one group of people."
            r2 "As for the whole stuff with commoners being stolen from by nobles, those courts usually rule for the noble before the governor gets involved, which matches with the whole theme of these courts being heavily biased towards the nobility. Those judges love them a good bit of pandering to the nobility, huh?"
            r2 "Maybe if we had trials by a jury of our peers, it could be better? Except then that would mean that a noble would be tried by a jury of fellow nobles, so they'd probably always get off free. Hmm..."
            p "I suppose there's a lot that can't be fixed without abolishing this class-based society, huh?"
            r2 "It certainly seems like it, yeah. Of course, nobles probably aren't gonna be the most eager to give up all these privileges they have, so there'll probably have to be a revolution before we can achieve that goal."
            menu: 
                p "The idea of a revolution seems..."
                "Intriguing":
                    "Placeholder discussion item A"
                    "This text is not yet written. Please proceed to the bedroom."
                    jump bedroom
                "A bit scary":
                    "Placeholder discussion item B"
                    "This text is not yet written. Please proceed to the bedroom."
                    jump bedroom
                "Ill-advised":
                    r2 "What do you mean, it seems ill-advised?"
                    menu:
                        p "{i}What should I talk about?{/i}" # Cults of personality could be good here too, and mentioning something more explicitly anti-revolution could be good as a way to allow the player to think about their stance
                        "Talk about the previous revolution":
                            p "I mean, think about it. After the last revolution here, what changed?"
                            r2 "Well, for one, there was an Assembly composed of representatives from the nobility and the common people alike. They made decisions by voting, where each representative had a singular vote and the majority decision was taken. For decisions that were yes/no and had a critical impact on the nation if yes was voted for, a 2/3 supermajority was needed."
                            r2 "So, what about it? Why is it that it would turn out so bad?"
                            p "Well, let's see. Five hundred years ago, the Assembly consisted of democratically elected officials in some areas, reigning nobles in others, and uniquely the only merchant house amongst them, the House of Levant, represented by its head. For the first couple years, it was the Demon Trader himself, Philocrates Levant, in the Assembly."
                            p "After he died from his wounds, his son took over. But even in his time, the Levants were twisting the system. After a decade or two had passed, they effectively {b} were {/b} the Assembly. The only things they couldn't do were those that required a supermajority. Those were, of course, the ones that they wanted to do most."
                            p "Then, ever so conveniently, all the Assembly members started dying out. If I remember correctly, Duchess Tranoctivaga of Alapethros was one of the first to go, right?"
                            r2 "It's Abastranoctivaga, but the rest is correct, yes."
                            p "Okay! So the rest of the Assembly started dying out. Then ol' Philautocrates Levant, the son of Philocrates, took advantage of his position as the final member of the Assembly to force through a declaration of emergency, utilizing the existing laws about emergency that granted all emergency powers to the Assembly and froze appointments to the Assembly, and the rest is history."
                            r2 "Thanks for the history lesson, I guess, but what does this have to do with why a revolution's ill-advised?"
                            menu:
                                "Talk about the Assembly":
                                    p "It certainly was an interesting failure of democracy, but wouldn't there still be the possibility of issues even without the Levants?"
                                    r2 "What do you mean by that?"
                                    p "Well, let's see. The Levants held immense economic power, which is how they managed to gain so many more votes than intended. They were certainly unusual in that regard. However, it's not impossible that something similar could have happened."
                                    p "At the time, the nobles who held duchy titles were those with the most expansive estates, which were often also the most profitable. As one might imagine, a democratically elected mayor or governor is unlikely to be able to acquire as much income from their lands as a noble holder of equally sized land might."
                                    p "A democratically elected ruler is beholden to the will of their people, after all, and if they attempt to exploit their position or their people, they will quickly find themselves ejected. This means that they would likely also be more susceptible to bribes."
                                    p "Additionally, the Assembly system made the votes of the Assembly private, with only the final result and the number of votes for each choice being released publicly. This meant that it would be difficult for the people in a democratically elected area to know that their representative is being bribed."
                                    p "The system was pretty smart in that it didn't make cities within a county or state governor's domain have their own votes, but the inequality in the sizes and profitability of domains in the Assembly means that the Assembly system practically encouraged bribery." 
                                    p "If a duchess wants to pass something that helps her more than others, she can just bribe a couple of mayors who're pretty poor and boom! Law passed. If there's somebody who's unwilling, she's probably the best equipped to hire someone to dig up dirt on them and blackmail them into joining in."
                                    p "Pretty soon, you've got a couple rich people who're dominating the Assembly. And odds are they're not the elected officials."
                                    p "So, yeah! I feel like the Assembly system might've been bound to fail from the start."
                                    r2 "I mean, that's pretty interesting, but how does it relate to the revolution?"
                                    p "Well, the last revolution put into power a system that's basically set up in such a way that it's likely to create an oligarchy or dictatorship pretty rapidly."
                                    r2 "I mean, the fact that you've even thought this far makes me think that we've probably learned enough from that that we could probably avoid that error next time."
                                    p "That is a good point, yeah..."
                                    p "But I suppose that, even in other forms of democratic government, there is the possibility of wealthy individuals or coalitions exploiting their wealth to get their policies through."
                                    p "If there's a wealthy donor who provides funding to the campaign of a democratically elected candidate and that candidate then wins, they will likely aim to get policies through which benefit or align with the political views of that donor."
                                    r2 "After all, if that funding is significant, they would likely wish to keep receiving that funding. If they push through policies that help their donor, their donor is likely to reciprocate with their continued support. However, these policies may not be in the best interest of the people."
                                    p "Yup! After all, the interests of the wealthy and of the common people rarely align. The wealthy are likely aiming to increase their own wealth, and perhaps that of their allies. Meanwhile, the people may desire reforms that would harm profit margins."
                                    r2 "I think I've heard of groups that try to influence the decisions of legislative bodies being called lobbyists before. In the Republic of Agstariantium, for example, I hear that some of the larger merchant guilds fund research that benefits their business."
                                    p "How can research benefit a business?"
                                    pause 0.5
                                    p "I'm sorry if that's a bit of a dumb question, but I don't quite get it. After all, wouldn't a researcher aim to find the objective truth?"
                                    r2 "Yeah, that would usually be the case. However, a lab funded by a merchant company might face demands from said company to produce results that support their business or risk losing all funding."
                                    r2 "I hear it's especially bad in Agstariantium. They're distant enough that the Levants don't really have any control over their trade, but in the absence of one massive entity, larger companies have consumed smaller ones, leading to a few conglomerates controlling trade and production in most fields."
                                    p "How {b}does{/b} a laboratory produce that kind of research, though?"
                                    r2 "Let's take the example of the Aureliana Company, which primarily deals in lead-based cosmetics. In our nation, independent research has found that lead-based cosmetic products can lead to headaches, fatigue, and cognitive impairment, among other side effects."
                                    p "That's really serious. How come the Aureliana Company's still in business, if most of their income's coming from something that's that bad for people? And how come other companies haven't popped up that don't use lead in their cosmetics?"
                                    r2 "Well, the Aureliana company primarily operates in Agstariantium, where they've monopolized the cosmetics industry. In Agstariantium, they've sponsored quite a bit of research that opposes the idea that lead-based cosmetics have negative effects."
                                    r2 "As for why other companies don't pop up with better products, the Aureliana Company's gotten so wealthy over the years that whenever a new cosmetics brand pops up, they can afford to take a loss on their products for a bit so they can undersell the competition and drive them out of business."
                                    p "Aren't those blatantly anti-competitive practices?"
                                    r2 "Absolutely! The people of Agstariantium are pretty upset with it, too. Unfortunately for them, there's plenty of monopolies going in Agstariantium, and they've taken advantage of their wealth to fund politicians and counter any attempts at monopoly busting."
                                    r2 "I hear there's also some companies in there that buy up competitors as soon as their products become a threat, then drive them into the ground so everyone has to keep on using their garbage products."
                                    r2 "Apparently, there's also some that keep using the names of companies they've absorbed to simulate a competitive and healthy market and hide the fact that it's just one big megacorp running everything."
                                    p "It sounds like it must be absolutely hellish for most people over in Agstariantium, huh. Not like we're much better, though, with one massive merchant family in charge."
                                    r2 "Actually, I'd say the markets in Laventhyria are one of the few things the Levants haven't managed to ruin. I guess they're scared that if they start trying to price gouge people, they'll revolt."
                                    r2 "After all, the Levants have maintained a really delicate balance in this nation for the past half-millennium or so. I suspect they don't want to tamper with things too much there." 
                                    r2 "Besides, in Agstariantium, the government doesn't run the evil price gouging companies, they're just paid by them. As such, a revolution wouldn't change too much unless you can drag the companies down with the government."
                                    r2 "Here in Laventhyria, however, the government is run by the same people as the big monopolizing company, so a revolt that overthrows the Levants could also crush their monopoly. Besides, the Levants make quite a bit off their business and their position even without needing to price gouge."
                                    p "I suppose absolute dominance over a constantly expanding nation's government and trade is a pretty profitable family business, huh? Not to mention that they've got probably one of the best government protections for their monopoly. Since they're the government, they can crack down on the competition."
                                    p "With all that, just about anyone buying just about anything in Laventhyria is buying from the Levants or some Levant subsidiary. With that kind of market, they're already rolling in the dough."
                                    r2 "But if you wanna keep the population happy, you need to make them feel like there's benefits to your rule, too. As such, they might cut prices a bit lower to make it seem like there's a plus to their total control over just about every good in all Laventhyria."
                                    r2 "It might hurt profits a bit, but with a nation that just keeps growing, bringing in new customers with every war of subjugation, the cash just doesn't stop flowing. They can afford to cut prices a bit to hype people up, and taking that loss'll probably boost their profits for a couple years and increase the population's goodwill towards them."
                                    r2 "Of course, I doubt it would help at a time like now, when the people are absolutely fed up with the government and are demanding change."

                                    r2 "Well, that was certainly a delightful discussion we had!"
                                    play sound "Bell.ogg"
                                    r2 "And there's its end! See you tomorrow!"
                                    p "Bye!"
                                    jump bedroom
                                "Talk about the issues with the revolution and its funding":
                                    p "Well, the revolution back then was funded and supported by the Levants, who used their dominance over the markets and their deep coffers to supply the revolution with all the goods they could ever need (at a slight discount), while keeping it out of the hands of the Skorg-Miloquises."
                                    p "That landed them on the Assembly after the revolution, which allowed them to keep expanding their influence and income until they were ready for siezing power."
                                    p "But if you think about it, any revolution could fall victim to the same trap, don't you think?"
                                    r2 "What do you mean?"
                                    p "Revolutionary movements aren't usually the most eager to be transparent about their sponsors. After all, if they are, those sponsors'll probably be gone pretty fast, whether they get caught by the feds or just want to keep it hush hush."
                                    r2 "I'd say that makes sense, right?"
                                    p "I agree. However, that does pose an issue, doesn't it? If a revolution's got a few sponsors sending them the big bucks, those sponsors might end up feeling a bit entitled to some kickback once the revolution ends, and they might use the threat of cutting off that funding to get promises out of the revolutionaries."
                                    p "But that puts the revolution in a tough spot, doesn't it? Depending on how critical the funding is for the revolution, you could hear demands from having a monopoly over a good to having a guaranteed position on the governing body to even becoming oligarchs of the new nation."
                                    p "Plus, if the revolution's being funded from outside, they could be aiming to tenderize their meat before they eat it, so to speak."
                                    r2 "Huh?"
                                    p "They might wanna weaken something they want before a potential takeover, and what better way is there to do that than to have them fight amongst themselves? If the establishment wins, their troops are gonna be tired out, and you might even be able to get in the back door while they're busy fighting." 
                                    p "Meanwhile, if the revolutionaries win, they've gotta set up a new nation, and they'll need your help to do it. Plus, their troops are likely to be weakened too, and the nation's probably got some pockets of resistance to the new order to deal with. Whether with distractions, demands, or just pure military might, you can dominate it."
                                    r2 "I see... So what you're saying is that it's easy for unassociated entities to take power by funding the revolutionary movement."
                                    r2 "What if the revolution was fundedd by individual revolutionaries, though?"
                                    p "Well, I guess the issue there is that the same thing could happen pretty easily. Let's say there's some revolutionary who's got quite a bit of money. If they provide the revolutionary movement with that money, who's to say that they won't threaten to cut off the supply unless they get something in return?"
                                    p "If there's a couple funders, they might band together to make their threats more problematic for the revolution. After all, if they lose 10% of their funding, that's a pretty big hit, but it doesn't have anywhere near the weight of a potential loss of 40% of their funding."
                                    p "If someone's providing militias, they can get their personal troops into the nation's military, which means they'll have guys on the inside for when they want things to go boom."
                                    p "If the leader of the revolution's giving a lot of the funding, that weakens the power of external threats, but that leader could very well turn around and proclaim themselves dictator."
                                    p "I guess about the only way would be if the revolution is funded in large part through anonymous donations. If nobody knows the donator, the donator can't threaten to cut off their supply, right?"
                                    r2 "Wait, that wouldn't quite work, would it? Even if the revolution doesn't know who donated, the donator does. They could send an anonymous note, or break their own anonymity to the organization. Hell, it might even be worse, since with anonymous donations, just about anyone can claim to be the donator and the revolutionaries don't know who it is."
                                    p "Huh, that's true. And a double-blind procedure of sorts would be highly unethical and probably involve sapping money from other things people donate to. After all, how do you make it so that the donator doesn't know who they're donating to?"
                                    p "Hmm... Then maybe some kind of grassroots campaign? Ask the people to donate a small amount to the revolution?"
                                    r2 "That could be good, but then whoever handles the donations is a weak point. They could very well cut the flow dry unless someone gives them something in return."
                                    p "It's not quite as vulnerable of a position as having big donators, though, especially if they check the funds fast enough and find out that something's not right. It still has its risks, but I suppose it's probably the safest way to go about funding."
                                    p "That said, though, how {b}do{/b} you get people to donate? Do you have someone knocking at people's doors asking them 'Have you heard of our liberator and savior the Revolution?' or something?"
                                    r2 "I guess rallying donations could be a problem unless people are already wanting a revolution or there's some kind of beloved figurehead you can put up there. The danger of a well-known figurehead for the revolution is twofold, though. There's the risk of them developing a cult of personality, and there's the risk of them being known publicly compromising the movement."
                                    p "Wow, planning a revolution's hard! I'm glad we don't have to do this outside of our brains."
                                    r2 "Me too, I guess."
                                    play sound "Bell.ogg"
                                    r2 "Well, I guess that's the bell! See ya tomorrow!"
                                    p "Bye!"
                                    jump bedroom

        "About that incident..." if (gw.oathBound):
            r2 "Yeah, I guess it does make sense to talk about what happened with that."
            p "Yup. It was certainly a weird experience."
            p "Pretty scary, too. Let's see..."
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
                    p "In the end, I [pHallRoute[2]]."
            r2 "It certainly sounds like it was a harrowing experience. Was there anything you found particularly notable about the experience?"
            p "Well, it kept talking about how I was some kind of traitor or something. Some kind of deceiver who came from another realm to despoil this one, or something along those lines, and how something as despicable as myself needed to die."
            r2 "Well, that's certainly bizarre. Why would it think that? You're just an ordinary noble here. Or, well, as ordinary as a noble can be."
            p "I'm not too sure myself. Maybe it thinks that my soul looks foreign or something like that?"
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
        "We could go on the roof!":
            if(gw.roofVisits >= 1):
                r2 "We've gone before without issue, but I suppose there's always the chance that we get caught."
                r2 "Maybe this is the time we get unlucky."
                # Maybe add in a thing where the chance of getting caught increases progressively while remaining not too too big
                # Logistic growth, 1-1/(1+e^(-0.435(roofVisits-10)))
                # 50-50 at 10 visits, after 5 visits is 10.3% chance, 15 visits is 89.7% chance, 0 visits is 1.3%, 20 visits is 98.7% 
                p "Maybe..."
                r2 "On the other hand, if we make it up there successfully, there's an amazing view waiting for us."
                p "That's a good point..."
                r2 "Hmmmmmmm..."
                r2 "I'm not sure which we should pick, so I'll leave it up to you!"
                r2 "If you get us expelled, though, I won't forgive you."
            else:
                r2 "Isn't it off limits?"
                p "It is... Kinda..."
                p "But from what I hear, the lock's rusty and broken, so much so that you could poke it and it would open."
                r2 "But wouldn't they be checking it to make sure nobody's up there?"
                p "My sources tell me no."
                r2 "What sources? Also, didn't that one noble kid push a commoner off the roof once? ARE YOU TRYING TO KILL ME TOO?????"
                p "NO, I'M NOT!"
                r2 "O-okay... Well, I'm still not that sure, but if you want, I guess we can go up there..."
            menu:
                "Let's go up!":
                    $ gw.roofSuccess()
                "Never mind...":
                    p "You're right... It could be dangerous, after all."
                    if (gw.roofVisits >= 1):
                        p "We went up there successfully before, but we don't know how often the teachers check or anything like that."
                    r2 "That's true. It is a bit disappointing that we can't go, but that's what's probably safest for us."
                    r2 "If you want to go up some other time, though, I'm not opposed!"
                    menu:
                        "Would you like to keep speaking with Gwynedd or return to the break menu?"
                        "Gwynedd":
                            jump gwyneddBreak2
                        "Break Menu":
                            jump break_2
        "I'm not sure...":
            r2 "You're not sure what to talk about, and neither am I..."
            r2 "Hmm..."
            r2 "I guess we could just sit here and see if we think of anything to talk about..."
            "Hours pass like minutes as the two of you sit together."
            "You thought of something, but refrained from voicing it out of a fear of breaking the silence."
            "The silence continues uninterrupted as the sky outside shifts into a deep orange."
            play sound "Bell.ogg"
            r2 "Oh! I'd almost lost track of time there."
            r2 "Well, I hope that was as peaceful and potentially enjoyable for you as it was for me!"
            r2 "Bye!"
            p "Bye!"
            jump bedroom
        "Never mind.":
            $ gw.refused()
label storyend:
    r2 "Thanks a lot for listening to me ramble on about a book I love. Regardless of whether or not you think it sounds like a good read, I hope you enjoyed talking with me!"
    play sound "Bell.ogg"
    r2 "Oh, that's the bell! Thanks once again for talking, and I'll see you tomorrow!"
    p "Bye!"
    jump bedroom
label storyquestions:
    menu:
        r2 "What did you have a question about?"
        "Where and when did Menodora get that necklace?":
            r2 "The necklace was a gift from Ate. Ate was up all night forging it from iron. It can be unfastened to make an iron chain (which Menodora does during the chase to make a flail that Ate swings around to keep the guards away), and the heart is engraved with the phrase 'I am worthy'. It's the first time Ate's done something outside of her orders."
            r2 "It was a bit earlier into their relationship. Menodora bought Ate strings for her viola on that day."
            r2 "I thought it was a really cute moment, since this was the first time they got something for each other, as well as probably the first indicator of Ate's feelings. Oh, and Ate worked so hard on it that she ends up collapsing from exhaustion and Menodora lets Ate rest in her lap. That moment felt suuuuuuper cute to me!"
        "How {b}did{/b} Menodora climb up to Ate's room, anyway?":
            r2 "Well, right at the start, when Menodora runs away from home and into the capital, she creates a dummy of herself out of pillows to make her mom and the servants think she's still around, even when she's long gone. She also makes a rope using some materials she found and uses it to climb out of the window, then puts it in her bag."
            r2 "When she's captured, the guards do search her bag, but they leave the rope in there. After all, a rope's not much good for escaping from a jail cell, and Philocrates has already gotten what he wants from her, so he doesn't really care about what happens to her now."
            r2 "As for the necklace, it looks like a simple necklace, so they are none the wiser. She bashes the rusted lock with the heart on the necklace, which is made out of solid iron. The lock opens, and she sneaks out."
            r2 "She has that rope and the heart on the necklace, which is a pretty strong thing. She puts them together and tosses the end the necklace is tied to at Ate's window, where it shatters the window and the heart catches on the wall of the room, allowing her to climb up the rope into the room."
            r2 "Menodora was wearing some shoes with thick soles, so she was able to walk over the shattered glass without much issue."
        "What did Philocrates want with the Queen?":
            r2 "Well, to put it simply, he wanted her power."
            p "Huh?"
            r2 "It's probably going to need more explanation than that, to be honest. So, Philocrates means 'lover of power' or something along those lines. Basically, he loves power and always wants more. He's already a super wealthy merchant with near-total dominance over the nation's trade, but it's not enough."
            r2 "Discontent's pretty high in the nation, what with all the wars they've got going on and the taxation rates. Philocrates sees his chance at that throne and decides to start assisting the existing revolutionary movements, quickly becoming a power player. To him, the revolution's just a tool to get him higher."
            r2 "That's why he wants Menodora. Queen Eugenia is known to be willing to do anything for her family, and he wants to exploit that. If he can capture the queen, he can get her to hand over power to the new revolutionary governemnt, and with his influence there, it's effectively a government under him."
            r2 "Besides, it's also about appearances. If you're the guy who captured the queen and her daughters, it gives your future rule a nice bit of legitimacy compared to just being some random rich guy."
            r2 "Basically, it would give him quite a bit of political power to match his economic power, and he's all about that power."
            p "I see, I see."
            r2 "Yup! That's also probably part of why he raised his daughter to be unquestioningly obedient and his guards to be so loyal. When he gives them orders, they'll follow them to the letter. That, to him, is power over them. He's probably raised his son and his younger daughter similarly, although we don't get much information on them besides that the son is younger than Ate, older than his other sister, and becomes the new head of the family after Philocrates dies."
        "Why was Ate even going along with this plan in the first place, and why didn't she stop earlier?":
            r2 "Oh, yeah, I forgot to mention Ate's childhood. Basically, she was raised by her father to be unquestioningly obedient to him and him alone. In fact, he did something similar with all of his guards. He was really big on absolute loyalty and obedience."
            r2 "He also had her educated in various arts and deceptions so that she could be, in essence, the ultimate agent for her father. Unquestioningly obedient and loyal, with incredible skills."
            r2 "So at first, she didn't even bother questioning his orders. They were just what she must do. Charm and capture the Crown Princess."
            r2 "Even as she started to fall for Menodora, she didn't really notice it. After all, her only experience with love was making people fall for her, so she didn't know anything when the roles were reversed. She did eventually figure out that it was love, but her duties still overrode that for a lot of their time together."
            r2 "She only really realized that betraying her father and his orders was even an option on the same day that she broke Menodora's heart. They were talking, and Ate asked Menodora what she would do if she had to choose between her love and her duties. Menodora quickly responded that she would choose her love."
            r2 "So Ate really only realized around that moment that she could do that, and by that point, she had already finished planning Menodora's capture with her father."
        "Why didn't they notice that Menodora had knives?":
            p "I mean, surely that's got to be a pretty big issue in security, right?"
            r2 "That's true. The reason's probably that the gift Ate gave Menodora for her birthday was throwing knives and sheaths. Those sheaths were on her legs, which meant that they were under Menodora's dress when she got captured. It would be highly improper to search anyone's legs in such a manner, and Philocrates Levant was a very proper man."
            r2 "Or at least, that's the explanation the book gives. The way I'm imagining the sheaths, they probably looked like those things used to pull up stockings, which probably made the guards even less willing to try it."
            p "By those things, do you mean garters?"
            r2 "Ah, that's the word! Yeah, I mean those. It would be very inappropriate to inspect anyone's garters, so I'm guessing the guards didn't want to risk the trouble they'd get in."
        "Why did the guards go check on Philocrates instead of, you know, hunting down the targets he told them to hunt down?":
            r2 "That's related to how he got them to be so loyal and all. Basically, he took them in off the streets or from dire financial straits and raised them so that they felt like they owed him a lifelong debt and the only way to repay him was to serve him unquestioningly."
            r2 "As such, they prioritize him above everything else, and his health above any orders he has given. This isn't usually an issue, and in fact helps avoid any mutinies or the like, but in this case, it's to his detriment."
            r2 "Basically, his guards value him above everything else, so when he's hurt, his orders are the last thing on their minds."
    menu: 
        r2 "Any other questions?"
        "Yes":
            jump storyquestions
        "No":
            $ gw.aff += 0.15
            jump storyend