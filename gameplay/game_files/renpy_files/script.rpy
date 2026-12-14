# The script of the game goes in this file.


# renpyscripts_APcounter.rpy

#AFFECTION POINTS + GOOD ENDING/BAD ENDING INDICATOR
#First, create the variable. The best place to do so for variables like this one is at the very beginning of your "start" label:

init python:
#    import database

    import json
    import os
    import sys
    
    def load_matches(filename):

        json_path = os.path.join(
            config.gamedir,
            filename
        )

        with open(json_path, "r", encoding="utf-8") as file:
            return json.load(file)


default min_age = 21
default max_age = 25
default selected_character = None
default location_backgrounds = {
    "Alma": "bg_alma",
    "Arenberg Castle": "bg_arenberg",
    "Pangaea": "bg_pangaea",
    "Dormroom": "bg_dormroom",
    "Grote Markt": "bg_grotemarkt",
    "University Library": "bg_library",
    "University Hall": "bg_unihall",
    "Sint Donatus": "bg_sintdonatus",
    "Restaurant": "bg_restaurant"
}



label start:
    $ main_character_data = load_matches('main_character_info.json')
    $ religion_data = load_matches('worldview_religion_matches.json')
    $ politics_data = load_matches('worldview_politics_matches.json')
    $ gender_data = load_matches("gender_matches.json")
    $ age_data = load_matches("age_matches.json")   
    $ faculty_data = load_matches("faculty_selection.json")
    $ count_data = load_matches("faculty_selection_count.json")
    $ proximity_data = load_matches("proximity_matches.json")
    $ location_ch_data = load_matches("location_character.json")
    $ location_count_data = load_matches("location_counts.json")
    $ date_idea_data = load_matches("date_filter.json")
    $ gift_data= load_matches('gift_filter.json')
    $ best_gift_data = load_matches('best_gift.json')

    

    
   
    $ relationship = 0
#Every time you want to change the relationship value, you use the following:
    $ relationship += 1
# This increases the counter by 1.

#next, determine variables for a good ending and bad ending.
#if relationship >= 7:   # You can use any number you want instead of 5
#    call goodending    # Name you gave the label of your good ending
#else:
#    call badending    # Name you gave the label of your bad ending

#label start (OG):

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg_dormroom

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show Katherina at left
    with dissolve

    # These display lines of dialogue.

    Katherina "Hi! I'm Katherina."

    show Zain at right
    with dissolve

    Zain "And I'm Zain!"


    Katherina "I grew up in Belgium and study Anthropology at the Faculty of Social Sciences." 
    
    Katherina "I'm 28 years old and am looking for someone that makes spending all day studying a bit more 
    fun, and who makes the grey winters feel less bleak."

    Zain "As for me, I'm originally from Abu Dhabi, but I came to Leuven to study at the Engineering Faculty, 
    Material Engineering to be exact." 
    
    Zain "I'm also looking for love, and hoping to find someone to have a good time
    with so we can explore Belgium together."

    "Who do you want to play as?"

    menu:
        "Choose Katherina":
            $ avatar = 1
 
        "Choose Zain":
            $ avatar = 2

    if avatar == 1:
        $ main_character = main_character_data["katherina"][0]

    elif avatar == 2:
        $ main_character = main_character_data["zain"][0]

    hide Katherina
    with dissolve

    hide Zain
    with dissolve


    scene bg_selection
    with dissolve

    show maincharacterPortrait at center
    with dissolve

    "Exciting! Now let's start seeing what's out there. Yzou've got some things in common with a few potential dates."

    #"Character: [main_character['name']]"
    #"Religion: [main_character['religion']]"
    #"Political affiliation: [main_character['political_affiliation']]"

    $ religion_key = main_character["religion"].lower()
    $ religion_count = religion_data[religion_key][0]["COUNT(*)"]

    "[main_character['name']] is [main_character['religion']]. There are [religion_count] datable characters who share this religion!"

    $ politics_key = main_character["political_affiliation"].lower()
    $ politics_count = politics_data[politics_key][0]["COUNT(*)"]

    "When it comes to world views, [main_character['name']] is [main_character['political_affiliation']]. There are [politics_count] people that think just like you!"

    'Ready to find out more about your potential soulmates?'
    
    "Let's go!!"

    jump date_selection

label date_selection:

    hide maincharacterPortrait
    with dissolve

    show Silhouette
    with dissolve

    "Here in Leuven, we have all the options to meet new people. But let's look at your preferences first..."


    menu: 

        "Would you prefer to date men or women?"

        "Women":
            $gender_choice = "Female"
            $ gender_matches = gender_data["female_matches"]

        "Men":
            $gender_choice = "Male"
            $ gender_matches = gender_data["male_matches"]

    python:

        names = ""

        for character in gender_matches:
            names += character["name"] + ", "

        names = names.rstrip(", ")

    "Great! Your possible matches are: [names]"

    jump age_selection

label age_selection:

    "Now let's be more specific... what age range would you like your date to be in?"

    menu:
        "20-23":
            $ age_range = "20_23"

        "24-26":
            $ age_range = "24_26"

        "27-29":
            $ age_range = "27_29"

        "30-33":
            $ age_range = "30_33"


    $selected_list = gender_choice.lower() + "_" + age_range
    $age_filtered = age_data[selected_list]

   
    if age_filtered:

        "Awesome!These are your potential dates:"

        $ renpy.say(None, ", ".join(character["name"] for character in age_filtered))

        jump faculty_selection

    else:

        show bg_heartbreak

        show silhouette

        "Yikes... You are quite picky. There are no people matching your preferences." 
        
        "Better luck next time!"

        return MainMenu()

label faculty_selection:

    "Now that we've got the basics out of the way, let's see your preferences in what your date is studying..."

    "What faculty would you like your date to be in?"


    menu:
        "Faculty of Social Sciences":
            $ faculty = 'social_sciences'

        "Faculty of Engineering":
            $ faculty = 'engineering'
                
    $selected_list = gender_choice.lower() + "_" + age_range + "_" + faculty         
    $faculty_filtered = faculty_data[selected_list]

    if faculty_filtered:

        "You're getting and closer to finding your match! Here's what we've got so far:"

        $ renpy.say(None, ", ".join(character["name"] for character in faculty_filtered))

        jump final_selection

    else:

        "Oof, your standards are too high. We've got no other matches for you." 
        
        "Better luck next time!"

        jump game_over




label final_selection:

    $ match_count = count_data[selected_list][0]["match_count"]

    "We're getting closer! You've matched with [match_count] out of 24 different matches!"

    "Here are the people that matched with you:"

    hide Silhouette
    with dissolve

    python:
        for character in faculty_filtered:

            
            renpy.show(character['name'])
            renpy.with_statement(dissolve)

            renpy.say(None, character["name"] + '\n' + 
            'Age: ' + str(character["age"]) + '\n' + 
            'Course: ' + character["course"] + '\n' + 
            'Origin: ' + character["origin"])
           

            renpy.hide(character['name'])
            renpy.with_statement(dissolve)


label proximity:

    $ selected_list = gender_choice.lower() + "_" + age_range + "_" + faculty
    $ proximity_filtered = proximity_data[selected_list]

    "Now that we've narrowed your matches down, it would be good to know who's in your area:"


    if len(proximity_filtered) == 1:
        

        $ selected_character = proximity_filtered[0]

        show expression selected_character["name"] as selected_character
        with dissolve
        
        "You have found your best match-- no distance can keep you apart!"
        
    
    else:


        $ selected_character = proximity_filtered[0]

        show expression selected_character["name"] as selected_character
        with dissolve

        "Your closest match is [selected_character['name']]!"

    
    hide selected_character
    with dissolve

    show Silhouette
    with dissolve

        
label date_choice:

    $ matches = proximity_filtered

    if len(matches) == 0:
        jump game_over

   
    "These are your possible dates!"

    $ choices = [(character["name"], character) for character in matches]

    $ selected_character = renpy.display_menu(choices)

    $ date_name = selected_character["name"]
    $ Date = Character(date_name)

    "You have chosen [selected_character['name']]!"

    #define Date = Character("[selected_character['name']]") 
    
   
    hide Silhouette
    with dissolve

    show expression date_name
    with dissolve

    jump date_info

label date_info:



    if main_character["religion"].lower() == selected_character["religion"].lower():
        $ relationship += 1

    if main_character["origin"].lower() == selected_character["origin"].lower():
        $ relationship += 1

    if main_character["political_affiliation"].lower() == selected_character["political_affiliation"].lower():
        $ relationship += 1

    "[selected_character['name']] is waiting for you!"

    "Your current relationship score is [relationship]."


label date_location:
    
    hide expression selected_character["name"]
    with dissolve

    show expression selected_character["name"] + "_happy"
    with dissolve

    Date "Hi! You are [main_character['name']], right?"

    Date "Let's get going, I have a couple of places in mind!"


    $ available_locations = [
        location for location in location_ch_data["location_matches"]
        if location["char_name"] == selected_character["name"]]

   
    "Which would you like to explore?"

    $ choices = [(location["loc_name"], location) for location in available_locations]

    $ selected_location = renpy.display_menu(choices)

    "You will be meeting [selected_character['name']] at [selected_location['loc_name']]!"


    $ selected_location_count = 0

    python:

        for location in location_count_data["location_matches"]:
            if location["name"] == selected_location["loc_name"]:
                selected_location_count = location["character_count"]

    $ background = location_backgrounds[selected_location["loc_name"]]
    scene expression background
    with dissolve

    show expression selected_character["name"]
    with dissolve

    "Other people are at [selected_location['loc_name']] as well. There are [selected_location_count] people there, to be exact!"

    $ relationship += selected_location["location_AP"]



    jump date_pick


label date_pick:

    $ selected_date_idea = None

    python:
        for idea in date_idea_data["date_matches"]:
            if idea["loc_name"] == selected_location["loc_name"]:
                selected_date_idea = idea
                break


    "This is what we can do at [selected_location['loc_name']]: [selected_date_idea['date_idea_name']]"

    $ relationship += selected_date_idea["date_points"]

    "Your current relationship score is [relationship]."    


label gift:

    "You are having a nice [selected_date_idea['date_idea_name']] and get to know the person you are with."

    'Would you like to get your date a gift?'

    'You can choose from these options:'
    
    $ available_gifts = [
        gift for gift in gift_data["gift_matches"]
        if gift["char_name"] == selected_character["name"]]

   
    "What do you want to buy?"

    $ gift_choices = [(gift["gift_name"], gift) for gift in available_gifts]

    $ selected_gift = renpy.display_menu(gift_choices)

    "You are buying:"
    
    "[selected_gift['gift_name']]!"

    $ relationship += selected_gift["total_gift_points"]



    $ best_gift = None

   

    python:

        for character in best_gift_data['gift_matches']:
            if character['name'] == selected_character["name"]:
                best_gift = character["best_gift"]
                break

    if best_gift == selected_gift['gift_name']:

        hide expression selected_character["name"]
        with dissolve

        show expression selected_character["name"] + "_happy"
        with dissolve

        "This is [selected_character['name']] favorite!"

    else:
        
        "The best gift would have been [best_gift] but they will surely appreciate your effort."

    

label final_count:

    "Have you been successful in whooing your date?"
    "Based on common interests, backgrounds and the choices you made on your date, we will now calculate if you were truly a match:"
    
    if relationship >= 7:   # You can use any number you want instead of 5

        hide expression background
        with dissolve

        hide expression selected_character["name"] + "_happy"
        with dissolve 

        jump goodending    # Name you gave the label of your good ending

    else:

        hide expression background
        with dissolve

        hide expression selected_character["name"] + "_happy"
        with dissolve 

        jump badending 

label goodending:

    scene bg_hearts
    with dissolve

    show expression selected_character["name"] + "_happy"
    with dissolve 


    'You won! Sparks are flying! You have a lot in common and impressed them with your great date!'

return MainMenu()

label badending: 

    scene bg_heartbreak
    with dissolve

    show expression selected_character["name"]
    with dissolve 

    'You really come from two different worlds...'
    'Sorry, better luck next time...'

return MainMenu()

label game_over:

    scene bg_heartbreak

    'Forever alone...'
        

return MainMenu()
