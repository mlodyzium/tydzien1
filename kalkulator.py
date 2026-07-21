print("Kalkulator")

x = float(input("Podaj 1 liczbę: "))
y = float(input("Podaj 2 liczbę: "))

print("Wybierz działanie:")
print("1. Dodawanie")
print("2. Odejmowanie")
print("3. Mnożenie")
print("4. Dzielenie")

dzialanie = input("Wybierz działanie (1/2/3/4): ")

if dzialanie == '1':
    wynik = x + y
elif dzialanie == '2':
    wynik = x - y
elif dzialanie == '3':
    wynik = x * y
elif dzialanie == '4':
    if y != 0:
        wynik = x / y
    else:
        wynik = "Nie można dzielić przez zero!"
else:
    wynik = "Niepoprawny wybór działania!"
print("Wynik:" , wynik)
