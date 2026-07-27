import random

print("Witaj w symulatorze gry: Kamień, Papier, Nożyce!")


#Słownik
bron = {1: "kamień", 2: "papier", 3: "nożyce"}


#Pobieranie wyboru co do gry użytkownika

def user_choice(wybor):
    while True:
        wybor = input("Czy chcesz zagrać w grę?(tak/nie)").lower().strip()
        if wybor == "tak" or wybor == "nie":
            return wybor
            
        print("Niepoprawna komenda! Spróbuj ponownie")


#Pobieranie narzędzie od użytkownika


def user_item(item):
    while True:
        try:
            item = int(input("Wybierz (1)kamień, (2)papier, (3)nożyce: "))
            if item not in[1,2,3]:
                print("Bład: Wybierz liczbę od 1 do 3!")
                continue
            else:
                return item
        except ValueError:
            print("Bład: Wybierz liczbę od 1 do 3!")
            continue


#Losowanie Liczby Przez Bota

def bot_losowanie():
    bot = random.randint(1,3)
    return bot


#Sprawdzanie wyniku

def wynik(item, bot):
    if bot == item:
        print("REMIS!")
    elif (item == 1 and bot == 3) or (item == 2 and bot == 1) or (item == 3 and bot == 2):
        print("WYGRAŁEŚ!")
    else:
        print("PRZEGRAŁEŚ!")


#Główny Program

while user_choice(wybor=input) == "tak":
    item = user_item(item=input)
    bot = bot_losowanie()
    print(f"Bot wybrał: {bron[bot]}, a ty: {bron[item]}")
    wynik(item, bot)
    

print("Dziękuję za grę!")



