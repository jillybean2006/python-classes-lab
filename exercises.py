class Game:
    def __init__(self):
        
        self.turn = 'X' 
        self.tie = False
        self.winner = None

    
        self.board = [
            [' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', ' ']
        ]


    def print_welcome(self):
        print("Welcome to Tic-Tac-Toe!")
        print("Player X goes first. Enter moves as A1, B2, C3, etc.")


   
     def print_board(self):
        print(" A B C")
        for i, row in enumerate(self.board, start=1):
            print(f"{i} " + "|".join(row))
            if i < 3:
                print(" -----")


    
     def parse_move(self, move):
        move = move.strip().upper()

        if len(move) != 2:
            return None

        col_letter = move[0]
        row_number = move[1]



     cols = { 'A': 0, 'B': 1, 'C': 2}
        rows = { '1': 0, '2': 1, '3': 2}

        if col_letter not in cols or row_number not in rows:
            return None

       
        return rows[row_number], cols[col_letter]




    def get_move(self):
        while True:
            move = input("Enter your move (e.g., A1, B2, C3): ")
            coords = self.parse_move(move)

            if coords is None:
                print("invalid move format. please enter a letter (A-C) followed by a number (1-3).")
                continue


     row, col = coords

            if self.board[row][col] != ' ':
                print
                ("that cell is already occupied. please choose another move.")
                continue

            return row, col


     def place_move(self, row, col):
        self.board[row][col] = self.turn

    
    def switch_turn(self):
     self.turn = 'O' if self.turn == 'X' else 'X'



     def check_for_winner(self):
        b = self.board

        
        for row in b:
            if row[0] != ' ' and row[0] == row[1] == row[2]:
                self.winner = row[0]
                return

       
        for c in range(3):
            if b[0][c] != ' ' and b[0][c] == b[1][c] == b[2][c]:
                self.winner = b[0][c]
                return

        
        if b[0][0] != ' ' and b[0][0] == b[1][1] == b[2][2]:
            self.winner = b[0][0]
            return

        if b[0][2] != ' ' and b[0][2] == b[1][1] == b[2][0]:
            self.winner = b[0][2]
            return

    
    def check_for_tie(self):
        if self.winner is None:
            for row in self.board:
                if ' ' in row:
                    return
            self.tie = True

    
    def play(self):
        self.print_welcome()

        while self.winner is None and not self.tie:
            print(f"\nIt's player {self.turn}'s turn!")
            self.print_board()

            row, col = self.get_move()
            self.place_move(row, col)

            self.check_for_winner()
            self.check_for_tie()

            if self.winner is None and not self.tie:
                self.switch_turn()

       
        self.print_board()

        if self.winner:
            print(f"\n Player {self.winner} wins!")
        else:
            print("\n It's a tie!")



game = Game()
game.play()
