import random


def roll_stats():
    
    final_stats = []
    
    # Runs 6 times. Once for each stat
    for each_stat in range(6):
        
        # Will reset every run, for each stat
        dice_collect = []
        
        # "Rolling" the four d6
        for rolls in range(4):
            dice_collect.append(random.randint(1,6))
        
        # Sorts so we can drop the lowest
        dice_collect = sorted(dice_collect)
        
        # Sort puts the lowest in idx one and we know there are only 4 items...
        # So this is just better than a for loop
        # Adds the highest three and appends it to the list of (final) complete stats
        final_stats.append(dice_collect[1]+dice_collect[2]+dice_collect[3])
    
    return sorted(final_stats)




def race_bonus(raw_stats):
    """ Does dirty math to allocate stat bonuses
        Doesn't catch all cases, but I'm not trying to do crazy logic
        
        Priority:
        Greatest Value (5)
        Least Value (0)
        Second Greatest Value (4)
        Third Greatest Value (3)
        Fourth Greatest Value (2)
        Fifth Greatest Value (1)
    """
    # Values that change their modifier value after increasing by 1
    oners = [3,5,7,9,11,13,15,17]
    # Values that change their modifier value after increasing by 2
    twoers = [4,6,8,10,12,14,16,18]

    # If greatest can be increased by 2
    if raw_stats[5] in twoers:
        raw_stats[5] += 2
        
        # Priority to the +1 is the least, then the second greatest, then you decend from there
        if raw_stats[0] in oners:
            raw_stats[0] += 1
            
        elif raw_stats[4] in oners:
            raw_stats[4] += 1
            
        elif raw_stats[3] in oners:
            raw_stats[3] += 1
            
        elif raw_stats[2] in oners:
            raw_stats[2] += 1
            
        elif raw_stats[1] in oners:
            raw_stats[1] += 1
        
        else:
            raw_stats[4] += 1
    
    # Sees if the least, then the second greatest, then decending from there is a twoer. Always +1 to the greatest
    elif raw_stats[0] in twoers:
        raw_stats[0] += 2
        raw_stats[5] += 1
    
    elif raw_stats[4] in twoers:
        raw_stats[4] += 2
        raw_stats[5] += 1
    
    elif raw_stats[3] in twoers:
        raw_stats[3] += 2
        raw_stats[5] += 1
    
    elif raw_stats[2] in twoers:
        raw_stats[2] += 2
        raw_stats[5] += 1
    
    elif raw_stats[1] in twoers:
        raw_stats[1] += 2
        raw_stats[5] += 1
    
    # No stats are a twoer, therefore all are oners. So +1 the two greatest and the least
    else:
        raw_stats[5] += 1
        raw_stats[4] += 1
        raw_stats[0] += 1
    
    return sorted(raw_stats)




def find_mods(stats):
    
    mods = []
    
    # Converts each stat into it's respective modifier value
    for stat in stats:
        
        # Value of 3 is Modifier of -4
        if stat == 3:
            mods.append(-4)
            
        # Value of 4 or 5 is Modifier of -3
        elif stat == 4 or stat == 5:
            mods.append(-3)
            
        # Value of 6 or 7 is Modifier of -2
        elif stat == 6 or stat == 7:
            mods.append(-2)
            
        # Value of 8 or 9 is Modifier of -1
        elif stat == 8 or stat == 9:
            mods.append(-1)
            
        # Value of 10 or 11 is Modifier of +0
        elif stat == 10 or stat == 11:
            mods.append(0)
            
        # Value of 12 or 13 is Modifier of +1
        elif stat == 12 or stat == 13:
            mods.append(1)
            
        # Value of 14 or 15 is Modifier of +2
        elif stat == 14 or stat == 15:
            mods.append(2)
            
        # Value of 16 or 17 is Modifier of +3
        elif stat == 16 or stat == 17:
            mods.append(3)
            
        # Value of 18 or 19 is Modifier of +4
        elif stat == 18 or 19:
            mods.append(4)
            
        # Value of 20 is Modifier of +5
        else:
            mods.append(5)

    return mods






def sort_stats(clas, stat_nums):
    """ Allocates stats based on user's choosen Class
        Also finds the stat modifiers and does the same for them
        
        order is a tuple, that was an accident, but it still works
        
        calls both the find_mods func and race_bonus func
    """
    
    # Each clas has a predetermined order of greatest to least stat
    match clas:
        case "barb":
            order = ("str","dex","con","wis","cha","int")
            
        case "bard":
            order = ("cha","dex", "wis","con","int","str")
            
        case "cler":
            order = ("wis","con","str","dex","int","cha")
            
        case "drui":
            order = ("wis","dex","con","str","int","cha")
            
        case "figh":
            order = ("str","dex","con","wis","cha","int")
            
        case "monk":
            order = ("dex","str","wis","int","con","cha")
            
        case "pala":
            order = ("cha","str","con","wis","dex","int")
            
        case "rang":
            order = ("dex","wis","str","int","con","cha")
            
        case "rogu":
            order = ("dex","int","cha","wis","con","str")
            
        case "sorc":
            order = ("cha","con","dex","wis","int","str")
            
        case "warl":
            order = ("cha","dex","con","wis","int","str")
            
        case "wiza":
            order = ("int","dex","wis","con","cha","str")
    
    stat_nums=(race_bonus(stat_nums))
    
    # Places the greatest stat value in the highest "priority" stat, then continues from there
    stat_key = {order[0]:stat_nums[5],
                order[1]:stat_nums[4],
                order[2]:stat_nums[3],
                order[3]:stat_nums[2],
                order[4]:stat_nums[1],
                order[5]:stat_nums[0]}
    
    # Finds the modifiers for the stats
    stat_mods = find_mods(stat_nums)
    
    # Does the same thing as what happened with the stats, but this time with the modifiers
    mods_key = {order[0]:stat_mods[5],
                order[1]:stat_mods[4],
                order[2]:stat_mods[3],
                order[3]:stat_mods[2],
                order[4]:stat_mods[1],
                order[5]:stat_mods[0]}
    
    return stat_key, mods_key




def choose_profs(clas):
    
    final_list = []
    
    match clas:
        case "barb":
            skills = ["anhan", "athle", "intim", "natur", "perce", "survi"]
            num = 2
            
        case "bard":
            skills = ["acrob", "anhan", "arcan", "athle", "decep", "histo", "insig", "intim", "inves", "medic", "natur", "perce", "perfo", "persu", "relig", "sloha", "steal", "survi"]
            num = 3
            
        case "cler":
            skills = ["histo", "insig", "medic", "persu", "relig"]
            num = 2
            
        case "drui":
            skills = ["anhan", "arcan", "insig", "medic", "natur", "perce", "relig", "survi"]
            num = 2
            
        case "figh":
            skills = ["acrob", "anhan", "athle", "histo", "insig", "intim", "perce", "persu", "survi"]
            num = 2
            
        case "monk":
            skills = ["acrob", "athle", "histo", "insig", "relig", "steal"]
            num = 2
            
        case "pala":
            skills = ["athle", "insig", "intim", "medic", "persu", "relig"]
            num = 2
            
        case "rang":
            skills = ["anhan", "athle", "insig", "inves", "natur", "perce", "steal", "survi"]
            num = 3
            
        case "rogu":
            # EXPERTISE!!!!!
            skills = ["acrob", "athle", "decept", "insig", "intim", "inves", "perce", "persu", "sloha", "steal"]
            num = 4
            
        case "sorc":
            skills = ["arcan", "decep", "insig", "intim", "persu", "relig"]
            num = 2
            
        case "warl":
            skills = ["arcan", "decep", "histo", "intim", "inves", "natur", "relig"]
            num = 2
            
        case "wiza":
            skills = ["arcan", "histo", "insig", "inves", "medic", "natur", "relig"]
            num = 2

    
    # Runs for the number of proficencies that need to be choosen
    for time in range(num):
        # Chooses a Random Skill
        prof_skill = random.choice(skills)
        # Remembers the choosen Skill
        final_list.append(prof_skill)
        # Removes the choosen Skill as an option for future runs of the loop
        skills.remove(prof_skill)
        
    return sorted(final_list)

    
def find_skills(mods, profs):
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
    
    for item in profs:
        print(skills[item])
        skills[item] +=2
        print(skills[item])
    
    return skills
    

# HOW TO GRAB THE STUFF!!!!!!!!
# raw_stats = roll_stats()
# stats, mods = sort_stats("barb",raw_stats)
# skills = {"acrob":mods["dex"],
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



if __name__ == ("__main__"):
    clas = "barb"
    stats, mods = sort_stats(clas,roll_stats())
    skills = find_skills(mods, choose_profs(clas))
    
    print(skills)