# liczby_podzielne_7_nie_5.py

# Lista do przechowywania wyników
wynik = []

# Sprawdzanie liczb w przedziale 2000–3000
for liczba in range(2000, 3001):
    if liczba % 7 == 0 and liczba % 5 != 0:
        wynik.append(str(liczba))  # dodajemy jako tekst

# Wyświetlenie wszystkich liczb w jednej linii, oddzielonych przecinkami
print(",".join(wynik))

