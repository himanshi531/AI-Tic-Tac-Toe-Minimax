# AI Based Tic Tac Toe Game
# Using Minimax Algorithm

board = [" " for i in range(9)]

def show_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_winner():
    win_patterns = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for pattern in win_patterns:
        a,b,c = pattern

        if board[a] == board[b] == board[c] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None



def minimax(is_ai):

    result = check_winner()

    if result == "O":
        return 1

    if result == "X":
        return -1

    if result == "Draw":
        return 0


    if is_ai:
        best_score = -999

        for i in range(9):

            if board[i] == " ":
                board[i] = "O"

                score = minimax(False)

                board[i] = " "

                best_score = max(score, best_score)

        return best_score


    else:
        best_score = 999

        for i in range(9):

            if board[i] == " ":
                board[i] = "X"

                score = minimax(True)

                board[i] = " "

                best_score = min(score, best_score)

        return best_score



def ai_move():

    best_score = -999
    move = 0

    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            score = minimax(False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"



# Main Game

print("AI Tic Tac Toe")
print("You are X, AI is O")

while True:

    show_board()

    player = int(input("Enter position (0-8): "))

    if board[player] == " ":
        board[player] = "X"
    else:
        print("Invalid move")
        continue


    if check_winner():
        break


    ai_move()


    if check_winner():
        break



show_board()

winner = check_winner()

if winner == "Draw":
    print("Game Draw!")

elif winner == "X":
    print("You Win!")

else:
    print("AI Wins!")