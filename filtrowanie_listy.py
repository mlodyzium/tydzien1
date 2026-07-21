print("Witaj w filtrowaniu i sortowaniu listy słów!")
lista = []
while True:
    uzupelnij = input("Co chcesz zrobić z listą dodać nowy element, edytować element czy zakończyć tworzenie listy? (dodaj/edytuj/koniec)").strip().lower()
    match uzupelnij:
        case 'dodaj':
            lista.append(input("Dodaj element listy:"))
        case 'edytuj':
            if lista == []:
                print("Lista jest pusta!")
                continue

            for index, item in enumerate(lista):
                print(f"{index + 1}-{item.capitalize()}")
            
            numer = input("Podaj który element listy chcesz edytować: ")
           
            if not numer.isdigit():
                print("Podany numer nie jest cyfrą!")
                continue
            numer_liczba = int(numer)

            if numer_liczba <= 0 or numer_liczba > len(lista):
                print("Błedny numer, brak pozycji na liście!")
                continue
            else:
                numer_liczba = numer_liczba - 1
                nowa_rzecz = input("Podaj nowy element listy: ")
                lista[numer_liczba] = nowa_rzecz
        case 'koniec':
            break
        case _:
            print("Wybrałeś niepoprawną komendę, użyj 'dodaj', 'edytuj', 'koniec'!")
        
if lista == []:
    print("Lista jest pusta!")
else:
    wybor = input("Jak chcesz posortować listę(rosnaco/malejaco/)?").strip().lower()
    match wybor:
        case 'rosnaco':
            lista.sort()
            print( "Lista posortowana rosnąco:")
        case 'malejaco':
            lista.sort(reverse=True)
            print("Lista posortowana malejąco:")
        case _:
            print("Wybrałeś nie poprawną komendę. Użyj 'rosnąco' lub 'malejaco'!")
            
    for index, item in enumerate(lista):
        print(f"{index + 1}-{item.capitalize()}")
