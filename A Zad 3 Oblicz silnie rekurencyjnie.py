def factorial(n):
    """Funkcja rekurencyjna licząca silnię."""
    if n == 0 or n == 1:         # Przypadek bazowy
        return 1
    else:
        return n * factorial(n - 1)   # Wywołanie rekurencyjne


print("Program liczy silnię (rekurencyjnie). Wpisz 'q' aby zakończyć.\n")

while True:
    user_input = input("Podaj liczbę całkowitą (>= 0) lub 'q' aby wyjść: ")

    # możliwość wyjścia
    if user_input.lower() == 'q':
        print("Koniec programu.")
        break

    # Próba konwersji na liczbę całkowitą
    try:
        number = int(user_input)
    except ValueError:
        print("To nie jest prawidłowa liczba całkowita! Spróbuj ponownie.\n")
        continue

    # Obsługa liczby ujemnej
    if number < 0:
        print("Silnia nie jest liczona dla liczb ujemnych! Spróbuj ponownie.\n")
        continue

    # Obliczenie silni i wypisanie wyniku
    print(f"Silnia liczby {number} wynosi: {factorial(number)}\n")