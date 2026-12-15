import random
import final_math

"""
THINGS OF NOTE:

the variable <clas> is always 4 letters long and the first 4 letters of the Class Name
        
        Barbarian == "barb"
        Bard == "bard"
        Cleric == "cler"
        Druid == "drui"
        Fighter == "figh"
        Monk == "monk"
        Paladin == "pala"
        Ranger == "rang"
        Rogue == "rogu"
        Sorcerer == "sorc"
        Warlock == "warl"
        Wizard == "wiza"

the variable <race> is always 3 letters long and the first 3 letters of the Race Name

        Dragonborn == "dra"
        Dwarf == "dwa"
        Elf == "elf"
        Gnome == "gno"
        Goliath == "gol"
        Halfling == "hal"
        Human == "hum"
        Orc == "orc"
        Tiefling == "tie"

skills are always 5 letters long and the first 5 letters of the Skill Name
EXCEPT for [Animal Handling] and [Sleight of Hand] which are shortened to anhan and sloha respectively

        Acrobatics = "acrob"
        Animal Handling = "anhan"
        Arcana = "arcan"
        Athletics = "athle"
        Deception = "decep"
        History = "histo"
        Insight = "insig"
        Intimidation = "intim"
        Investigation = "inves"
        Medice = "medic"
        Nature = "natur"
        Perception = "perce"
        Performance = "perfo"
        Persuation = "persu"
        Religon = "relig"
        Sleight of Hand = "sloha"
        Stealth = "steal"
        Survival = "survi"
        
the variable <kind> is always the full word and lowercase if applicable. Otherwise it's just a blank space
    (I decided that using shorthand would make <kind> more confusing)
        (Dragonborns have "black","blue","brass","bronze" and that was going to get messy)



"""



def obtain_clas():
    """ Asks user for a str 1-12
        If input is invalid obtains a random int in the same range and turns it to str
        Assigns value to variable clas depending on the number given
        Returns the clas """
    
    clas_ask = input("What Class would you like to be? Please input the corresponding number:\n"
                     "1. Barbarian\n"
                     "2. Bard\n"
                     "3. Cleric\n"
                     "4. Druid\n"
                     "5. Fighter\n"
                     "6. Monk\n"
                     "7. Paladin\n"
                     "8. Ranger\n"
                     "9. Rogue\n"
                     "10. Sorcerer\n"
                     "11. Warlock\n"
                     "12. Wizard\n"
                     "Your Choice: ")
    
    # Ensures a class is choosen even if input is invalid
    options = ["1","2","3","4","5","6","7","8","9","10","11","12"]
    if clas_ask not in options:
        print("Sorry, that was not a valid input. Your class has now been put up to chance.\n")
        clas_ask = str(random.randint(1,12))
    
    # Sets the value of <clas> to the corresponding shorthand
    
    # Barbarian
    if clas_ask == "1":
        clas = "barb"
    
    # Bard
    elif clas_ask == "2":
        clas = "bard"
        
    # Cleric
    elif clas_ask == "3":
        clas = "cler"

    # Druid
    elif clas_ask == "4":
        clas = "drui"
    
    # Fighter
    elif clas_ask == "5":
        clas = "figh"

    # Monk
    elif clas_ask == "6":
        clas = "monk"

    # Paladin
    elif clas_ask == "7":
        clas = "pala"
   
   # Ranger
    elif clas_ask == "8":
        clas = "rang"
  
    # Rogue
    elif clas_ask == "9":
        clas = "rogu"
   
    # Sorcerer
    elif clas_ask == "10":
        clas = "sorc"
        
    # Warlock
    elif clas_ask == "11":
        clas = "warl"
        
    # Wizard
    elif clas_ask == "12":
        clas = "wiza"

    return clas
    
    

def obtain_race():
    """ Asks user for a str 1-9
        If input is invalid obtains a random int in the same range and turns it to str
        Assigns value to variable race depending on the number given
            If race has multiple types again asks for a str number and defines type accordingly
            If race only has one type assigns type as "" (a blank str)
        Returns the race and type """
    
    race_ask = input("What Race would you like to be? Please input the corresponding number:\n"
                     "1. Dragonborn\n"
                     "2. Dwarf\n"
                     "3. Elf\n"
                     "4. Gnome\n"
                     "5. Goliath\n"
                     "6. Halfling\n"
                     "7. Human\n"
                     "8. Orc\n"
                     "9. Tiefling\n"
                     "Your Choice: ")
    
    # Ensures a class is choosen even if input is invalid
    options = ["1","2","3","4","5","6","7","8","9"]
    if race_ask not in options:
        print("Sorry, that was not a valid input. Your race has now been put up to chance.\n")
        race_ask = str(random.randint(1,9))
    
    
    # Dragonborn
    if race_ask == "1":
        race = "dragonborn"
        
        # For the color/kind of Dragonborn the user will be
        kind_ask = input("\nWhat element would you like to breathe? Please input the corresponding number:\n"
                         "1. Acid\n"
                         "2. Cold\n"
                         "3. Fire\n"
                         "4. Lightning\n"
                         "5. Poison\n"
                         "Your Choice: ")
        options = ["1","2","3","4","5"]
        # Same reducancy as before
        if kind_ask not in options:
            print("\nSorry, that was not a valid input. Your color has now been put up to chance.")
            kind_ask = str(random.randint(1,5))
        
        # Randomly chooses one of the Acid colors
        if kind_ask == "1":
            choices = ["black","copper"]
            chooser = random.randint(0,1)
            kind = choices[chooser]
        
        # Randomly chooses one of the Cold colors
        elif kind_ask == "2":
            choices = ["silver","white"]
            chooser = random.randint(0,1)
            kind = choices[chooser]
        
        # Randomly chooses one of the Fire colors
        elif kind_ask == "3":
            choices = ["brass","gold","red"]
            chooser = random.randint(0,2)
            kind = choices[chooser]     
        
        # Randomly chooses one of the Lightning colors
        elif kind_ask == "4":
            choices = ["blue","bronze"]
            chooser = random.randint(0,1)
            kind = choices[chooser]

        # Green is the only Poison color
        elif kind_ask == "5":
            kind = "green"



    # Dwarf
    elif race_ask == "2":
        race = "dwarf"
        kind = ""



    # Elf
    elif race_ask == "3":
        race = "elf"
        
        # User chooses what type of elf they are
        kind_ask = input("\nWhat type of Elf are you? Please input the corresponding number:\n"
                         "1. Drow\n"
                         "2. High\n"
                         "3. Wood\n"
                         "Your Choice: ")
        options = ["1","2","3"]
        # Same reducancy as before
        if kind_ask not in options:
            print("\nSorry, that was not a valid input. Your type has now been put up to chance.")
            kind_ask = str(random.randint(1,3))
        
        # Drow
        if kind_ask == "1":
            kind = "drow" 

        # High
        elif kind_ask == "2":
            kind = "high"

        # Wood
        elif kind_ask == "3":
            kind = "wood"

        
        
    # Gnome
    elif race_ask == "4":
        race = "gnome"
        
        # User chooses what type of gnome they are
        kind_ask = input("\nWhat type of Gnome are you? Please input the corresponding number:\n"
                         "1. Forest\n"
                         "2. Rock\n"
                         "Your Choice: ")
        options = ["1","2"]
        # Same reducancy as before
        if kind_ask not in options:
            print("\nSorry, that was not a valid input. Your type has now been put up to chance.")
            kind_ask = str(random.randint(1,2))
        
        # Forest
        if kind_ask == "1":
            kind = "forest"

        # Rock
        elif kind_ask == "2":
            kind = "rock"



    # Goliath
    elif race_ask == "5":
        race = "goliath"
        
        # Ask for the kind of Goliath the user will be
        kind_ask = input("\nWhat is your giant lineage? Please input the corresponding number:\n"
                         "1. Cloud\n"
                         "2. Fire\n"
                         "3. Frost\n"
                         "4. Hill\n"
                         "5. Stone\n"
                         "6. Storm\n"
                         "Your Choice: ")
        options = ["1","2","3","4","5","6"]
        # Same reducancy as before
        if kind_ask not in options:
            print("\nSorry, that was not a valid input. Your lineage has now been put up to chance.")
            kind_ask = str(random.randint(1,6))
        
        # Cloud Goliath
        if kind_ask == "1":
            kind = "cloud"
        
        # Fire Golitah
        elif kind_ask == "2":
            kind = "fire"

        #Frost Goliath
        elif kind_ask == "3":
            kind = "frost"

        # Hill Goliath
        elif kind_ask == "4":
            kind = "hill"

        # Stone Goliath
        elif kind_ask == "5":
            kind = "stone"

        # Storm Goliath
        elif kind_ask == "6":
            kind = "storm"
        


    # Halfling
    elif race_ask == "6":
        race = "halfling"
        kind = ""



    # Human 
    elif race_ask == "7":
        race = "human"
        kind = ""
        

    
    # Orc
    elif race_ask == "8":
        race = "orc"
        kind = ""


    
    # Tiefling
    elif race_ask == "9":
        race = "tiefling"
        
        # User chooses what type of tiefling they are
        kind_ask = input("\nWhat type of Tiefling are you? Please input the corresponding number:\n"
                         "1. Abyssal\n"
                         "2. Chthonic\n"
                         "3. Infernal\n"
                         "Your Choice: ")
        options = ["1","2","3"]
        # Same reducancy as before
        if kind_ask not in options:
            print("\nSorry, that was not a valid input. Your type has now been put up to chance.")
            kind_ask = str(random.randint(1,3))
        
        # Abyssal
        if kind_ask == "1":
            kind = "abyssal"

        # Chthonic
        elif kind_ask == "2":
            kind = "chthonic"

        # Infernal
        elif kind_ask == "3":
            kind = "infernal"


    return race, kind



def prof_printer(prof_list, skills, msg):
    """Takes in the generated list of proficencies,
    a complete list of all the skills,
    and the specific skill being printed (including a ":" at the end for printing purposes)
    
    takes the first (lowercased) 5 letters of the <msg> (with two corrections for the outliers of "anhan" and "sloha")
    
    uses the first 5 letters to find if user is proficent
    
    prints with + if proficient
    
    prints without a + if not proficient
        
    """
    
    # To find the shorthand variable name of the skill
    variable = msg[0:5].lower()
    
    # to correct for the two exceptions (Animal Handling and Sleight of Hand)
    if variable == "anima":
        variable = "anhan"
    if variable == "sleig":
        variable = "sloha"
    
    # This is for adding a "+" to the numbers equal to zero and greater because not having the "+" there was visually bothering me
    if skills[variable] >= 0:
        skills_variable = "+"+str(skills[variable])
    else:
        skills_variable = str(skills[variable])
    
    # This is to see if user is proficient in this skill, if they are add a "+" to the beginning to signify as such
    if variable in prof_list:
        print("+", msg, skills_variable)
    else:
        print(msg, skills_variable)


if __name__ == ("__main__"):
    # Asks and remember's user's clas and race
    clas = obtain_clas()
    print()
    race, kind = obtain_race()
    
    
    # Calls funcs from final_math to do all the math stuff
    # (roll and allocate stats, find modifiers, choose proficenies, find value of skills)
    stats, mods = final_math.sort_stats(clas, final_math.roll_stats())
    profs = final_math.choose_profs(clas)
    skills = final_math.find_skills(mods, profs)


    # So we can nicely print the user's Class and also keep our 4 length variables
    match clas:
        case "barb":
            printer = "Barbarian"
            
        case "bard":
            printer = "Bard"
            
        case "cler":
            printer = "Cleric"
            
        case "drui":
            printer = "Druid"
            
        case "figh":
            printer = "Fighter"
            
        case "monk":
            printer = "Monk"
            
        case "pala":
            printer = "Paladin"
            
        case "rang":
            printer = "Ranger"
            
        case "rogu":
            printer = "Rogue"
            
        case "sorc":
            printer = "Sorcerer"
            
        case "warl":
            printer = "Warlock"
            
        case "wiza":
            printer = "Wizard"
        
    
    # To remove the weird space if there isn't a kind
    if kind == "":
        # Tells user their race and class
        print("\nYou are a", race.capitalize(), printer)
    else:
        # Tells user their race and class
        print("\nYou are a", kind.capitalize(), race.capitalize(), printer)
    
    
    # For each stat adds a plus to the front if the value is 0 or greater because that was bothering me
    if mods["str"] >= 0:
        mods_str = "+"+str(mods["str"])
    else:
        mods_str = str(mods["str"])
    
    if mods["dex"] >= 0:
        mods_dex = "+"+str(mods["dex"])
    else:
        mods_dex = str(mods["dex"])
    
    if mods["con"] >= 0:
        mods_con = "+"+str(mods["con"])
    else:
        mods_con = str(mods["con"])
    
    if mods["int"] >= 0:
        mods_int = "+"+str(mods["int"])
    else:
        mods_int = str(mods["int"])
        
    if mods["wis"] >= 0:
        mods_wis = "+"+str(mods["wis"])
    else:
        mods_wis = str(mods["wis"])
    
    if mods["cha"] >= 0:
        mods_cha = "+"+str(mods["cha"])
    else:
        mods_cha = str(mods["cha"])
    
    # Prints user's stat values and modifiers
    print("\nStrength:", stats["str"],"(" + mods_str + ")")
    print("Dexterity:", stats["dex"],"|","(" + mods_dex + ")")
    print("Constitution:", stats["con"],"(" + mods_con + ")")
    print("Intelligence:", stats["int"],"(" + mods_int + ")")
    print("Wisdom:", stats["wis"],"(" + mods_wis + ")")
    print("Charisma:", stats["cha"],"(" + mods_cha + ")\n")
    
    
    # For iterating and making things look nice 
    list_of_skills=("Acrobatics:", "Animal Handling:", "Arcana:", "Athletics:", "Deception:", "History:", "Insight:", "Intimidation:", "Investigation:", "Medicine:", "Nature:", "Perception:", "Performance:", "Persuation:", "Religon:", "Sleight of Hand:", "Stealth:", "Survival:")
    # Prints user's skills and designates which is proficient
    for item in list_of_skills:
        prof_printer(profs, skills, item)
        
    # TO DO
        # IN final_math
            # Rogue Expertise
            # Race proficencies (only elf?)
    # Make READ.ME
    

    