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

        
        
        
        
        
        
        
        

the variable <kind> is always the full word and lowercase
    (I decided that using shorthand would make <kind> more confusing)
        (Dragonborns have "Black","Blue","Brass","Bronze" and that was going to get messy)



"""



def obtain_clas():
    """ Asks user for a str 1-12
        If input is invalid obtains a random int in the same range and turns it to str
        Assigns value to variable clas depending on the number given
        Prints to the user to inform them of what Class was chosen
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
    
    # Sets the value of <clas> to the corresponding shorthand and informs the user of their decision
    if clas_ask == "1":
        clas = "barb"
        print("\nYou are a Barbarian!")
        
    elif clas_ask == "2":
        clas = "bard"
        print("\nYou are a Bard!")
        
    elif clas_ask == "3":
        clas = "cler"
        print("\nYou are a Cleric!")
    
    elif clas_ask == "4":
        clas = "drui"
        print("\nYou are a Druid!")
    
    elif clas_ask == "5":
        clas = "figh"
        print("\nYou are a Fighter!")
    
    elif clas_ask == "6":
        clas = "monk"
        print("\nYou are a Monk!")
    
    elif clas_ask == "7":
        clas = "pala"
        print("\nYou are a Paladin!")
    
    elif clas_ask == "8":
        clas = "rang"
        print("\nYou are a Ranger!")
    
    elif clas_ask == "9":
        clas = "rogu"
        print("\nYou are a Rogue!")
        
    elif clas_ask == "10":
        clas = "sorc"
        print("\nYou are a Sorcerer")
        
    elif clas_ask == "11":
        clas = "warl"
        print("\nYou are a Warlock!")
        
    elif clas_ask == "12":
        clas = "wiza"
        print("\nYou are a Wizard!")

    return clas
    
    

def obtain_race():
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
        race = "dra"
        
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
            print("\nYou are a", kind.capitalize(), "Dragonborn!")
        
        # Randomly chooses one of the Cold colors
        elif kind_ask == "2":
            choices = ["silver","white"]
            chooser = random.randint(0,1)
            kind = choices[chooser]
            print("\nYou are a", kind.capitalize(), "Dragonborn!")
        
        # Randomly chooses one of the Fire colors
        elif kind_ask == "3":
            choices = ["brass","gold","red"]
            chooser = random.randint(0,2)
            kind = choices[chooser]
            print("\nYou are a", kind.capitalize(), "Dragonborn!")        
        
        # Randomly chooses one of the Lightning colors
        elif kind_ask == "4":
            choices = ["blue","bronze"]
            chooser = random.randint(0,1)
            kind = choices[chooser]
            print("\nYou are a", kind.capitalize(), "Dragonborn!")  

        # Green is the only Poison color
        elif kind_ask == "5":
            kind = "green"
            print("\nYou are a", kind.capitalize(), "Dragonborn!")  



    # Dwarf
    elif race_ask == "2":
        race = "dwa"
        kind = ""
        print("\nYou are a Dwarf!")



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
            print("\nYou are a", kind.capitalize(), "Elf!")
         
        # High
        elif kind_ask == "2":
            kind = "high"
            print("\nYou are a", kind.capitalize(), "Elf!")
        
        # Wood
        elif kind_ask == "3":
            kind = "wood"
            print("\nYou are a", kind.capitalize(), "Elf!")
        
        
        
    # Gnome
    elif race_ask == "4":
        race = "gno"
        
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
            print("\nYou are a", kind.capitalize(), "Gnome!")
            
        # Rock
        elif kind_ask == "2":
            kind = "rock"
            print("\nYou are a", kind.capitalize(), "Gnome!")



    # Goliath
    elif race_ask == "5":
        race = "gol"
        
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
            print("\nYou are a", kind.capitalize(), "Goliath!")
        
        # Fire Golitah
        elif kind_ask == "2":
            kind = "fire"
            print("\nYou are a", kind.capitalize(), "Goliath!")
        
        #Frost Goliath
        elif kind_ask == "3":
            kind = "frost"
            print("\nYou are a", kind.capitalize(), "Goliath!")
        
        # Hill Goliath
        elif kind_ask == "4":
            kind = "hill"
            print("\nYou are a", kind.capitalize(), "Goliath!")
        
        # Stone Goliath
        elif kind_ask == "5":
            kind = "stone"
            print("\nYou are a", kind.capitalize(), "Goliath!")
        
        # Storm Goliath
        elif kind_ask == "6":
            kind = "storm"
            print("\nYou are a", kind.capitalize(), "Goliath!")
        


    # Halfling
    elif race_ask == "6":
        race = "hal"
        print("\nYou are a Halfling!")



    # Human 
    elif race_ask == "7":
        race = "hum"
        print("\nYou are a Human!")


    
    # Orc
    elif race_ask == "8":
        race = "orc"
        print("\nYou are an Orc!")


    
    # Tiefling
    elif race_ask == "9":
        race = "tie"
        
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
            print("\nYou are an", kind.capitalize(), "Tiefling!")
        
        # Chthonic
        elif kind_ask == "2":
            kind = "chthonic"
            print("\nYou are a", kind.capitalize(), "Tiefling!")
        
        # Infernal
        elif kind_ask == "3":
            kind = "infernal"
            print("\nYou are an", kind.capitalize(), "Tiefling!")




if __name__ == ("__main__"):
#     clas = obtain_clas()
#     raw_stats = final_math.race_bonus(final_math.roll_stats())
#     stats, mods = final_math.sort_stats(clas,raw_stats)
#     skills = {"acrob":mods["dex"],
#           "anhan":mods["wis"],
#           "arcan":mods["int"],
#           "athle":mods["str"],
#           "decep":mods["cha"],
#           "histo":mods["int"],
#           "insig":mods["wis"],
#           "intim":mods["cha"],
#           "inves":mods["int"],
#           "medic":mods["wis"],
#           "natur":mods["int"],
#           "perce":mods["wis"],
#           "perfo":mods["cha"],
#           "persu":mods["cha"],
#           "relig":mods["int"],
#           "sloha":mods["dex"],
#           "steal":mods["dex"],
#           "survi":mods["wis"]}
    obtain_race()