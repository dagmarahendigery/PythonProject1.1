def factorial(n):
    # przypadek bazowy
    if n == 0 or n == 1:
        return 1
    # wywołanie rekurencyjne
    return n * factorial(n - 1)


print("Program liczący silnię rekurencyjnie. Wpisz 'q', aby wyjść.\n")

while True:
    user_input = input("Podaj liczbę lub 'q' aby zakończyć: ")

    # wyjście z programu
    if user_input.lower() == "q":
        print("Koniec programu.")
        break

    # próba konwersji na liczbę całkowitą
    try:
        number = int(user_input)
    except ValueError:
        print("To nie jest prawidłowa liczba! Spróbuj ponownie.\n")
        continue

    # silnia dla liczb ujemnych nie istnieje
    if number < 0:
        print("Silnia nie jest liczona dla liczb ujemnych.\n")
        continue

    # obliczenie silni
    result = factorial(number)

    # wyświetlenie wyniku
    print(f"Silnia liczby {number} wynosi: {result}\n")
