print("Licznik słów i liter")
tekst = str(input("Wprowadź tekst, by policzyć słowa, bądź litery: "))
tekst = tekst.strip()
tekst = tekst.lower()
liczba_slow = len(tekst.split())
liczba_liter = len(tekst.replace(" ", ""))

uzytkownik = str(input("Co chcesz policzyć? (slowa/litery): "))
uzytkownik = uzytkownik.strip()
uzytkownik = uzytkownik.lower()

match uzytkownik:
    case "slowa":
        print("Liczba słów:", liczba_slow)
    case "litery":
        print("Liczba liter:", liczba_liter)
