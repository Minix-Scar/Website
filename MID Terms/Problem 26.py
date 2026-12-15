import random

def rollToTarget(target):
    Val = 0
    Count = 0
    while True:
        roll = random.randint(1, 6)
        Val += roll
        Count += 1
        print(f"Rolled: {roll}")
        if Val >= target:
            break
    return Count

rolls = rollToTarget(15)
print(f"Number of rolls to reach Target Value:", {rolls})
