import sys

try:
    sys.path.append("py que")
    
    import attack
    import defense
    
    level = int(input())
    print("Attack_Power:",attack.attack_power(level))
    print("Defense_Power:",defense.defense_power(level)) 
except ModuleNotFoundError:
    print("Module path incorrect")