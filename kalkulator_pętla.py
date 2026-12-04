while True:
    print()
    print('Kalkulator AI PREP.')
    print('1. Dodawanie.')
    print('2. Odejmowanie.')
    print('3. Mnożenie.')
    print('4. Dzielenie.')
    print('5. Procent z liczby.')
    print('6. Pole prostokąta.')
    print('7. Funkcja liniowa.')
    print('8. Zakończ.')

    wybór = input('Wybierz opcję: ')

    if wybór == '8':
        print('Do widzenia!')
        break
    elif wybór == '1':
        a = float(input('Podaj pierwszą liczbę: '))
        b = float(input('Podaj drugą liczbę: '))
        wynik = a + b
        print(f'Wynik dodawania: {wynik}')
    elif wybór == '2':
        a = float(input('Podaj pierwszą liczbę: '))
        b = float(input('Podaj drugą liczbę: '))
        wynik = a - b
        print(f'Wynik odejmowania: {wynik}')
    elif wybór == '3':
        a = float(input('Podaj pierwszą liczbę: '))
        b = float(input('Podaj drugą liczbę: '))
        wynik = a * b
        print(f'Wynik mnożenia: {wynik}')
    elif wybór == '4':
        a = float(input('Podaj pierwszą liczbę: '))
        b = float(input('Podaj drugą liczbę: '))
        if b != 0:
            wynik = a / b
            print(f'Wynik dzielenia: {wynik}')
        else:
            print('Błąd: Dzielenie przez zero!')
    elif wybór == '5':
        a = float(input('Podaj liczbę: '))
        b = float(input('Podaj procent (np. 20): '))
        wynik = (a * b) / 100
        print(f'{b}% z {a} to {wynik}')
    elif wybór == '6':
        a = float(input('Podaj długość pierwszego boku: '))
        b = float(input('Podaj długość drugiego boku: '))
        wynik = a * b
        print(f'Pole prostokąta: {wynik}')
    elif wybór == '7':
        a = float(input('Podaj współczynnik kierunkowy (a): '))
        b = float(input('Podaj wyraz wolny (b): '))
        x = float(input('Podaj wartość x: '))
        wynik = a * x + b
        print(f'Wartość funkcji liniowej dla x={x}: {wynik}')
    elif wybór == '8':
        print('Do widzenia!')
        break
    else:
        print('Nieprawidłowy wybór. Spróbuj ponownie.')
    
        