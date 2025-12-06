print("Sprawdzanie palindromów. Wpisz 'q', aby zakończyć.\n")

while True:
    word = input("Podaj słowo lub 'q' aby wyjść: ")

    # możliwość zakończenia działania
    if word.lower() == "q":
        print("Koniec programu.")
        break

    # usuwamy spacje i zamieniamy na małe litery, aby sprawdzanie było dokładniejsze
    cleaned = word.replace(" ", "").lower()

    # sprawdzenie palindromu
    if cleaned == cleaned[::-1]:     # porównanie z odwróconym słowem
        print("To jest palindrom.\n")
    else:
        print("To nie jest palindrom.\n")

