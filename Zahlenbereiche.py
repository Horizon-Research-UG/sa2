def run():
    for _ in range(2):  # nur einmal durchlaufen
        zahlenbereiche_Quest_1()
    #zahlenbereiche_Quest_2()

#############################################
# Ende Hauptprogramm
#############################################

##############################################
# anfang Zahlenbereiche Quest 1
##############################################
import time
import random

def zahlenbereiche_Quest_1():
    print("Zahlenbereiche Quest 1")
    time.sleep(1)
    if input("positive Zählzahlen - Heldenname: ") == "n":
        print("Richtig")
        time.sleep(1)
    else:
        print("Falsch, die richtigen Antwort ist: n")
        time.sleep(1)

if __name__ == "__main__":
    run()