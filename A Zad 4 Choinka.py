height = 8

for i in range(height):
    stars = 2 * i + 1                 # liczba gwiazdek
    spaces = height - i - 1           # spacje z lewej, żeby wyśrodkować
    print(" " * spaces + "*" * stars)