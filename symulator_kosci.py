import random

print("Witaj w symulatorze rzutów kośćmi!")

decyzja = "tak"
while decyzja == "tak":
    decyzja = input("Wpisz tak, aby rzucić kośćmi..." )
    if decyzja == "tak":
        rzut1 = random.randint(1, 6)
        rzut2 = random.randint(1, 6)
        print(f"Wynik rzutu: {rzut1} i {rzut2}")
    else:
        break


print("Dziękujemy za skorzystanie z symulatora rzutów kośćmi!")
