# import log
import log


log.run()
    


import random
import time

def run():
    for _ in range(3):  # nur dreimal durchlaufen
        quest_1()
        #quest2()
        #quest3()
        print(f"Runde {_ + 1} abgeschlossen!")
        print("_______________________________")
        time.sleep(1)

def quest_1():
    mana = int(input("Gib dein Mana ein (Zahl): "))
    n = random.randint(-mana, mana)
    m = random.randint(-mana, mana)
    a = "a"
    b = "b"
    z = (n * a) + (m * b)
    print(f"Die Gleichung lautet: {n} * {a} + {m} * {b} = {z}")

if __name__ == "__main__":
    run()