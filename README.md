# CSC110 Explorations Path | Final Project | DnD Stat Roller

The code is run through final_queries.py, final_math.py doesn't need to be opened for the code to run.

Once ran the code will ask a number of inputs and choose a value at random if given an invalid input.

After asking all its questions the code with display the following:
- The chosen Race and Class
- The stats (Str, Dex, Con, Int, Wis, Cha) and their modifier values
- The skills, labeled with the randomly chosen proficiencies, and the modifier values associated with them

Barebones List of Functions in final_math.py:
- roll_stats() | Takes in nothing, returns sorted list of 6 integers
- race_bonus(raw_stats) | Takes in sorted list of 6 integers, returns sorted list of 6 integers
- find_mods(stats) | Take in sorted list of 6 integers, returns sorted list of 6 integers
- sort_stats(clas, stat_nums) | Takes in 4 length string and list of 6 integers, calls race_bonus() and find_mods(), returns two dictionaries each with 6 entries
- choose_profs(clas) | Takes in 4 length string, returns variable length list with length 5 strings inside
- find_skills(mods, profs) | Takes in dictionary with 6 items and list of variable length that holds length 5 strings, returns dictionary with 18 items

Barebones List of Functions in final_queries.py:
- obtain_clas() | Takes in nothing, returns 4 length string
- obtain_race() | Takes in nothing, returns 3 length string and variable length string
- prof_printer() | Takes in a list and a dictionary and a string, prints a combination of the inputs, returns nothing
