default dmp = Char("001","girl",dname,"Live2D/dmpc","dmpc",True, False,True,.6,2)
default al = Char("002","", "Alva", "Live2D/al","al",True, True,False,.6,renpy.random.random()*2, refusedList = alRefused,denialList = alDeny)
default gw = Char("003","","Gwynedd","Live2D/gw","gw",True,True,False,.6,renpy.random.random()*2, refusedList = gwRefused,denialList = gwDeny)
default ho = Char("004","","Hoshi","Live2D/ho","ho",True,True,False,.6,renpy.random.random()*2, refusedList = hoRefused,denialList = hoDenies)
default gb = Char("005","","Garlic Bread","images/Garlic_Bread.png","Garlic_Bread",False,False,False,.6,-1, isIma = true, customFallback = "Garlic_Bread.png")
define nullChar = Char("","","","🖕","",False,None,None,0.0,-1.0)
define nullCharacter = Character()
image gIm = Transform("Garlic_Bread.png",zoom = 16.0)
$ gb.ima = gIm