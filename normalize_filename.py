import os

def normalize_filenames(files):
    normalized_files = []
    for filename in files:
        new_parts = filename.split('.')
        name = new_parts[0]
        new_name = ""
        for i, letter in enumerate(name):
            if letter.isupper() and i > 0 and name[i-1].islower():
                new_name += "_"
            new_name += letter
        new_parts[0] = new_name
        filename = '.'.join(new_parts)   
        filename = filename.lower()
        normalized_files.append(filename)
    return normalized_files


#files = [
#    "hero_idle_01.png",
#    "hero_idle_02.png",
#    "enemyBat.png",
#    "enemy_slime.png",
#    "ITEM_potion.png",
#    "item_sword.PNG"
#]

path = r"C:\Users\7990589\Desktop\python-dev\sprites"

files = os.listdir(path)

print(normalize_filenames(files))




