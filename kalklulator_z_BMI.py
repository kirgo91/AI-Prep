def dodawanie():
    a = float(input("Podaj a: "))
    b = float(input("Podaj b: "))
    print(f"Wynik: {a + b}")


def odejmowanie():
    a = float(input("Podaj a: "))
    b = float(input("Podaj b: "))
    print(f"Wynik: {a - b}")


def mnozenie():
    a = float(input("Podaj a: "))
    b = float(input("Podaj b: "))
    print(f"Wynik: {a * b}")


def dzielenie():
    a = float(input("Podaj a: "))
    b = float(input("Podaj b: "))

    if b != 0:
        print(f"Wynik: {a / b}")
    else:
        print("Nie można dzielić przez zero.")


def procent_z_liczby():
    liczba = float(input("Podaj liczbę: "))
    procent = float(input("Podaj procent: "))
    wynik = liczba * procent / 100
    print(f"{procent}% z {liczba} to {wynik}")


def pole_prostokata():
    a = float(input("Podaj długość boku a: "))
    b = float(input("Podaj długość boku b: "))
    pole = a * b
    print(f"Pole prostokąta: {pole}")


def funkcja_liniowa():
    a = float(input("Podaj a: "))
    b = float(input("Podaj b: "))
    x = float(input("Podaj x: "))

    y = a * x + b

    print(f"Dla funkcji y = {a}x + {b}")
    print(f"Dla x = {x}, y = {y}")


def kwadrat_liczby():
    liczba = float(input("Podaj liczbę: "))
    print(f"Kwadrat liczby: {liczba ** 2}")


def pierwiastek():
    liczba = float(input("Podaj liczbę: "))

    if liczba >= 0:
        print(f"Pierwiastek: {liczba ** 0.5}")
    else:
        print("Nie liczymy pierwiastka z liczby ujemnej na tym etapie.")


def bmi():
    masa = float(input("Podaj masę w kg: "))
    wzrost = float(input("Podaj wzrost w metrach, np. 1.80: "))

    if wzrost > 0:
        wynik = masa / (wzrost ** 2)
        print(f"BMI: {wynik}")
    else:
        print("Wzrost musi być większy od zera.")


def parzystosc():
    liczba = int(input("Podaj liczbę całkowitą: "))

    if liczba % 2 == 0:
        print("Liczba parzysta")
    else:
        print("Liczba nieparzysta")


def pokaz_menu():
    print()
    print("KALKULATOR AI PREP")
    print("1. Dodawanie")
    print("2. Odejmowanie")
    print("3. Mnożenie")
    print("4. Dzielenie")
    print("5. Procent z liczby")
    print("6. Pole prostokąta")
    print("7. Funkcja liniowa y = ax + b")
    print("9. Kwadrat liczby")
    print("10. Pierwiastek z liczby")
    print("11. BMI")
    print("12. Sprawdzenie parzystości liczby")
    print("0. Wyjście")


while True:
    pokaz_menu()

    wybor = input("Wybierz opcję: ")

    if wybor == "1":
        dodawanie()
    elif wybor == "2":
        odejmowanie()
    elif wybor == "3":
        mnozenie()
    elif wybor == "4":
        dzielenie()
    elif wybor == "5":
        procent_z_liczby()
    elif wybor == "6":
        pole_prostokata()
    elif wybor == "7":
        funkcja_liniowa()
    elif wybor == "9":
        kwadrat_liczby()
    elif wybor == "10":
        pierwiastek()
    elif wybor == "11":
        bmi()
    elif wybor == "12":
        parzystosc()
    elif wybor == "0":
        print("Koniec programu.")
        break
    else:
        print("Nieznana opcja. Spróbuj ponownie.")