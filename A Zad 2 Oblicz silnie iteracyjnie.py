def factorial(n):
    """Funkcja licząca silnię iteracyjnie."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


print("Program liczy silnię. Wpisz 'q' aby zakończyć.\n")

while True:
    user_input = input("Podaj liczbę całkowitą (>= 0) lub 'q' aby wyjść: ")

    # możliwość wyjścia z programu
    if user_input.lower() == 'q':
        print("Koniec programu.")
        break

    # próba konwersji na liczbę
    try:
        number = int(user_input)
    except ValueError:
        print("To nie jest prawidłowa liczba całkowita! Spróbuj ponownie.\n")
        continue

    # sprawdzenie liczby ujemnej
    if number < 0:
        print("Silnia nie jest liczona dla liczb ujemnych! Spróbuj ponownie.\n")
        continue

    # obliczenie i wypisanie wyniku
    print(f"Silnia liczby {number} wynosi: {factorial(number)}\n")



