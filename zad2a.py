#Zad. 2a:
#Napisz program, który poprosi użytkownika o podanie dwóch wartości liczbowych i przypisze je do zmiennych `a` i `b`.
#Następnie program obliczy dla tych wartości: dodawanie, odejmowanie, mnożenie, dzielenie, potęgowanie, dzielenie całkowite (z zaokrągleniem w dół) oraz resztę z dzielenia.
#Program powinien zwracać wyniki wraz z opisem, np.: „Dodawanie: wynik”, „Odejmowanie: wynik” itd.

a = float(input("Podaj pierwszą wartość liczbową: "))
b = float(input("Podaj drugą wartość liczbową: "))
print(F'Wynik dodawania: {a + b}')
print(F'Wynik odejmowania: {a - b}')
print(F'Wynik mnożenia: {a * b}')
print(F'Wynik dzielenia: {a / b}')
print(F'Wynik potęgowania: {a ** b}')
print(F'Wynik dzielenia całkowitego: {a // b}')
print(F'Wynik reszty z dzielenia: {a % b}')