############# Third version


class GameTTT:
    def __init__(self):
        self.size = 4  #Board size (4x4)
        self.board = [[None for _ in range(self.size)] for _ in range(self.size)]  #board 4x4
        self.gamePlayer = 'X'  #First player X

    def printGameBoard(self):
        for rowIndex, row in enumerate(self.board): #loop through each row with its index
            rowDisplay = []
            for colIndex, cell in enumerate(row): #loop through each cell with its index
                if cell in ['X', 'O']:
                    rowDisplay.append(cell) #If the cell has 'X' or 'O', it is displayed
                else:
                    # Calculate cell number based on position
                    rowDisplay.append(str(rowIndex * self.size + colIndex + 1))
            print(" | ".join(rowDisplay)) #Merge cells with " | "
        print()  # print an empty line

    # Make a move
    def gamePlay(self, cell):
        row, col = divmod(cell - 1, self.size)
        if self.board[row][col] is not None:
            print("Cell occupied! Try another position.")
            return False
        self.board[row][col] = self.gamePlayer
        return True

    # Check if the current player has won
    def checkGameWinner(self):
        for row in self.board:
            if row.count(self.gamePlayer) == self.size: #for each row
                return True
        for col in range(self.size):
            if [self.board[row][col] for row in range(self.size)].count(self.gamePlayer) == self.size: #for each column
                return True
        if [self.board[i][i] for i in range(self.size)].count(self.gamePlayer) == self.size: #check diagonally
            return True
        if [self.board[i][self.size - 1 - i] for i in range(self.size)].count(self.gamePlayer) == self.size: #check antidiagonally
            return True
        return False

    # Check if the board is full (tie)
    def isDraw(self):
        for row in self.board:
            for cell in row:
                if cell is None:
                    return False
        return True

    # Change turn to the next player
    def switchGamePlayer(self):
        self.gamePlayer = 'O' if self.gamePlayer == 'X' else 'X'

    # Main method to start the game
    def startGame(self):
        print("Welcome to 4x4 Tic Tac Toe!")
        self.printGameBoard()

        while True:
            print(f"Player {self.gamePlayer}'s turn. Enter a cell number (1-16):")
            try:
                cell = int(input())
                if cell < 1 or cell > self.size * self.size:
                    print(f"Invalid entry. Please enter a number between 1 and 16.")
                    continue
            except ValueError:
                print("Invalid entry. Make sure to enter a number.")
                continue

            if self.gamePlay(cell):
                self.printGameBoard()

                if self.checkGameWinner():
                    print(f"Player {self.gamePlayer} wins!!")
                    break

                if self.isDraw():
                    print("It's a draw!")
                    break

                self.switchGamePlayer()

        print("End of the game. Thank you!")
        self.printGameBoard()

# Execute the game
if __name__ == "__main__":
    game = GameTTT()
    #game.printGameBoard()
    game.startGame()



############# Second version


# class GameTTT:
#     def __init__(self):
#         # 3x3 board initialized with empty cells
#         self.board = [[None for _ in range(3)] for _ in range(3)]  #board with None values
#         self.gamePlayer = 'X'  # First player X

#     # print the board
#     def printGameBoard(self):
#         for rowIndex, row in enumerate(self.board): #loop through each row with its index
#             rowDisplay = []
#             for colIndex, cell in enumerate(row): #loop through each cell with its index
#                 if cell in ['X', 'O']:
#                     rowDisplay.append(cell) #If the cell has 'X' or 'O', it is displayed
#                 else:
#                     # Calculate cell number based on position
#                     rowDisplay.append(str(rowIndex * 3 + colIndex + 1))
#             print(" | ".join(rowDisplay)) #Merge cells with " | "
#         print()  # print an empty line

#     # Make a move
#     def gamePlay(self, cell):
#         row, col = divmod(cell - 1, 3)
#         if self.board[row][col] is not None:
#             print("Cell occupied! Try another position.")
#             return False
#         self.board[row][col] = self.gamePlayer
#         return True

#     # Check if the current player has won
#     def checkGameWinner(self):
#         # Check rows, columns and diagonals
#         for row in self.board:
#             if row.count(self.gamePlayer) == 3: #for each row
#                 return True
#         for col in range(3):
#             if [self.board[row][col] for row in range(3)].count(self.gamePlayer) == 3: #for each column
#                 return True
#         if [self.board[i][i] for i in range(3)].count(self.gamePlayer) == 3: #check diagonally
#             return True
#         if [self.board[i][2 - i] for i in range(3)].count(self.gamePlayer) == 3: #check antidiagonally
#             return True
#         return False

#     # Check if the board is full (tie)
#     def isDraw(self):
#         for row in self.board:
#             for cell in row:
#                 if cell is None:
#                     return False
#         return True

#     # Change turn to the next player
#     def switchGamePlayer(self):
#         self.gamePlayer = 'O' if self.gamePlayer == 'X' else 'X'

#     # Main method to start the game
#     def startGame(self):
#         print("Welcome to Tic Tac Toe!")
#         self.printGameBoard()

#         while True:
#             print(f"Player {self.gamePlayer}'s turn. Enter a cell number (1-9):")
#             try:
#                 cell = int(input())
#                 if cell < 1 or cell > 9:
#                     print("Invalid entry. Please enter a number between 1 and 9.")
#                     continue
#             except ValueError:
#                 print("Invalid entry. Make sure to enter a number.")
#                 continue

#             if self.gamePlay(cell):
#                 self.printGameBoard()

#                 if self.checkGameWinner():
#                     print(f"Player {self.gamePlayer} wins!!")
#                     break

#                 if self.isDraw():
#                     print("It's a draw!")
#                     break

#                 self.switchGamePlayer()

#         print("End of the game. Thank you!")

# # Execute the game
# if __name__ == "__main__":
#     game = GameTTT()
#     #game.printGameBoard()
#     game.startGame()




############# first version


# class GameTTT:
#     def __init__(self):
#         # 3x3 board initialized with empty cells
#         self.board = [['-' for _ in range(3)] for _ in range(3)]  #board of 4x4 with 0 values
#         self.gamePlayer = 'X'  # First player X

#     # print the board
#     def printGameBoard(self):
#         for row in self.board: # for each row in the board
#             print(" ".join(row)) 

#     # Make a move
#     def gamePlay(self, row, col):
#         if row < 0 or row >= 3 or col < 0 or col >= 3: #check validation
#             print("Invalid move. Out of range!")
#             return False
#         if self.board[row][col] != '-': 
#             print("Cell occupied! Try another position.")
#             return False
#         self.board[row][col] = self.gamePlayer
#         return True

#     # Check if the current player has won
#     def checkGameWinner(self):
#         # Check rows, columns and diagonals
#         for row in self.board: 
#             if row.count(self.gamePlayer) == 3: #for each row
#                 return True
#         for col in range(3): 
#             if [self.board[row][col] for row in range(3)].count(self.gamePlayer) == 3: #for each column
#                 return True
#         if [self.board[i][i] for i in range(3)].count(self.gamePlayer) == 3: #check diagonally
#             return True
#         if [self.board[i][2 - i] for i in range(3)].count(self.gamePlayer) == 3:#check antidiagonally
#             return True
#         return False

#     # Check if the board is full (tie)
#     def isDraw(self):
#         for row in self.board:
#             if '-' in row: #check for any empty cell
#                 return False
#         return True

#     # Change turn to the next player
#     def switchGamePlayer(self):
#         self.gamePlayer = 'O' if self.gamePlayer == 'X' else 'X'

#     # Main method to start the game
#     def startGame(self):
#         print("Welcome to Tic Tac Toe!")
#         self.printGameBoard()

#         while True:
#             print(f"Player's turn {self.gamePlayer}. Enter row and column (0-2):")
#             try:
#                 row, col = map(int, input().split())
#             except ValueError:
#                 print("Invalid entry. Make sure to enter two numbers separated by a space")
#                 continue

#             if self.gamePlay(row, col):
#                 self.printGameBoard()

#                 if self.checkGameWinner():
#                     print(f"Player {self.gamePlayer} wins!!")
#                     break

#                 if self.isDraw():
#                     print("It's a draw!")
#                     break

#                 self.switchGamePlayer()

#         print("end of the game. Thank you!")

# # Execute the game
# if __name__ == "__main__":
#     game = GameTTT()
#     #game.printGameBoard()
#     game.startGame()



