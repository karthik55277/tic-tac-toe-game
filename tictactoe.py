"""
Tic Tac Toe Game
A command-line implementation of the classic Tic Tac Toe game.
Play against the computer AI or another player.
"""

import random
from typing import List, Tuple


class TicTacToe:
    def __init__(self):
        """Initialize the game board and game state."""
        self.board = [' ' for _ in range(9)]  # 3x3 board
        self.human = 'X'
        self.computer = 'O'
        self.current_player = 'X'

    def print_board(self) -> None:
        """Display the current state of the board."""
        print("\n")
        print(f" {self.board[0]} | {self.board[1]} | {self.board[2]} ")
        print("-----------")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
        print("-----------")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} ")
        print("\n")

    def print_positions(self) -> None:
        """Display available positions for reference."""
        print("Position numbers:")
        print(" 0 | 1 | 2 ")
        print("-----------")
        print(" 3 | 4 | 5 ")
        print("-----------")
        print(" 6 | 7 | 8 ")
        print("\n")

    def is_winner(self, player: str) -> bool:
        """Check if the given player has won."""
        # All possible winning combinations
        winning_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]               # Diagonals
        ]

        for combo in winning_combos:
            if all(self.board[i] == player for i in combo):
                return True
        return False

    def is_board_full(self) -> bool:
        """Check if the board is completely filled."""
        return ' ' not in self.board

    def get_available_moves(self) -> List[int]:
        """Return list of available positions."""
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def minimax(self, depth: int, is_maximizing: bool) -> int:
        """
        Minimax algorithm for AI decision making.
        Returns the score of the board state.
        """
        if self.is_winner(self.computer):
            return 10 - depth
        if self.is_winner(self.human):
            return depth - 10
        if self.is_board_full():
            return 0

        if is_maximizing:
            best_score = -float('inf')
            for move in self.get_available_moves():
                self.board[move] = self.computer
                score = self.minimax(depth + 1, False)
                self.board[move] = ' '
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for move in self.get_available_moves():
                self.board[move] = self.human
                score = self.minimax(depth + 1, True)
                self.board[move] = ' '
                best_score = min(score, best_score)
            return best_score

    def get_best_move(self) -> int:
        """Use minimax to find the best move for the computer."""
        best_score = -float('inf')
        best_move = None

        for move in self.get_available_moves():
            self.board[move] = self.computer
            score = self.minimax(0, False)
            self.board[move] = ' '

            if score > best_score:
                best_score = score
                best_move = move

        return best_move if best_move is not None else random.choice(self.get_available_moves())

    def human_move(self) -> bool:
        """Get and validate the human player's move."""
        while True:
            try:
                position = int(input("Enter your move (0-8): "))
                if position < 0 or position > 8:
                    print("Invalid position! Please enter a number between 0 and 8.")
                    continue
                if self.board[position] != ' ':
                    print("That position is already taken!")
                    continue
                self.board[position] = self.human
                return True
            except ValueError:
                print("Invalid input! Please enter a number between 0 and 8.")

    def computer_move(self) -> None:
        """Execute the computer's move."""
        move = self.get_best_move()
        self.board[move] = self.computer
        print(f"Computer chose position {move}")

    def play(self) -> None:
        """Main game loop."""
        print("=" * 40)
        print("Welcome to Tic Tac Toe!")
        print("=" * 40)
        self.print_positions()

        while True:
            self.print_board()

            # Check if human won
            if self.is_winner(self.human):
                print("🎉 You win! Congratulations!")
                break

            # Check if computer won
            if self.is_winner(self.computer):
                print("😢 Computer wins! Better luck next time!")
                break

            # Check if board is full
            if self.is_board_full():
                print("🤝 It's a tie!")
                break

            # Human move
            if self.current_player == self.human:
                print("Your turn (X):")
                self.human_move()
                self.current_player = self.computer
            else:
                # Computer move
                print("Computer's turn (O):")
                self.computer_move()
                self.current_player = self.human

        self.print_board()
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again in ['yes', 'y']:
            self.__init__()
            self.play()
        else:
            print("Thanks for playing! Goodbye!")


def main():
    """Entry point for the game."""
    game = TicTacToe()
    game.play()


if __name__ == "__main__":
    main()
