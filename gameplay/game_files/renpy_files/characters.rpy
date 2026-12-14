#Characters are defined here
#insert json file??

define Katherina = Character('Katherina')
define Zain = Character('Zain', color='#007BFF')

image Katherina:
    'character1.png'
    zoom 0.15
image Zain:
    'character2.png'
    zoom 0.15

# CHOOSE CHARACTER CODE
#There are 2 possible characters to choose from:a

"character1.png"
"character2.png"

#Define the options of the character's portraits, define avatar as 1 and do not define 
#other choices. Depending on your selection in the following menu, the avatar will be redefined 
#and the DynamicImage will apply the value of the avatar to the image name, selecting the previously defined images for
#the character in question.


default avatar = 1
image maincharacterPortrait = Transform(DynamicImage("character[avatar].png"), zoom=0.15)

#When avatar equals 1, Ren'Py turns "character[avatar].png" into "character1.png", if it equals 2, the menu option for
#character 2 will change the avatar value to 2 and show character2.png. 

#The menu is defined in the script.rpy file, it looks like this:

#menu:
#   "Choose Character 1":
#        $ avatar = 1
 
#    "Choose Character 2":
#        $ avatar = 2
  
#from then on reference by: 

#show maincharacterPortrait

define Amara = Character('Amara', color='#cc0066')
image Amara:
    'amara.png'
    zoom 0.15
image Amara_happy:
    'amara-happy.png'
    zoom 0.15

define Andy = Character('Andy', color='#cc0066')
image Andy:
    'andy.png'
    zoom 0.15
image Andy_happy:
    'andy-happy.png' 
    zoom 0.15

define Arjun = Character('Arjun', color='#cc0066')
image Arjun:    
    'arjun.png'
    zoom 0.15
image Arjun_happy:          
    'arjun-happy.png'
    zoom 0.15

define Chloe = Character('Chloe', color='#cc0066')
image Chloe:
    'chloe.png'
    zoom 0.15
image Chloe_happy:
    'chloe-happy.png'
    zoom 0.15

define Eda = Character('Eda', color='#cc0066')
image Eda:
    'eda.png'   
    zoom 0.15
image Eda_happy:
    'eda-happy.png'
    zoom 0.15

define Elena = Character('Elena', color='#cc0066')
image Elena:
    'elena.png'
    zoom 0.15
image Elena_happy:
    'elena-happy.png'
    zoom 0.15

define Jonathan = Character('Jonathan', color='#cc0066')
image Jonathan:
    'jonathan.png'
    zoom 0.15
image Jonathan_happy:
    'jonathan-happy.png'
    zoom 0.15

define Kenji = Character('Kenji', color='#cc0066')
image Kenji:
    'kenji.png'
    zoom 0.15
image Kenji_happy:
    'kenji-happy.png'
    zoom 0.15

define Kojo = Character('Kojo', color='#cc0066')
image Kojo:
    'kojo.png'
    zoom 0.15
image Kojo_happy:
    'kojo-happy.png'
    zoom 0.15

define Liam = Character('Liam', color='#cc0066')
image Liam:
    'liam.png'  
    zoom 0.15
image Liam_happy:
    'liam-happy.png'
    zoom 0.15

define Mateo = Character('Mateo', color='#cc0066')
image Mateo:    
    'mateo.png'
    zoom 0.15
image Mateo_happy:
    'mateo-happy.png'
    zoom 0.15

define Maya = Character('Maja', color='#cc0066')
image Maya:
    'maya.png'
    zoom 0.15
image Maya_happy:
    'maya-happy.png'
    zoom 0.15

define Minji = Character('Minji', color='#cc0066')
image Minji:
    'minji.png'
    zoom 0.15
image Minji_happy:
    'minji-happy.png'
    zoom 0.15

define Mohamed = Character('Mohamed', color='#cc0066')
image Mohamed:
    'mohamed.png'
    zoom 0.15
image Mohamed_happy:
    'mohamed-happy.png'
    zoom 0.15

define Noor = Character('Noor', color='#cc0066')
image Noor:
    'noor.png'
    zoom 0.15
image Noor_happy:
    'noor-happy.png'
    zoom 0.15

define Omar = Character('Omar', color='#cc0066')
image Omar:
    'omar.png'
    zoom 0.15
image Omar_happy:
    'omar-happy.png'
    zoom 0.15

define Peter = Character('Peter', color='#cc0066')
image Peter:
    'peter.png'
    zoom 0.15
image Peter_happy:   
    'peter-happy.png'
    zoom 0.15

define Pia = Character('Pia', color='#cc0066')
image Pia:
    'pia.png'
    zoom 0.15
image Pia_happy:
    'pia-happy.png'
    zoom 0.15

define Sari = Character('Sari', color='#cc0066')
image Sari:
    'sari.png'
    zoom 0.15
image Sari_happy:
    'sari-happy.png'
    zoom 0.15

define Sofia = Character('Sofia', color='#cc0066')
image Sofia:
    'sofia.png'
    zoom 0.15
image Sofia_happy:
    'sofia-happy.png'
    zoom 0.15

define Timothee = Character('Timothee', color='#cc0066')
image Timothee:
    'timothee.png'
    zoom 0.15
image Timothee_happy:
    'timothee-happy.png'
    zoom 0.15

define Topher = Character('Topher', color='#cc0066')
image Topher:
    'topher.png'
    zoom 0.15
image Topher_happy:
    'topher-happy.png'
    zoom 0.15

define Wangzhi = Character('Wangzhi', color='#cc0066')
image Wangzhi:
    'wangzhi.png'
    zoom 0.15
image Wangzhi_happy:
    'wangzhi-happy.png'
    zoom 0.15

define Zara = Character('Zara', color='#cc0066')
image Zara:
    'zara.png'
    zoom 0.15
image Zara_happy:
    'zara-happy.png'
    zoom 0.15



define Silhouette = Character('Silhouette', color='#cc0066')
image Silhouette:
    'silhouette.png'
    zoom 0.15

define Date = Character ("")
#define Date = Character("[selected_character['name']]") 
#image date_character = Transform(DynamicImage("images/" + selected_character["name"] + ".png"), zoom=0.15 )

