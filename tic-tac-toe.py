class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None
    
    def display_board(self):
        print("\n   1   2   3")
        for i in range(3):
            print(f"{i+1}  {self.board[i][0]} | {self.board[i][1]} | {self.board[i][2]} ")
            if i < 2:
                print("  -----------")
    
    def display_instructions(self):
        print("\n=== Tic-Tac-Toe ===")
        print("Players take turns placing X and O")
        print("Enter row and column (1-3) to make your move")
        print("Example: Enter '1 2' to place in row 1, column 2")
    
    def make_move(self, row, col):
        if self.game_over:
            return False, "Game is over!"
        
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False, "Position out of bounds!"
        
        if self.board[row][col] != ' ':
            return False, "Position already taken!"
        
        self.board[row][col] = self.current_player
        
        if self.check_winner():
            self.game_over = True
            self.winner = self.current_player
            return True, f"Player {self.current_player} wins!"
        
        if self.is_board_full():
            self.game_over = True
            return True, "It's a tie!"
        
        # Switch players
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        return True, f"Move successful! Player {self.current_player}'s turn"
    
    def check_winner(self):
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] == self.current_player:
                return True
        
        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] == self.current_player:
                return True
        
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] == self.current_player:
            return True
        
        if self.board[0][2] == self.board[1][1] == self.board[2][0] == self.current_player:
            return True
        
        return False
    
    def is_board_full(self):
        for row in self.board:
            if ' ' in row:
                return False
        return True
    
    def reset_game(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None

def tic_tac_toe_game():
    game = TicTacToe()
    games_played = 0
    wins = {'X': 0, 'O': 0, 'Tie': 0}
    
    while True:
        if games_played == 0:
            game.display_instructions()
        
        game.display_board()
        
        if game.game_over:
            if game.winner:
                print(f"\n🎉 Player {game.winner} wins!")
                wins[game.winner] += 1
            else:
                print(f"\n🤝 It's a tie!")
                wins['Tie'] += 1
            
            games_played += 1
            
            print(f"\nGame Statistics:")
            print(f"Games Played: {games_played}")
            print(f"Player X Wins: {wins['X']}")
            print(f"Player O Wins: {wins['O']}")
            print(f"Ties: {wins['Tie']}")
            
            play_again = input("\nPlay again? (y/n): ").lower()
            if play_again.startswith('y'):
                game.reset_game()
                continue
            else:
                print("Thanks for playing!")
                break
        
        print(f"\nPlayer {game.current_player}'s turn")
        
        try:
            move = input("Enter row and column (e.g., '1 2') or 'q' to quit: ").strip()
            
            if move.lower() == 'q':
                print("Game quit!")
                break
            
            row, col = map(int, move.split())
            row -= 1  # Convert to 0-indexed
            col -= 1
            
            success, message = game.make_move(row, col)
            print(message)
        
        except ValueError:
            print("Invalid input! Enter row and column separated by space (e.g., '1 2')")
        except Exception as e:
            print(f"Error: {e}")
# Add this at the very end of your file
if __name__ == "__main__":
    tic_tac_toe_game()