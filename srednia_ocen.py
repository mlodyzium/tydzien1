print("Kalkulator średniej ocen")
print("Aby zakończyć program wpisz tak/nie")

oceny = []
koniec = str 
while koniec != "tak":
    ocena = int(input("Podaj ocenę(od 1 do 6): "))

    if ocena >= 1 and ocena <= 6:
        oceny.append(ocena)
    else:
        print("Podałeś nie poprawną liczbę")
    koniec = str(input("Czy chcesz zakończyć program? (tak/nie): "))

oceny.sort()
print("Oceny:", oceny)
if oceny == []:
    print("Nie podano żadnych ocen.")
else:
    print("Średnia ocen wynosi: ", sum(oceny)/len(oceny))
