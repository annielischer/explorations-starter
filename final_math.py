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
    oners = [3,5,7,9,11,13,15,17]
    twoers = [4,6,8,10,12,14,16,18]

    oners_present=0
    
    if oners_present == 6:
        raw_stats[5] += 1
        raw_stats[4] += 1
        raw_stats[0] += 1

    elif raw_stats[5] in twoers:
        raw_stats[5] += 2
        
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
    
    else:
        raw_stats[5] += 1
        raw_stats[4] += 1
        raw_stats[0] += 1
    
    return sorted(raw_stats)




def find_mods(stats):
    
    mods = []
    
    # Converts in stat into it's respective modifier value
    for stat in stats:
    
        if stat == 3:
            mods.append(-4)
        elif stat == 4 or stat == 5:
            mods.append(-3)
        elif stat == 6 or stat == 7:
            mods.append(-2)
        elif stat == 8 or stat == 9:
            mods.append(-1)
        elif stat == 10 or stat == 11:
            mods.append(0)
        elif stat == 12 or stat == 13:
            mods.append(1)
        elif stat == 14 or stat == 15:
            mods.append(2)
        elif stat == 16 or stat == 17:
            mods.append(3)
        else:
            mods.append(4)

    return mods






def sort_stats(clas, stat_nums):
    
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

   
    stat_key = {order[0]:stat_nums[5],
                order[1]:stat_nums[4],
                order[2]:stat_nums[3],
                order[3]:stat_nums[2],
                order[4]:stat_nums[1],
                order[5]:stat_nums[0]}
   
    stat_mods = find_mods(stat_nums)
    
    mods_key = {order[0]:stat_mods[5],
                order[1]:stat_mods[4],
                order[2]:stat_mods[3],
                order[3]:stat_mods[2],
                order[4]:stat_mods[1],
                order[5]:stat_mods[0]}
    
    return stat_key, mods_key




# def choose_profs(clas):
#     if clas == "barb":
#         
#     elif clas == "bard":
#         
#     elif clas == "cler":
#         
#     elif clas == "drui":
#         
#     elif clas == "figh":
#         
#     elif clas == "monk":
#         
#     elif clas == "pala":
#         
#     elif clas == "rang":
#         
#     elif clas == "rogu":
#         
#     elif clas == "sorc":
#         
#     elif clas == "warl":
#         
#     elif clas == "wiza":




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



# if __name__ == ("__main__"):
#     