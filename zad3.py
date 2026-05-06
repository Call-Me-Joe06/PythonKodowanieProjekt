### Zad. 3a
#Napisz program, który poprosi użytkownika o podanie wartości kąta w stopniach i zwróci użytkownikowi wynik w radianach, 
# następnie poprosi użytkownika o podanie kąta w radianach i zwróci jego wartość w stopniach. 
#Wyniki obliczeń skontroluj, korzystając z funkcji dostępnych w bibliotece math.

import math
degrees = float(input("Podaj wartość kąta w stopniach: "))
radians = math.radians(degrees)
print(f"Wartość kąta w radianach: {radians}")

radians = float(input("Podaj wartość kąta w radianach: "))
degrees = math.degrees(radians)
print(f"Wartość kąta w stopniach: {degrees}")


### Zad. 3b
#Napisz program, który poprosi użytkownika o podanie wartości promienia koła, kąta środkowego w radianach i długości łuku.
#A następnie program obliczy i zwróci: długośc łuku wycinka, pole wycinka, długość cięciwy i ile długości odcinka mieści się w łuku.

#import math
radius = float(input("Podaj wartość promienia koła  centymetrach: "))
central_angle = float(input("Podaj wartość kąta środkowego w stopniach: "))
central_angle = math.radians(central_angle)
lenght_L = float(input("Podaj długość łuku w centymetrach: "))
print (f"Długość łuku wycinka: {radius * central_angle}")
print (f"Pole wycinka: {radius**2 * central_angle / 2}")
print (f"Długość cięciwy: {2 * radius * math.sin(central_angle / 2)}")
print (f"Ilość odcinków w łuku: {(radius * central_angle) // lenght_L}")