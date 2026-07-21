import random

print("Witaj w symulatorze gry: Kamień, Papier, Nożyce!")

bron = {1: "kamień", 2: "papier", 3: "nożyce"}

while True:
    wybor = input("Czy chcesz zagrać w grę?(tak/nie)").lower().strip()
    match wybor:
        case 'tak':
            bot = random.randint(1,3)
            narzedzie_txt = input("Wybierz (1)kamień, (2)papier, (3)nożyce: ")

            if not narzedzie_txt.isdigit():
                print("Bład: podaj liczbę 1,2 lub 3")
                continue

            narzedzie = int(narzedzie_txt)

            if narzedzie not in [1, 2, 3]:
                print("Bład: Wybierz liczbę od 1 do 3!")
                continue
            
            print(f"Bot wybrał: {bron[bot]}, a ty: {bron[narzedzie]}")

            if bot == narzedzie:
                print("REMIS!")
            elif (narzedzie == 1 and bot == 3) or (narzedzie == 2 and bot == 1) or (narzedzie == 3 and bot == 2):
                print("WYGRAŁEŚ!")
            else:
                print("PRZEGRAŁEŚ!")


        case 'nie':
            print("Dziękujemy za grę!")
            break
        
        case _:
            print("Podałeś niepoprawną komendę! Użyj: tak, lub nie!")
            

        
            

            
            

