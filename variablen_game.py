import log
log.run()

import random

def exercise1():
    """
    Erstes Übungsformat:
    Zufällige Zahl * a + Zufällige Zahl * b = Zufällige Zahl * a + Zufällige Zahl * b
    """
    c1 = random.randint(1, 9)
    c2 = random.randint(1, 9)
    d1 = random.randint(1, 9)
    d2 = random.randint(1, 9)

    aufgabe = f"{c1}a + {c2}b = {d1}a + {d2}b"
    return aufgabe

def exercise2():
    """
    Zweites Übungsformat:
    Zufällige Zahl * a + Zufällige Zahl * b * (Zufällige Zahl) = a² oder b² oder ähnliches
    """
    c1 = random.randint(1, 9)
    c2 = random.randint(1, 9)
    c3 = random.randint(2, 4)  # kleiner Multiplikator
    var = random.choice(["a", "b"])  # zufällig a oder b
    result = random.choice([f"{var}²", var])  # manchmal Quadrat, manchmal einfach

    aufgabe = f"{c1}{var} + {c2}b * {c3} = {result}"
    return aufgabe

if __name__ == "__main__":
    print("Übung 1:", exercise1())
    print("Übung 2:", exercise2())
