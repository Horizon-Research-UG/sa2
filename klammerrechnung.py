import log
log.run()
import time
import random

def run():
    runden = int(input("Wie viele Runden möchtest du spielen? "))
    for _ in range(runden): 
        quest1()
        quest2()
        quest3()
        print(f"Runde {_ + 1} abgeschlossen!")
        print("_______________________________")
        time.sleep(1)



#############################################
# anfang Klammerrechnung Quest 1
##############################################


def quest1():
    print("Klammer 1 - (a+b)*e")
    mana = int(input("Gib dein Mana ein (Zahl): "))
    a = random.randint(-mana, mana)
    b = random.randint(-mana, mana)
    e = random.randint(-mana, mana)
    x = (a + b) * e

    if input(f"Was ist ({a} + {b}) * {e} ? ") == str(x):
        print("Richtig")
    else:
        print("Falsch, die richtige Antwort ist:", x)

#############################################
# Ende Klammerrechnung Quest 1
#############################################


# quest  2 - klammerrechnung 2
def quest2():
    print("Klammer 2 - (a+b)*(e+f)")
    import random
    mana = int(input("Gib dein Mana ein (Zahl): "))
    a = random.randint(-mana, mana)
     #mit der einfach gerechnet werden kann
    b = random.randint(-mana, mana)
    e = random.randint(-mana, mana)
    f = random.randint(-mana, mana)
    x = (a + b) * (e + f)

    if input(f"Was ist ({a} + {b}) * ({e} + {f}) ? ") == str(x):
        print("Richtig")
    else:
        print("Falsch, die richtige Antwort ist:", x)   
#############################################
# Ende Klammerrechnung Quest 2







#############################################
# quest  3 - klammerrechnung mit einer variablen a
def quest3():
    print("Klammer 3 - (a+b)*a")
    import random
    mana = int(input("Gib dein Mana ein (Zahl): "))
    a = random.randint(-mana, mana)
    b = random.randint(-mana, mana)
    x = (a + b) * a

    if input(f"Was ist ({a} + {b}) * {a} ? ") == str(x):
        print("Richtig")
    else:
        print("Falsch, die richtige Antwort ist:", x)




#############################################
# Ende Hauptprogramm
#############################################

if __name__ == "__main__":
    run()