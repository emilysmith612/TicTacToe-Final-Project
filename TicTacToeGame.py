# Tic-Tac-Toe Game
# Emily Smith

# Function to make a blank game board
# Returns a list with 9 empty space representing the 3x3 board
def create_board():
    return [" " for _ in range(9)]

# Function to show the game board
# Displays the current state of the board in a readable format
def print_board(board):
    print("\nCurrent Board:")
    print("-------------")
    print("|", board[0], "|", board[1], "|", board[2], "|")
    print("-------------")
    print("|", board[3], "|", board[4], "|", board[5], "|")
    print("-------------")
    print("|", board[6], "|", board[7], "|", board[8], "|")
    print("-------------")

# Function to let a player make a move
# Handles input validation and places the player's symbol on the board
def player_turn(board, symbol):
    # Set the player name based on the symbol
    if symbol == "X":
        player_name = "Player X"
    else:
        player_name = "Player O"

    print(f"{player_name}'s turn")

    while True:
        move = input("Pick a spot (1-9): ")

        # Make sure the input is a number
        if not move.isdigit():
            print("That’s not a number. Try again.")
            continue

        # Convert 1-9 input to a 0-8 index for the board list
        spot = int(move) - 1

        # Check if the chosen spot is within range and not already taken
        if spot < 0 or spot > 8:
            print("Pick a number between 1 and 9.")
        elif board[spot] != " ":
            print("That spot is already taken. Try again.")
        else:
            # Place the player's symbol on the board
            board[spot] = symbol
            break  # Exit the loop after a valid move

# Function to check if a player won
# Looks through all possible win combos(rows, columns, diagonals)
def check_winner(board, symbol):
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    # Check if the player's symbol occupies all 3 positions in any combo
    for combo in win_combos:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == symbol:
            return True
    return False

# Function to check if the game is a draw
# A draw happens if there are no spaces left and no winner
def check_draw(board):
    return " " not in board

# Function to play one round of the game
# Manages turns, checks for winner/draw, and updates the score
def play_one_game(score):
    board = create_board()

    while True:
        # Player X's turn
        print_board(board)
        player_turn(board, "X")
        print_board(board)

        # Check if X won or the game is a draw
        if check_winner(board, "X"):
            print("Player X wins!")
            score["X"] += 1
            break
        if check_draw(board):
            print("It's a draw!")
            break

        # Player O's turn
        player_turn(board, "O")
        print_board(board)

        # Check if 0 won or the game is a draw
        if check_winner(board, "O"):
            print("Player O wins!")
            score["O"] += 1
            break
        if check_draw(board):
            print("It's a draw!")
            break

# Main game loop
# Starts the game and allows players to replay multiple rounds
def main():
    print("Welcome to Tic-Tac-Toe!")
    score = {"X": 0, "O": 0} # Keep track of wins

    while True:
        # Play one game round
        play_one_game(score)

        # Show the updated scores after each round
        print("\nScoreboard:")
        print("Player X:", score["X"])
        print("Player O:", score["O"])

        # Ask if the players want to play again or exit
        again = input("Do you want to play again? (yes/no): ").lower()
        if again != "yes" and again != "y":
            print("Thanks for playing!")
            break

# Start the program
main()
