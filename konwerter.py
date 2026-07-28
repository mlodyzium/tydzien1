print("Witaj w konwerterze jednostek! Możesz zamieniać Celsjusze, Fahrenheity i Kelwiny dowolnie jak uważasz!")
jednostka = input("Wybierz jednostkę do zamiany:(c/f/k) ").strip().lower()
jednostka1 = input("Wybierz jednostkę w którą chcesz przekonwertować:(c/f/k) ").strip().lower()
stopnie = input("Podaj ilość stopni do zamiany: ")
stopnie = stopnie.replace(',', '.')
stopnie = float(stopnie)


ABSOLUTE_ZERO_K = 0.0  
ABSOLUTE_ZERO_C = -273.15  
ABSOLUTE_ZERO_F = -459.67

is_below_absolute_zero = (  
    (jednostka == "k" and stopnie < ABSOLUTE_ZERO_K)  
    or (jednostka == "c" and stopnie < ABSOLUTE_ZERO_C)  
    or (jednostka == "f" and stopnie < ABSOLUTE_ZERO_F)  
)  

if is_below_absolute_zero:  
    print("Nie istnieje taka temperatura!")  



if jednostka == "k" and stopnie < 0 or jednostka == "c" and stopnie < -273.16 or jednostka == "f" and stopnie < -459.69:
    print("Nie istnieje taka temperatura!")
else:
    match jednostka:
        case "c":
            print("Wybrano jednostkę Celsjusz!")
            match jednostka1:
                case "k":
                    print(f"Temperatura w Kelwinach wynosi: {stopnie + 273.15}K")
                case "f":
                    print(f"Temperatura w Fahrenheitach wynosi: {(stopnie * 1.8) + 32}F")
        case "f":
            print("Wybrano jednostkę Fahrenheit!")
            match jednostka1:
                case "k":
                    print(f"Temperatura w Kelwinach wynosi: {(stopnie-32)* 0.555 + 273.15}K")
                case "c":
                    print(f"Temperatura w Celsjuszach wynosi: {(stopnie - 32)/1.8}C")
        case "k":
            print("Wybrano jednostkę Kelwin!")
            match jednostka1:
                case "f":
                    print(f"Temperatura w Fahrenheitach wynosi: {(stopnie-273.15)* 1.8 + 32}F")
                case "c":
                    print(f"Temperatura w Celsjuszach wynosi: {stopnie - 273.15}C")






