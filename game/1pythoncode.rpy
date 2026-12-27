init python:
    import math,random
    def currentLabel(name, abnormal):
        if not (name.startswith("_")):
            store.curLab = name
    config.label_callback = currentLabel
        
    def SkipClass():
        if (day%5 == 0 or day%21 == 0):
            renpy.notify("This class is not skippable.")
            return
        elif not ("class" in curLab):
            renpy.notify("You are not in a class.")
            return
        renpy.notify("You are skipping the class to get to the break. This will cause you to miss class content, which could make it harder to pass this week's quiz or the test.")
        renpy.notify("Note that you cannot skip any quizzes or tests.")
        jumpString = ""
        if (day == 1):
            jumpString = "introductions"
        else:
            jumpString = f"break_{str(day)}"
        renpy.run(Confirm("Are you sure that you would like to skip this class?",Jump(jumpString)))
    def SkipDay():
        buttonWorks = true
        # A function to skip forward to a certain day. This function is used by the newly added button that allows the player to skip to a specific day (or to a specific weekend, when the script for weekends is written).
        if (not buttonWorks):
            renpy.notify("Sorry, but this button is unavailable while we figure out why it causes game breaking bugs. Thank you for your patience.")
        else:
            # weekendCheck = renpy.confirm("Is this day a weekend?")
            oldDay = store.day
            weekendCheck = renpy.invoke_in_new_context(renpy.confirm,"Is this day a weekend?")
            if (weekendCheck):
                daySkip = renpy.invoke_in_new_context(renpy.input,"What week's weekend would you like to skip to?",allow = "0123456789")
                store.day = 5*int(daySkip)
            else:
                daySkip = renpy.invoke_in_new_context(renpy.input,"What day's class would you like to skip to?",allow = "0123456789")
                store.day = int(daySkip)
            if (renpy.has_label("class_"+daySkip) and not weekendCheck):
                renpy.run(Confirm(f"Are you sure that you would like to skip to the class on Day {daySkip}?",Jump(f"class_{daySkip}"),no = SetVariable("store.day",oldDay)))
            elif (renpy.has_label("weekend_"+daySkip) and weekendCheck):
                renpy.run(Confirm(f"Are you sure that you would like to skip to Week {daySkip}'s weekend?",Jump(f"weekend_{daySkip}"),no = SetVariable("store.day",oldDay)))
            elif not weekendCheck:
                renpy.notify(f"Day {daySkip} does not exist or has not been added yet.")
            else: 
                renpy.notify(f"Weekend {daySkip} does not exist or has not yet been added.")
    def matrixProblem(rightAnswers) -> list:
        numRows = len(rightAnswers)
        numCols = len(rightAnswers[0])
        playerAnswers = [[0 for a in range(numCols)] for b in range(numRows)]
        validEntry = false
        checkList = [[false for a in range(numCols)] for b in range(numRows)]
        for i in range(numRows):
            for j in range(numCols):
                validEntry = false
                while not validEntry:
                    try:
                        playerAnswers[i][j]=int(renpy.input(f"Please enter the entry in Row {i+1}, Column {j+1} of the fully row reduced matrix.",allow="0123456789-+"))
                        validEntry = true
                    except ValueError:
                        renpy.say("","Invalid entry. Please try again.")
                        validEntry = false
        for k in range(numRows):
            checkList[k]=listCompare(rightAnswers[k],playerAnswers[k])
        return checkList
    def live2d_there(characterFold) -> bool:
        return renpy.loadable(f"Live2D/{characterFold}/{characterFold}.model3.json")
    def Live2Ds(*args, charFold, fallback = Placeholder(base = "girl", text="No Live2D"), fallback1 = Image(""),**kwargs):
        if renpy.has_live2d() and live2d_there(charFold):
            return Live2D(*args,**kwargs)
        else:
            if (fallback1 != Image("")):
                return fallback1
            else:
                return fallback
    def hw():
        renpy.say("System Warning","Headphone warning: A loud sound will soon follow. It is advised that you remove your headphones, if you have any, and turn down your volume, either for your device or your sound volume in the in game preferences menu.")
        renpy.display_menu([("Please indicate that you understand that a loud sound is upcoming and are ready to proceed (If you skipped past the text before this, you are advised to read over it by going back.)",None),("Proceed",True)])
    def qw(qt):
        if(not qt):
            renpy.say("System Information","A quicktime event is coming up! Since this is your first quicktime event, there is a warning. In the future, there will be no warnings.")
            qt = true
    def listCompare(list1,list2) -> list:
        # These two lists must be the same length and contain the same type of object. 
        boolList = [false for i in range(len(list1))]
        for i in range(len(list1)):
            boolList[i]= list1[i]==list2[i]
        return boolList
    def multiChecker(correctAnswers, inCollected, receivedAnswers=list(""), recPhrases=list("")) -> list:
        # inCollected describes whether the values to compare have already been collected.
        if (not inCollected):
            receivedAnswers = list()
            for i in range(len(correctAnswers)):
                receivedAnswers[i] = renpy.input(recPhrases[i])
        return listCompare(correctAnswers,receivedAnswers)
    def rightCounter(boolvarsList) -> list:
        j = 0.0
        fracRight = 0.0
        for bean in boolvarsList:
            if bean:
                j+=1
        fracRight = j/len(boolvarsList)
        rights = [j,fracRight]
        return rights
    def jealousy(spokenId):
        if(al.aff >= 2.0 and al.idNum != spokenId):
            renpy.say(r1,"You'd really betray me? Just like that? After everything we've done together?")
            al.aff -= 0.1
        if(gw.aff >= 2.0 and gw.idNum != spokenId):
            renpy.say(r2,"Oh, so you're more willing to be with them than me? You'd throw everything we have away for them?")
            gw.aff -= 0.1
        if(ho.aff >= 2.0 and ho.idNum != spokenId):
            renpy.say(hA,"I thought we had something, you and I...")
            renpy.say(hA,"But then you abandoned me to go frolic with them...")
            renpy.say(hA,"How could you be so cruel?")
            renpy.say(hA,"How could you act with such callous disregard towards my emotions?")
            renpy.say(hA,"After all we've been through...")
            for i in range(6):
                renpy.say(hA,"How could you?")
            renpy.say(hA,"HOW COULD YOU???")
            ho.aff -= 0.3
            nvl_clear()
    class Char:
        ima  = None
        taskNum = 0
        aff = 0.0
        idNum = ""
        name = " "
        genChooser = 120983736720298382937289
        refusedList = []
        denialList = []
        roofWith = True
        denied = False
        isIma = False
        oathBound = False
        oathBreak = False
        numRuns = 0
        roofVisits = 0
        numDenials = 0
        def __init__(self, idNum, gen, name, filepath, folder, isL2D, isGenChangeable, canBib, bass, genChooser, refusedList = [], denialList = [], isIma = False, customFallback = "noFall"):
            self.name = name
            self.idNum = idNum
            # Used as a unique identification number to differentiate between models of the same name
            self.filepath = filepath
            self.gen = gen
            # gen is a string that is "boy" or "girl"
            self.folder = folder
            self.bass = bass
            self.isIma = isIma
            # usually .6, but can be customized
            self.alia = {"idle":"m01","scared":"m02","excited":"m03","pout":"m04","embarassed":"m05"}
            self.isL2D = isL2D
            self.customFallback = customFallback
            self.genChooser = genChooser
            self.refusedList = refusedList
            self.denialList = denialList
            if (isL2D):
                if (canBib):
                    self.alia["avf"]="bibac"
                if (isGenChangeable):
                    filem = filepath+"m"
                    filef = filepath+"f"
                    foldm = folder+"m"
                    foldf = folder+"f"
                    charm = Live2Ds(filem, charFold = foldm, fallback = Placeholder(base = "boy", text = self.name),base=self.bass,aliases = self.alia)
                    charf = Live2Ds(filef, charFold = foldf, fallback = Placeholder(base = "girl", text = self.name),base=self.bass,aliases = self.alia)
                    self.genChooser = renpy.random.random()*2
                    self.ima = ConditionSwitch(self.genChooser > 1, charf,True, charm)
                else:
                    self.ima = Live2Ds(self.filepath,charFold = self.folder, fallback = Placeholder(base = self.gen,text = self.name),base=self.bass, aliases = self.alia, )
            else:
                self.ima = renpy.displayable(self.filepath)
        def roofSuccess(self):
            store.caRBut = []
            store.caRLab = []
            store.caughtOrigin = ""
            randy = random.random()
            logger = 1-1.0/(1+math.exp(-0.435*(self.roofVisits-10)))
            if(randy > logger):
                store.caughtOrigin = self.name
                if (self.name != pname):
                    store.caRLab.append(f"{caughtOrigin.lower()}Break{str(day)}")
                    store.caRBut.append(f"Return to speaking with {self.name}.")
                renpy.jump("caughtR")
            else:
                if (self.name == pname):
                    renpy.jump("roofBreak"+str(self.roofVisits + 1))
                renpy.jump(self.name.lower()+"Roof"+str(self.roofVisits+1))
        def taskHandler(self) -> str:
            response = ""
            match self.taskNum:
                case 0:
                    response = "Oh! Thanks for bringing me back there. I might've gone off on a whole rant or something and you would've just had to listen to me {font=NotoSerifDisplay-VariableFont_wdth,wght.ttf}keep on talking foreeeever!{/font}"
                case 1:
                    response = "Whoopsies! I did it again, didn't I? Silly me. Thanks for helping me keep myself in check!"
                case 2:
                    response = "I did it again, huh? Thanks, I guess..."
                case 3:
                    self.show("pout",genpos,"",False)
                    self.aff -= .01
                    response = "I'm starting to think you don't care about anything I'm saying..."
                case n if n>=4:
                    self.show("pout",genpos,"",False)
                    self.aff -= .02*(1+0.1*n)**(n-3)
                    response =  "Yeah, you definitely don't care about what I'm saying!"
            self.taskNum += 1
            return response
        def show(self,aliWanted,pos,wi,hasTrans):
            if (self.isL2D and live2d_there(self.folder)):
                nam = self.name + " " + aliWanted
                renpy.show(nam, at_list = [pos],what = self.ima,tag="char_"+self.idNum)
            elif (self.isIma):
                renpy.show(self.filepath,at_list = [pos],what = self.ima,tag = "ima_"+self.idNum)
            else:
                renpy.show(self.name, at_list = [pos],what=self.ima,tag="char_"+self.idNum)
            if(hasTrans):
                renpy.with_statement(wi)
        def hide(self,wi,hasTrans):
        # seems to be kind of broken, probably best to add a scene after every instance of this to make sure it actually does what's intended.
            # renpy.hide(self.name)
            if (self.isIma):
                renpy.hide("ima_"+self.idNum)
            else:
                renpy.hide("char_"+self.idNum)
            # renpy.say(p,str(self.genChooser)) 
            # Used for testing if genChooser was working properly
            if(hasTrans):
                renpy.with_statement(wi,always=True)
        def refused(self):
            for phrase in self.refusedList:
                renpy.say(self.name,phrase)
            if (self.idNum != "004"):
                self.show("pout",genpos,dis,True)
                renpy.say(self.name,"Fine. Whatever. See if I care.")
            self.aff -= 0.1
            self.denied = true
            renpy.jump(f"break_{str(day)}")
        def refuse(self):
            if (self.idNum != "004"):
                for phrase in self.denialList:
                    renpy.say(self.name,phrase)
                renpy.say(self.name,"So there.")
                renpy.jump(f"break_{str(day)}")
            else:
                for i, lis in enumerate(self.denialList):
                    if (i==self.numDenials):
                        for phrase in lis:
                            renpy.say(self.name,phrase)
                        self.numDenials += 1
                if (self.numDenials >= 4):
                    for phrase in self.denialList[3]:
                        renpy.say(self.name,phrase)
                renpy.jump(f"break_{str(day)}")
        def run(self, speed = 32.0):
            moveLeftIn = MoveTransition(16.0/speed,enter = offscreenleft)
            moveRightIn = MoveTransition(16.0/speed, enter = offscreenright)
            moveLeftOut = MoveTransition(16.0/speed, leave = offscreenleft)
            moveRightOut = MoveTransition(16.0/speed, leave = offscreenright)
            if (self.numRuns%2==0):
                self.show("scared",genpos,moveLeftIn,true)
                renpy.pause(1/32)
                self.hide(moveRightOut, true)
            else:
                self.show("scared",genpos,moveRightIn,true)
                renpy.pause(1/32)
                self.hide(moveLeftOut, true)
            self.numRuns += 1
        def affOut(self) -> str:
            self.show("idle",genpos,dis,true)
            wor = "interesting."
            if (self.aff >= 2.0):
                wor = "irresistible."
            elif (self.aff >= 1.8):
                wor = "enchanting."
            elif (self.aff >= 1.6):
                wor = "captivating."
            elif (self.aff >= 1.4):
                wor = "winsome."
            elif (self.aff >= 1.2):
                wor = "charming."
            elif (self.aff >= 1.0):
                wor = "cute."
            elif (self.aff >= 0.8):
                wor = "lovely."
            elif (self.aff >= 0.6):
                wor = "appealing."
            elif (self.aff >= 0.4):
                wor = "endearing."
            elif (self.aff >= 0.2):
                wor = "pleasing."
            elif (self.aff >= 0.1):
                wor = "intriguing."
            elif (self.aff > -0.05):
                pass
            elif (self.aff >= -0.1):
                wor = "a bit of a nuisance."
            elif (self.aff >= -0.2):
                wor = "a right nuisance."
            elif (self.aff >= -0.4):
                wor = "bothersome."
            elif (self.aff >= -0.6):
                wor = "an honourable nuisance."
            elif (self.aff >= -0.8):
                wor = "disturbing."
            elif (self.aff >= -1.0):
                wor = "annoying."
            elif (self.aff >= -1.2):
                wor = "a proper annoyance."
            elif (self.aff >= -1.4):
                wor = "contemptible."
            elif (self.aff >= -1.6):
                wor = "despicable."
            elif (self.aff >= -1.8):
                wor = "reprehensible."
            elif (self.aff >= -2.0):
                wor = "the scum of the Earth."
            else:
                wor = "The Right Honourable Lord Nuisance of the City of London (How did you even manage to get them to hate you this much???)."
            return wor