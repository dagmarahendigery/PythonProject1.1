print("Sprawdzanie liczb pierwszych. Wpisz 'q', aby zakończyć.\n")
#liczby pierwsze  2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97 itd. (ciąg.
while True:
    user_input = input("Podaj liczbę lub 'q' aby wyjść: ")

    # możliwość wyjścia
    if user_input.lower() == "q":
        print("Koniec programu.")
        break

    # próba zamiany na liczbę
    try:
        number = int(user_input)
    except ValueError:
        print("To nie jest prawidłowa liczba! Spróbuj ponownie.\n")
        continue

    # liczby <2 nie są pierwsze
    if number < 2:
        print("To nie jest liczba pierwsza.\n")
        continue

    # sprawdzanie pierwszości
    is_prime = True
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print("To jest liczba pierwsza.\n")
    else:
        print("To nie jest liczba pierwsza.\n")