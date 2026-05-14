import sys

try:
    name = input()
    level = int(input())
    weapon = input()

    if level < 1 or level > 100:
        raise Exception("Invalid Level")

    if weapon not in ["sword", "gun", "axe"]:
        raise Exception("Invalid Weapon")

    print("player", name, "is in level:", level, "with weapon", weapon)

except IndexError:
    print("Please provide name, level and weapon")

except ValueError:
    print("Level must be a number")

except Exception as e:
    print(e)