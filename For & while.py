print("Witaj w Sudoku - Python Edition!")
#koordynaty dla liczb 1-4 w gridzie 4x4
cords_1 = []
cords_2 = []
cords_3 = []
cords_4 = []
#randomgen do losowanie pre-egzystujących liczb w gridzie zależący od poziomu trudności
#Łatwy - 5, Średni - 4, Trudny - 3
import random
difficulty = input("Wybierz poziom trudności (Łatwy, Średni, Trudny): ")
if difficulty == "Łatwy":
    pre_filled = 5
elif difficulty == "Średni":
    pre_filled = 4
elif difficulty == "Trudny":
    pre_filled = 3
else:    
    print("Nieprawidłowy poziom trudności, skoro nie potrafisz wpisać poprawnie, to Łatwy będzie dla ciebie odpowiedni.")
    pre_filled = 5
#generowanie pre-egzystujących liczb w gridzie z uwzględnieniem ominięcia nierozwiązywalnych układów sudoku
#tura 1 + sprawdzanie czy liczba nie powtarza się w tym samym wierszu, kolumnie lub kwadracie 2x2
while len(cords_1) + len(cords_2) + len(cords_3) + len(cords_4) < pre_filled:
    num = random.randint(1, 4)
    x = random.randint(0, 3)
    y = random.randint(0, 3)
    if num == 1 and (x, y) not in cords_1 and (x, y) not in cords_2 and (x, y) not in cords_3 and (x, y) not in cords_4:
        if all((x, j) not in cords_1 for j in range(4)) and all((i, y) not in cords_1 for i in range(4)) and all((i, j) not in cords_1 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
            cords_1.append((x, y))
    elif num == 2 and (x, y) not in cords_1 and (x, y) not in cords_2 and (x, y) not in cords_3 and (x, y) not in cords_4:
        if all((x, j) not in cords_2 for j in range(4)) and all((i, y) not in cords_2 for i in range(4)) and all((i, j) not in cords_2 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
            cords_2.append((x, y))
    elif num == 3 and (x, y) not in cords_1 and (x, y) not in cords_2 and (x, y) not in cords_3 and (x, y) not in cords_4:
        if all((x, j) not in cords_3 for j in range(4)) and all((i, y) not in cords_3 for i in range(4)) and all((i, j) not in cords_3 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
            cords_3.append((x, y))
    elif num == 4 and (x, y) not in cords_1 and (x, y) not in cords_2 and (x, y) not in cords_3 and (x, y) not in cords_4:
        if all((x, j) not in cords_4 for j in range(4)) and all((i, y) not in cords_4 for i in range(4)) and all((i, j) not in cords_4 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
            cords_4.append((x, y))
#printowanie planszy startowej z pre-egzystującymi liczbami
def print_board():
    print("\nPlansza startowa:")
    for i in range(4):
        row = ""
        for j in range(4):
            if (i, j) in cords_1:
                row += "1 "
            elif (i, j) in cords_2:
                row += "2 "
            elif (i, j) in cords_3:
                row += "3 "
            elif (i, j) in cords_4:
                row += "4 "
            else:
                row += ". "
        print(row.strip())
print_board()
    
#uzupełnianie planszy przez użytkownika
print("Którą liczbę chcesz umieścić? (1-4, lub 'q' aby zakończyć):")
while True:
    num = input("Liczba: ")
    if num == 'q':
        print("Dziękujemy za grę!")
        break
    if num not in ['1', '2', '3', '4']:
        print("Nieprawidłowa liczba, spróbuj ponownie.")
        continue
    x = int(input("Wiersz (0-3): "))
    y = int(input("Kolumna (0-3): "))
    if (x, y) in cords_1 or (x, y) in cords_2 or (x, y) in cords_3 or (x, y) in cords_4:
        print("To pole jest już zajęte, spróbuj ponownie.")
        continue
    if num == '1' and all((x, j) not in cords_1 for j in range(4)) and all((i, y) not in cords_1 for i in range(4)) and all((i, j) not in cords_1 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
        cords_1.append((x, y))
    elif num == '2' and all((x, j) not in cords_2 for j in range(4)) and all((i, y) not in cords_2 for i in range(4)) and all((i, j) not in cords_2 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
        cords_2.append((x, y))
    elif num == '3' and all((x, j) not in cords_3 for j in range(4)) and all((i, y) not in cords_3 for i in range(4)) and all((i, j) not in cords_3 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
        cords_3.append((x, y))
    elif num == '4' and all((x, j) not in cords_4 for j in range(4)) and all((i, y) not in cords_4 for i in range(4)) and all((i, j) not in cords_4 for i in range(x//2*2, x//2*2+2) for j in range(y//2*2, y//2*2+2)):
        cords_4.append((x, y))
        print_board()