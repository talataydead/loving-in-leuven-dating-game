# Loving in Leuven: An Interactive Dating Simulator
This is a point-and-click dating simulator designed, planned, and crafted by Jacinta R. Atayde and Meret Meister as a project component of the Information Structures and Implications class in the KU Leuven Digital Humanities Advanced Master's program.

## Project Overview
### Important Links
- [Frequency Checker](https://github.com/talataydead/loving-in-leuven-dating-game/blob/main/queries/loving_in_leuven_CHECKING.ipynb): This is a notebook used to check the frequency distribution of our database to see if our game points and options were fair for all NPCs and other variables
- [Database](https://github.com/talataydead/loving-in-leuven-dating-game/blob/main/database/sqlite-file/lovinginleuven_DB.sqlite): This is the sqlite file of our database, which we constructed ourselves. The schema codes can be found [here](https://github.com/talataydead/loving-in-leuven-dating-game/tree/main/database/schema-codes)
- [Graphics folder](https://github.com/talataydead/loving-in-leuven-dating-game/tree/main/graphics): All the graphics created for the game were uploaded here
### Gameplay Files
These are all the files needed for the game. They can be downloaded in order to properly run the Ren'Py exe file.
- [Game Flow](https://github.com/talataydead/loving-in-leuven-dating-game/blob/main/gameplay/loving_in_leuven_gameflow.drawio.png): We mapped the entire user journey along with the queries that lead to each outcome here.
- [JSON Files](https://github.com/talataydead/loving-in-leuven-dating-game/tree/main/gameplay/game_files/json-files): These are all the JSON files needed for the game
- [Ren'Py Files](https://github.com/talataydead/loving-in-leuven-dating-game/tree/main/gameplay/game_files/renpy_files): These contain all the Ren'Py scripts used for the game
- [Clean Notebook Query Walkthrough](https://github.com/talataydead/loving-in-leuven-dating-game/blob/main/loving_in_leuven_notebook_1512.ipynb): This file documents our entire process of building the QueryBuilder, different queries we used and how they relate to each scene of the game, as well as the JSON-query-save function that helped us store the results of each query.
- [Game ZIP Files](https://drive.google.com/drive/folders/1uJoUJIOm_RPeoh9065hgpoYfBrbi_MCO?usp=sharing): These are one-click play files, so there will be no need to download the entire project folders. (FOR MAC: Ensure you toggle security settings as the OS may block the Ren'Py file from running)

**NOTE:** If you cannot access the game ZIP files, please don't hesitate to contact us so that we can provide alternative ways to send them.

Jacinta R. Atayde (email: jacinta.atayde@student.kuleuven.be) ; Meret Meister (email: meret.meister@student.kuleuven.be)
### Game Mechanics
Users pick from 2 characters and, depending on preferences, get to encounter characters from the 24 in the dataset. There are some decisions that can amount to "affection points" or **APs** based on the character preferences. This means that if the user chooses something that a potential date likes, they become more likely to end up as a match depending on the attached affection points of the decision.
### Graphics
Multiple programs and resources were utilized for the game graphics:
1. Backgrounds were taken from pictures found online and edited and filtered through [Canva Pro](https://www.canva.com/pro/).
2. Sprites were generated from the open resource website [picrew - makowka](https://picrew.me/en).
### Dataset
The group conceptualized the data, but generative AI was used to help properly and fairly randomize attributes of each character, distribute affection points attached to gifts, and distribute data in join tables to avoid human error in creating biased outcomes. 

To cross-check frequency distribution among the character date choices, we conducted a few dynamic and aggregate queries and saved these in this [ipnyb notebook](https://github.com/talataydead/loving-in-leuven-dating-game/blob/main/queries/loving_in_leuven_CHECKING.ipynb)
### ERD
<img width="392" height="486" alt="LovinginLeuven_ERD drawio" src="https://github.com/user-attachments/assets/0a563642-0baf-4e23-8fc9-36d4a23f2395" />

Our ERD consists of 4 main tables -- characters, locations, date ideas, and gifts along with 2 join tables, available_for and character_preferences. 
### Generative AI Use
Generative AI was used for the following aspects of our project:
1. Auto-populating and revising our data (character details, affection points, and join tables) to ensure that possibilities are as even as possible and avoid human error that might cause bias/lean toward certain endings.
2. Determining how many affection points would amount to our "good ending" and "bad ending" by hypothetically running through our structured game flow to avoid human error.
<p> 
**NOTE:** 
  
GENERATIVE AI WAS NOT USED TO CREATE ALL IMAGES USED IN THE GAME. Canva Pro and its editing features (watercolor filter editor, picture galleries) were used for all visuals that were not sprites. Sprites were used through a free avatar generator online [picrew makowka](https://picrew.me/en)
</p>

## Tools & code used outside of ISI lesson plan
### Ren'Py
1. On Ren'Py, we adjusted the graphic user interface to fit into our chosen background.
2. Since our game has 2 possible playable characters, we found sample code in a Ren'Py forum and applied this to our game.
<img width="802" height="539" alt="WhatsApp Image 2026-12-06 at 18 14 06" src="https://github.com/user-attachments/assets/bdf88d03-2b47-4205-963a-7db5a5d6097b" />

### SQL
A WHERE-BETWEEN type query was used to retrieve data on our NPCs (age) 
<img width="802" height="539" alt="where-between1" src="https://github.com/user-attachments/assets/51cbe87e-ed4d-4b42-816e-d00ef721d9b5" />
<img width="797" height="419" alt="where-between2" src="https://github.com/user-attachments/assets/1fd4dc1a-8fc0-4f4d-9d52-02a01ba6ecf1" />

### Minor Bugs
<img width="1278" height="700" alt="Screenshot 2026-12-15 at 3 09 31 AM" src="https://github.com/user-attachments/assets/a068647c-bcf4-41b4-b64e-fe83f20150c5" />
1. On scene 3, there is a chance that users will be left with just 1 choice. This means they will be prompted to choose their only match the second time before going to a location.
<img width="1278" height="703" alt="Screenshot 2026-12-15 at 3 08 51 AM" src="https://github.com/user-attachments/assets/57611864-8ede-4a1d-a179-78f5b2e97bcc" />
2. On scene 4, there may occasionally be an error after choosing a location. If this happens, try clicking "Back" on the bottom option bar of the game and choosing another location.


