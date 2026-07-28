# DZIAŁANIE PROGRAMÓW ORAZ INSTRUKCJA
## 🚀 Uruchomienie

Wymagany jest **Python 3.11** lub nowszy.

Aby uruchomić wybrany program, otwórz terminal (konsolę) w katalogu projektu i wpisz komendę z nazwą wybranego pliku:

```bash
python filtrowanie_listy.py
python gra_kamien_papier.py
python kalkulator.py
python konwerter.py
python licznik_slow.py
python srednia_ocen.py
python symulator_kosci.py
```


**Filtrowanie listy(filtrowanie_listy.py):**
    **Główne funkcjonalności:**
1. **Tworzenie listy słów:**
   * **Dodawanie (`dodaj`):** Pozwala na wprowadzanie kolejnych elementów do listy.
   * **Edycja (`edytuj`):** Wyświetla numerowaną listę z pierwszą wielką literą i umożliwia zmianę dowolnego wcześniej wprowadzonego elementu (z walidacją poprawności wprowadzonych danych).
   * **Zakończenie wprowadzania (`koniec`):** Przechodzi do kolejnego etapu programu.
2. **Sortowanie listy:**
   * **Rosnąco (`rosnaco`):** Sortuje listę w porządku alfabetycznym.
   * **Malejąco (`malejaco`):** Sortuje listę w odwrotnym porządku alfabetycznym.
3. **Wyświetlanie wyniku:** Program wypisuje posortowaną listę, przy czym każde słowo zaczyna się od wielkiej litery.



**Gra Kamień, Papier, Nożyce (gra_kamien_papier.py):**
    **Główne funkcjonalności:**
1. **Obsługa pętli gry (`user_choice`):** 
   * Pyta użytkownika, czy chce zagrać w grę (`tak`/`nie`).
   * Zapewnia walidację wprowadzonych danych i powtarza zapytanie w przypadku błędnej komendy.
2. **Wybór broni przez gracza (`user_item`):** 
   * Umożliwia graczowi wybór przedmiotu: (1) kamień, (2) papier, (3) nożyce.
   * Obsługuje błędy wprowadzania (np. wpisanie tekstu zamiast liczby lub liczby spoza zakresu 1–3).
3. **Losowanie ruchu komputera (`bot_losowanie`):** 
   * Generuje losowy wybór dla bota za pomocą modułu `random` (zakres 1–3).
4. **Rozstrzyganie wyniku pojedynku (`wynik`):** 
   * Porównuje wybór gracza i bota.
   * Określa wynik rozgrywki: remis, wygrana gracza lub wygrana bota według klasycznych zasad gry.
5. **Wyświetlanie podsumowania:** 
   * Prezentuje wybrane bronie dla obu stron (mapując numery na nazwy: kamień, papier, nożyce) oraz ogłasza wynik.



**Kalkulator (kalkulator.py):**
    **Główne funkcjonalności:**
1. **Wprowadzanie danych:**
   * Pobieranie od użytkownika dwóch liczb (`x` i `y`) z możliwością konwersji na liczby zmiennoprzecinkowe (`float`).
2. **Wybór operacji:**
   * Prezentacja menu z dostępnymi działaniami matematycznymi: (1) Dodawanie, (2) Odejmowanie, (3) Mnożenie, (4) Dzielenie.
3. **Wykonanie obliczeń:**
   * Obliczanie wyniku w zależności od wybranego opcji za pomocą instrukcji warunkowych (`if`/`elif`/`else`).
4. **Zabezpieczenie przed dzieleniem przez zero:**
   * Sprawdzanie warunku `y != 0` przy operacji dzielenia – w przypadku zera program wyświetla stosowny komunikat o błędzie zamiast powodować awarię.
5. **Obsługa błędnych komend:**
   * Wyświetlanie informacji o niepoprawnym wyborze w przypadku wpisania opcji spoza zakresu 1–4.
6. **Wyświetlanie rezultatu:**
   * Wypisanie ostatecznego wyniku działania lub komunikatu o błędzie na ekranie.



**Konwerter jednostek (konwerter.py):**
    **Główne funkcjonalności:**
1. **Wybór jednostek wejściowej i wyjściowej:**
   * Pobieranie jednostki źródłowej (`jednostka`) oraz docelowej (`jednostka1`) spośród: Celsius (`c`), Fahrenheit (`f`), Kelvin (`k`).
   * Formatowanie wprowadzonych znaków (usuwanie spacji, zmiana na małe litery).
2. **Pobieranie i konwersja wartości:**
   * Pobieranie liczby stopni od użytkownika.
   * Zamiana przecinka na kropkę (`replace(',', '.')`) dla ułatwienia wprowadzania ułamków i konwersja do typu `float`.
3. **Walidacja fizyczna (Zero Bezwzględne):**
   * Sprawdzanie, czy wprowadzona temperatura nie jest niższa niż zero bezwzględne (dla Kelwinów $\le 0$, dla Celsjuszy $< -273.16^\circ\text{C}$, dla Fahrenheitów $< -459.69^\circ\text{F}$).
   * Wyświetlenie komunikatu o błędzie w przypadku podania nierealnej temperatury.
4. **Przeliczanie temperatur:**
   * Wykorzystanie zagnieżdżonych konstrukcji `match/case` do obsługi wszystkich konwersji pomiędzy skalami (Celsjusz $\leftrightarrow$ Fahrenheit $\leftrightarrow$ Kelvin).
5. **Prezentacja wyników:**
   * Wyświetlenie informacji o wybranej jednostce bazowej oraz wyliczonej wartości końcowej wraz z odpowiednim symbolem jednostki.



**licznik słów i liter w tekście (licznik_slow.py):**
    **Główne funkcjonalności:**
1. **Pobieranie i wstępne przetwarzanie tekstu:**
   * Pobieranie od użytkownika dowolnego ciągu tekstowego.
   * Usunięcie białych znaków z początku i końca tekstu (`strip()`) oraz konwersja na małe litery (`lower()`).
2. **Analiza tekstu (obliczenia):**
   * **Zliczanie słów (`Liczba_slow`):** Podział tekstu na słowa na podstawie spacji (`split()`) i określenie ich liczby.
   * **Zliczanie znaków/liter (`Liczba_liter`):** Usunięcie wszystkich spacji z tekstu (`replace(" ", "")`) i zliczenie pozostałych znaków.
3. **Wybór trybu wyświetlania:**
   * Pobranie od użytkownika informacji, co ma zostać wyświetlone: słowa (`slowa`) czy litery (`litery`).
   * Normalizacja wprowadzanej komendy (strip i lower).
4. **Prezentacja wybranego wyniku:**
   * Wykorzystanie konstrukcji `match/case` do wypisania na ekranie odpowiednio liczby słów lub liczby liter w zależności od wyboru użytkownika.



**Kalkulator średniej arytmetycznej ocen (srednia_ocen.py):**
    **Główne funkcjonalności:**
**Opis działania programu**
1. **Wprowadzanie ocen:** 
   * Użytkownik wpisuje w pętli kolejne oceny w skali od 1 do 6.

2. **Walidacja danych:** 
   * Program weryfikuje, czy wprowadzona wartość mieści się w dopuszczalnym zakresie (1–6). W przypadku podania błędnej liczby wyświetla stosowny komunikat.

3. **Zakończenie wprowadzania:** 
   * Po podaniu każdej oceny użytkownik decyduje, czy chce zakończyć wprowadzanie danych (poprzez wpisanie odpowiedzi "tak").

4. **Wyświetlenie posortowanej listy:** 
   * Przed wyliczeniem wyniku program sortuje zapisane oceny rosnąco i wyświetla je na ekranie.

5. **Obliczenie średniej:** 
   * Skrypt wylicza i wyświetla średnią arytmetyczną wprowadzonych ocen.

6. **Obsługa braku ocen:** 
   * Jeśli użytkownik zakończy działanie programu bez podania ani jednej poprawnej oceny, aplikacja poinformuje o tym odpowiednim komunikatem zamiast wywoływać błąd.



**Symulator gry w kości (symulator_kosci.py):**
    **Główne funkcjonalności:**
1. **Sterowanie pętlą programu:**
   * Użycie pętli `while` do powtarzania symulacji rzutów tak długo, jak użytkownik odpowiada `tak`.
2. **Symulacja rzutu kośćmi:**
   * Generowanie dwóch losowych wartości z zakresu od 1 do 6 (`rzut1` i `rzut2`) za pomocą modułu `random.randint`.
3. **Prezentacja wyniku:**
   * Wyświetlanie wyników uzyskanych na obu kościach w czytelnym formacie za pomocą f-stringa.
4. **Zakończenie działania:**
   * Przerwanie pętli (`break`) i wyświetlenie podziękowania po wpisaniu przez użytkownika jakiejkolwiek innej odpowiedzi niż `tak`.


**Wszystkie programy zostały napisane w języku Python 3.11 i przetestowane w środowisku Visual Studio Code. Wymagają one zainstalowanego interpretera Pythona oraz standardowej biblioteki `random` do generowania losowych wartości.**