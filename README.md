# Tic Tac Toe Game

A Python implementation of the classic Tic Tac Toe game with an unbeatable AI opponent using the Minimax algorithm.

## Features

### Command-Line Version
- Command-line interface - Simple and intuitive text-based gameplay
- Intelligent AI - Uses the Minimax algorithm for optimal moves
- Player-friendly - Clear board display with position indicators
- Replay option - Play multiple games without restarting

### GUI Version (Recommended)
- **Graphical Interface** - Click buttons to make moves
- **Intelligent AI** - Uses the Minimax algorithm for optimal play
- **Score Tracking** - Keep track of wins, losses, and ties
- **New Game & Reset** - Start fresh games or reset scores
- **Visual Feedback** - Colors indicate your moves (blue X) and computer's moves (red O)
- **Easy to Use** - Intuitive button-based gameplay

## How to Play

### Command-Line Version
1. Run the game:
   ```bash
   python tictactoe.py
   ```

### GUI Version
1. Run the game:
   ```bash
   python tictactoe_gui.py
   ```

2. The board positions are numbered 0-8:
   ```
   0 | 1 | 2
   ---------
   3 | 4 | 5
   ---------
   6 | 7 | 8
   ```

3. When prompted, enter a number (0-8) to place your X on the board

4. The computer will automatically place its O

5. Try to get three in a row (horizontally, vertically, or diagonally)

## Game Rules

- You are X, the computer is O
- Players take turns placing marks on the board
- First player to get three marks in a row wins
- If all 9 squares are filled with no winner, it's a tie
- The computer plays optimally and is unbeatable

## Algorithm

The AI uses the **Minimax algorithm** with these principles:
- Maximizing player (computer) tries to win
- Minimizing player (human) tries to prevent the computer from winning
- Each possible game state is evaluated recursively
- The best move is selected based on the evaluation

## Requirements

- Python 3.6 or higher
- No external dependencies

## Example Gameplay

```
========================================
Welcome to Tic Tac Toe!
========================================

Position numbers:
 0 | 1 | 2
-----------
 3 | 4 | 5
-----------
 6 | 7 | 8

Your turn (X):
Enter your move (0-8): 4
Computer chose position 0
```

Enjoy the game!
