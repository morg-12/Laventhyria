define fad = Fade(0.5,0.0,0.5,color = "#ffffff")
# In essence, this is to be the opposite of fade, used when something fades into white.
define dis = Dissolve(.5)
transform dying:
    linear 1.0 matrixcolor SaturationMatrix(0.0)
transform genpos:
    xalign 0.5
    yalign 0.125
transform lefpos:
    xalign 0
    yalign 0.125
transform ripos:
    xalign 1.0
    yalign 0.125
transform sxtnX:
    zoom 16.0
screen quicktime(choices,time,labels):
# A basic screen for quicktime events. May add to it later.
# Ensure that the number of labels is equal to the number of choices, plus one label at the end in case of failure. time must be a double.
    vbox:
        xalign 0.5 
        yalign 0.5
        for i, choice in enumerate(choices):
            textbutton choice action Jump(labels[i]) xalign 0.5
    timer time action Jump(labels[len(labels)-1])
screen multitapquicktime(choices,time,labels,numTaps):
    default timTaps = [0 for a in range(len(choices))]
    default maxTaps = -1
    default maxTappedInd = -1
    default timeDone = false
    default dupeTapInds = []
    if not timeDone:
        vbox:
            yalign 0.5
            xalign 0.5
            for i, choice in enumerate(choices):
                textbutton choice action [Function(timTaps.__setitem__,i,timTaps[i]+1), Function(renpy.restart_interaction)]
        timer time action SetScreenVariable("timeDone", true)
    else:
        for i, taps in enumerate(timTaps):
            if (taps > maxTaps):
                $ maxTaps = taps
                $ maxTappedInd = i
                $ dupeTapInds = [i]
            elif (taps == maxTaps):
                $ dupeTapInds.append(i)
        if(maxTaps<numTaps):
            $ renpy.jump(labels[len(labels)-1])
        elif len(dupeTapInds)>1:
            vbox:
                align(0.5,0.2)
                text "Select the option which you prefer most.":
                    size 100
                    color "#cc0000"
                    font "NotoSerifDisplay-VariableFont_wdth,wght.ttf"
            vbox:
                xalign 0.5
                yalign 0.5
                for ind in dupeTapInds:
                    textbutton choices[ind] action Jump(labels[ind])
        else:
            $ renpy.jump(labels[maxTappedInd])
                
    
screen death(buttonNames,jumpLabels,deathMessage):
# A basic attempt at making a death screen.
    modal True
    add "images/staying_up_late.png"
    vbox:
        align(0.5,0.2)
        text "Game Over":
            size 300
            color "#cc0000"
            font "NotoSerifDisplay-VariableFont_wdth,wght.ttf"
        text deathMessage xalign 0.5 yalign 0.4 size 36
    vbox:
        text "How will you continue?" size 60 yalign 0.6 font "NotoSerifDisplay-VariableFont_wdth,wght.ttf"
        align(0.5,0.7)
        for i, name in enumerate(buttonNames):
            textbutton name:
                text_color"#cc0000"
                hover_background Solid("#eec2ff")
                action Jump(jumpLabels[i]) 
                xalign 0.5 
screen taskbringer(taskDenialLisOTuples, taskAccSpeaker, taskAccChar, taskAccList = [], taskAccAffChange = 0.0, bg = "/images/staying_up_late.png"):
    predict False
    $ renpy.scene(bg)
    # taskAccSpeaker and taskAccChar are used for the character who is speaking's taskHandler and are thus necessary. The others are only needed if there's some special dialogue or additional chaqnge in aff as part of the run.
    default taskAccepted = None
    if (taskAccepted == None):
        frame:
            align(0.5,0.2)
            background "#212122"
            vbox:
                text "Would you like to use the Taskbringer?":
                    color "#aaa"
        vbox:
            yalign 0.5
            xalign 0.5
            textbutton "Yes":
                text_color "000"
                hover_background Solid("#9933ff")
                action SetScreenVariable("taskAccepted",true)
            textbutton "No":
                text_color "000"
                hover_background Solid("#9933ff")
                action SetScreenVariable("taskAccepted",false)
    elif (taskAccepted):
        $ renpy.invoke_in_new_context(renpy.say,taskAccSpeaker,taskAccChar.taskHandler())
        if (len(taskAccList)>0):
            for i, phrase in enumerate(taskAccList):
                $ renpy.invoke_in_new_context(renpy.say,taskAccSpeaker,phrase)
        $ taskAccChar.aff += taskAccAffChange
        $ renpy.end_interaction("🖕")
        # I got tired of dealing with a lot of renpy's nonsense so now it returns the middle finger emoji lol
    else:
        for speaker,phrase in taskDenialLisOTuples:
            $ renpy.invoke_in_new_context(renpy.say,speaker,phrase)
        $ renpy.end_interaction("🖕")


'''screen matrixProblem(rightAnswers, numRows, numCols):
    
    vbox:
        align(0.5,0.4)
        for i in range(numRows):
            for j in range(numCols):
                text "Please enter the entry in Row [curRow], Column [curCol]."'''


# To be worked on later.