"""
Tic Tac Toe Game with GUI
A graphical implementation of Tic Tac Toe using tkinter.
Play against the computer AI with the Minimax algorithm.
"""

import tkinter as tk
from tkinter import messagebox
import random
from typing import List


class TicTacToeGUI:
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Game state
        self.board = [' ' for _ in range(9)]
        self.human = 'X'
        self.computer = 'O'
        self.current_player = 'X'
        self.game_over = False
        
        # GUI Elements
        self.buttons = []
        self.status_label = tk.Label(root, text="Your turn (X)", font=("Arial", 14, "bold"))
        self.status_label.pack(pady=10)
        
        # Create game board
        self.board_frame = tk.Frame(root, bg="gray")
        self.board_frame.pack(pady=10)
        
        for i in range(9):
            btn = tk.Button(
                self.board_frame,
                text="",
                font=("Arial", 20, "bold"),
                width=5,
                height=2,
                command=lambda pos=i: self.human_move(pos)
            )
            btn.grid(row=i // 3, column=i % 3, padx=2, pady=2)
            self.buttons.append(btn)
        
        # Control buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        
        self.new_game_btn = tk.Button(
            button_frame,
            text="New Game",
            font=("Arial", 12),
            command=self.new_game,
            width=15
        )
        self.new_game_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = tk.Button(
            button_frame,
            text="Reset",
            font=("Arial", 12),
            command=self.reset_game,
            width=15
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Score display
        self.score_label = tk.Label(
            root,
            text="Player (X): 0 | Computer (O): 0 | Ties: 0",
            font=("Arial", 11)
        )
        self.score_label.pack(pady=10)
        
        # Score tracking
        self.player_wins = 0
        self.computer_wins = 0
        self.ties = 0

    def is_winner(self, player: str) -> bool:
        """Check if the given player has won."""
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
        """Minimax algorithm for AI decision making."""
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

    def human_move(self, position: int) -> None:
        """Handle human player's move."""
        if self.game_over:
            messagebox.showinfo("Game Over", "Game is over! Click 'New Game' to play again.")
            return
        
        if self.board[position] != ' ':
            messagebox.showwarning("Invalid Move", "That position is already taken!")
            return
        
        # Human move
        self.board[position] = self.human
        self.buttons[position].config(text='X', fg='blue', state='disabled')
        
        # Check win/tie
        if self.is_winner(self.human):
            self.end_game("You win! 🎉")
            self.player_wins += 1
            return
        
        if self.is_board_full():
            self.end_game("It's a tie! 🤝")
            self.ties += 1
            return
        
        # Computer move
        self.status_label.config(text="Computer's turn...")
        self.root.after(500, self.computer_move)

    def computer_move(self) -> None:
        """Execute computer's move."""
        if self.game_over:
            return
        
        move = self.get_best_move()
        self.board[move] = self.computer
        self.buttons[move].config(text='O', fg='red', state='disabled')
        
        # Check win/tie
        if self.is_winner(self.computer):
            self.end_game("Computer wins! 😢")
            self.computer_wins += 1
            return
        
        if self.is_board_full():
            self.end_game("It's a tie! 🤝")
            self.ties += 1
            return
        
        self.status_label.config(text="Your turn (X)")

    def end_game(self, message: str) -> None:
        """Handle end of game."""
        self.game_over = True
        self.status_label.config(text=message)
        
        # Disable all buttons
        for btn in self.buttons:
            btn.config(state='disabled')
        
        # Update score
        self.score_label.config(
            text=f"Player (X): {self.player_wins} | Computer (O): {self.computer_wins} | Ties: {self.ties}"
        )

    def new_game(self) -> None:
        """Start a new game."""
        self.board = [' ' for _ in range(9)]
        self.current_player = 'X'
        self.game_over = False
        self.status_label.config(text="Your turn (X)")
        
        for i, btn in enumerate(self.buttons):
            btn.config(text='', state='normal', fg='black')

    def reset_game(self) -> None:
        """Reset all scores and start fresh."""
        self.player_wins = 0
        self.computer_wins = 0
        self.ties = 0
        self.score_label.config(
            text=f"Player (X): {self.player_wins} | Computer (O): {self.computer_wins} | Ties: {self.ties}"
        )
        self.new_game()


def main():
    """Entry point for the GUI application."""
    root = tk.Tk()
    game = TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
