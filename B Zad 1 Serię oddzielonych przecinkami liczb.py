# lista_krotka_bez_przecinkow.py

# Pobranie danych od użytkownika (np. "34 60 55 33 12 98")
wejscie = input("Podaj liczby bez przecinków (oddziel spacją): ")

# Rozdzielenie po SPACJI
lista = wejscie.split()

# Utworzenie krotki
krotka = tuple(lista)

# Wyświetlenie wyniku oddzielonego przecinkami
print(",".join(lista))
print(",".join(krotka))



