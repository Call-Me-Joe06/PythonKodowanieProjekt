L = [1, 2, 3, 4, 4.5, True, [100,200]] # List of different data types eligible in Python
eL = L[4] # Extracting the element at index 4
L1 = L[1:4] # Extracting elements from index 1 to 3
a = L[-1][-1] # Extracting the last element of the last element in the list - lista zagnieżdżona
L.append(5)
L.pop(3)


#krotka (tuple) - niemutowalna, uporządkowana kolekcja danych
T = (1, 2, 3, 4, 4.5, True, [100,200]) # Tuple of different data types eligible in Python
eT = T[-1]

#tuple is immutable, so we cannot change its elements, unlike lists which are mutable. 
#However, we can access the elements of a tuple just like we do with lists using indexing and slicing


#słownik (dictionary) - nieuporządkowana kolekcja danych w formie par klucz-wartość
D = {'k1': 3, 'k2': [1,2,3], 'k3': 'Tak', 'k4': {1:11, 2:12}} # Dictionary with key-value pairs
D1 = {1: 3, 2: [1,2,3], 3: 'Nie'}
d = D['k2'] # Accessing the value associated with key 'k2'
d1 = D1['k4'][1] # Accessing the value associated with key 'k4' in dictionary D1, which is another dictionary
# and then accessing the value associated with key 1 in that inner dictionary



#zbiór (set) - nieuporządkowana kolekcja unikalnych elementów
S = {3,12,13,3,4,5,5,4,3}
# Sets automatically remove duplicate elements, so the resulting set will only contain unique values.
# In this case, the set S will contain the unique elements {3, 4, 5, 12, 13} after removing duplicates.

#------------------------------------------------------------------------------------------------------------------------------
#1. Test ogólny

#1. Które przypisanie zmiennej w Python jest poprawne:`n = 42` czy `42 = n`? Dlaczego?

n = 42 #n to zmienna, a 42 to wartość, którą przypisujemy

#2. Co oznacza `x = y = 1`? Ile obiektów powstaje i do czego referują `x` i `y`?

x = y = 1 #x i y referują do tego samego obiektu, którym jest liczba 1. Powstaje jeden obiekt, a x i y są dwoma referencjami do tego samego obiektu.

#3. Dla `a, b, c = 1.5, 45, 16` jaka jest wartość b?

b = 45

#4. Co oznacza pojęcie **niezmienny** i które trzy z podstawowych typów danych Pythona są uznawane za niezmienne?

#niezmienny (immutable) oznacza, że po utworzeniu obiektu jego wartość nie może być zmieniona. 
#Trzy podstawowe typy danych Pythona, które są uznawane za niezmienne to: int (liczby całkowite), float (liczby zmiennoprzecinkowe) i str (łańcuchy znaków).

#5. Podaj wynik działania: `d = 1 + 23 + 'ala'`.

d = 1 + 23 + 'ala' #W pythonie nie można dodawać liczb do łańcuchów znaków, więc to wyrażenie spowoduje błąd typu (TypeError).

#6.  Podaj wynik działania: `c = 1 + 2.35 + 3.9873`.

c = 1 + 2.35 + 3.9873 #Wynik działania to 7.3373, ponieważ dodajemy trzy liczby zmiennoprzecinkowe (float) i wynik jest również liczbą zmiennoprzecinkową.

#7. Popraw wyrażenie i podaj wynik działania: `c = 1 + 2.5 + '3'`.

c = 1 + 2.5 + int('3') #Poprawione wyrażenie to `c = 1 + 2.5 + int('3')`, i wynosi 6.25.

#8. Jaki jest wynik działania (replikacja): `x = 3*'tak'`?

#x = 3*'tak' = 'taktaktak'

#10. Jaki jestwynik działania (konkatenacja - łączenie): `c = 'hello' + 'world' + '!'`?

c = 'hello' + 'world' + '!' = 'helloworld!'

#11. Jaki jest wynik działania: `int(True) + bool(0) + float(False)
 
int(True) + bool(0) + float(False) = 1 + 0 + 0.0 = 1.0

#12. Jaki jest wynik działania: `-2**2`?

-2**2 = -4 #potęgowanie ma wyższy priorytet niż negacja, więc najpierw obliczamy 2**2, co daje 4, a następnie negujemy wynik, co daje -4.


#-----------------------------------------------------------------------------------------------------------------------------------------------------------



