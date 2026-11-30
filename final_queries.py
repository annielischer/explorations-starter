import random
import final_math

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
    
#     if race_ask == "1":
#         #Dragonborn
#         #Black, Blue, Brass, Bronze, Copper, Gold, Green, Red, Silver, White
#     
#     elif race_ask == "2":
#         #Dwarf
#         #double check options(??)
#     
#     elif race_ask == "3":
#         #Elf
#         #Drow, High, Wood
#     
#     elif race_ask == "4":
#         #Gnome
#         #Forest, Rock
#     
#     elif race_ask == "5":
#         #Goliath
#         #Cloud, Fire, Frost, Hill, Stone, Storm
#         
#     elif race_ask == "6":
#         #Halfing
#         
#     elif race_ask == "7":
#         #Human
#         
#     elif race_ask == "8":
#         #Orc
#         
#     elif race_ask == "9":
#         #Tiefling
#         #Abyssal, Chthonic, Infernal



if __name__ == ("__main__"):
    clas = obtain_clas()
    raw_stats = final_math.race_bonus(final_math.roll_stats())
    stats, mods = final_math.sort_stats(clas,raw_stats)
    skills = {"acrob":mods["dex"],
          "anhan":mods["wis"],
          "arcan":mods["int"],
          "athle":mods["str"],
          "decep":mods["cha"],
          "histo":mods["int"],
          "insig":mods["wis"],
          "intim":mods["cha"],
          "inves":mods["int"],
          "medic":mods["wis"],
          "natur":mods["int"],
          "perce":mods["wis"],
          "perfo":mods["cha"],
          "persu":mods["cha"],
          "relig":mods["int"],
          "sloha":mods["dex"],
          "steal":mods["dex"],
          "survi":mods["wis"]}