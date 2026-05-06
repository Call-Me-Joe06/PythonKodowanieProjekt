import tkinter as tk
from tkinter import messagebox
import random

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku")
        
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.solution = [[0 for _ in range(9)] for _ in range(9)]
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        
        self.setup_difficulty()

    def setup_difficulty(self):
        self.diff_frame = tk.Frame(self.root)
        self.diff_frame.pack(pady=20)
        
        tk.Label(self.diff_frame, text="Choose Difficulty Level:", font=("Calibri", 14)).pack(pady=10)
        
        difficulties = [("Easy", 30), ("Medium", 45), ("Hard", 55)]
        for level, remove_count in difficulties:
            btn = tk.Button(self.diff_frame, text=level, width=15, font=("Calibri", 12),
                            command=lambda r=remove_count: self.start_game(r))
            btn.pack(pady=5)

    def start_game(self, remove_count):
        self.diff_frame.destroy()
        self.generate_full_board()
        self.create_puzzle(remove_count)
        self.create_grid()
        
        # ===========
        # = Buttons =
        # ===========
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Check for errors", bg="#bbdefb", 
                  command=self.toggle_highlight).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Clear markings", 
                  command=self.clear_highlight).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Validate me!", 
                  command=self.check_win).pack(side=tk.LEFT, padx=5)

    # ==============
    # = Generation =
    # ==============
    def is_valid(self, board, r, c, num):
        for i in range(9):
            if board[r][i] == num or board[i][c] == num:
                return False
        sr, sc = 3 * (r // 3), 3 * (c // 3)
        for i in range(sr, sr + 3):
            for j in range(sc, sc + 3):
                if board[i][j] == num:
                    return False
        return True

    def fill_board(self, board):
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)
                    for num in nums:
                        if self.is_valid(board, r, c, num):
                            board[r][c] = num
                            if self.fill_board(board):
                                return True
                            board[r][c] = 0
                    return False
        return True

    def generate_full_board(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.fill_board(self.board)
        self.solution = [row[:] for row in self.board]

    def create_puzzle(self, remove_count):
        count = 0
        while count < remove_count:
            r, c = random.randint(0, 8), random.randint(0, 8)
            if self.board[r][c] != 0:
                self.board[r][c] = 0
                count += 1

    # =======
    # = GUI =
    # =======
    def create_grid(self):
        self.main_frame = tk.Frame(self.root, bg="black", bd=2)
        self.main_frame.pack(padx=20, pady=20)

        for r in range(9):
            for c in range(9):
                p_x = (3 if c % 3 == 0 and c != 0 else 1)
                p_y = (3 if r % 3 == 0 and r != 0 else 1)
                
                is_prefilled = self.board[r][c] != 0
                bg_color = "#f0f0f0" if is_prefilled else "white"
                
                entry = tk.Entry(self.main_frame, width=2, font=("Calibri", 22, "bold"),
                                 justify="center", bd=0, bg=bg_color)
                entry.grid(row=r, column=c, padx=(p_x, 1), pady=(p_y, 1), ipady=8)
                
                if is_prefilled:
                    entry.insert(0, str(self.board[r][c]))
                    entry.config(state="readonly", fg="#333")
                
                self.entries[r][c] = entry

    # ===============
    # = HIGHLIGHTER =
    # ===============
    def toggle_highlight(self):
        """Sprawdza wszystkie wpisane pola i nadaje im kolory."""
        for r in range(9):
            for c in range(9):
                # Pomija pola, które były wypełnione od początku
                if self.board[r][c] == 0:
                    val = self.entries[r][c].get()
                    if val:
                        if val.isdigit() and int(val) == self.solution[r][c]:
                            self.entries[r][c].config(bg="#34ca39") # Zielony
                        else:
                            self.entries[r][c].config(bg="#d53d4c") # Czerwony
                    else:
                        self.entries[r][c].config(bg="white")

    def clear_highlight(self):
        """Przywraca białe tło dla pól edytowalnych."""
        for r in range(9):
            for c in range(9):
                if self.board[r][c] == 0:
                    self.entries[r][c].config(bg="white")

    def check_win(self):
        """Sprawdzenie czy cała plansza jest gotowa."""
        for r in range(9):
            for c in range(9):
                val = self.entries[r][c].get()
                if not val or not val.isdigit() or int(val) != self.solution[r][c]:
                    messagebox.showerror("Error", "Board has incorrectly placed numbers on it or there's still squares to fill")
                    return
        messagebox.showinfo("Congratulations!", "Sudoku beaten!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()