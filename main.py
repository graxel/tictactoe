from random import random, randint

def get_player_map(first_resp):
    if first_resp in 'rR':
        if random() < 0.5:
            first_resp = 'X'
        else:
            first_resp = 'O'
    if first_resp in 'xX':
        player_map = {1: 'X', 2: 'O'}
    else:
        player_map = {1: 'O', 2: 'X'}
    return player_map

def new_board():
    board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    return board

def display_mapper(board_space, player_map, board_coord):
    # each board space will be either:
    # 0, meaning the space is still empty
    # 1, meaning player 1 has made a move there
    # or 2, meaning player 2 has made a move there
    if board_space == 0:
        SUBSCRIPT_DIGITS = "₀₁₂₃₄₅₆₇₈₉"
        mark = SUBSCRIPT_DIGITS[board_coord]
        board_space_display_block = f"  {mark}"
    else:
        mark = player_map[board_space]
        board_space_display_block = f" {mark} "

    return board_space_display_block

def display_board(board, player_map):
    board_coord = 0
    rendered_rows = []
    for row in board:
        board_space_display_blocks = []
        for board_space in row:
            board_coord += 1
            board_space_display_block = display_mapper(board_space, player_map, board_coord)
            board_space_display_blocks.append(board_space_display_block)
        row_disp = '|'.join(board_space_display_blocks)
        rendered_rows.append(row_disp)
    horizontal_line = "\n---+---+---\n"
    board_disp = horizontal_line.join(rendered_rows)
    print()
    print(board_disp)
    print()

def next_player(player):
    # next_player(1) = 2
    # next_player(2) = 1
    player = 3 - player
    return player

def win_test(test_spaces):
    if test_spaces[0] == test_spaces[1] == test_spaces[2]:
        return test_spaces[0]
    return 0
    
def win_or_draw(board):
    win_lines = [
        [board[0][0], board[1][0], board[2][0]], # along left column
        [board[0][1], board[1][1], board[2][1]], # along middle column
        [board[0][2], board[1][2], board[2][2]], # along right column
        board[0], # across top row
        board[1], # across middle row
        board[2], # across bottom row
        [board[0][0], board[1][1], board[2][2]], # backslash diagonal
        [board[0][2], board[1][1], board[2][0]], # forward slash diagonal
    ]
    for line in win_lines:
        winner = win_test(line)
        if winner != 0:
            return winner
    
    if all(space != 0 for row in board for space in row): # no zeroes => no moves left => draw!
        return -1


def make_move(board, player, selection):
    space = int(selection)
    row_num = (space-1) // 3
    col_num = (space-1) % 3
    board[row_num][col_num] = player

def get_available_moves(board):
    # this could be a much fancier algorithm but for the 
    # sake of readability, this is just fine
    available_moves = []
    if board[0][0] == 0: available_moves.append(1)
    if board[0][1] == 0: available_moves.append(2)
    if board[0][2] == 0: available_moves.append(3)
    if board[1][0] == 0: available_moves.append(4)
    if board[1][1] == 0: available_moves.append(5)
    if board[1][2] == 0: available_moves.append(6)
    if board[2][0] == 0: available_moves.append(7)
    if board[2][1] == 0: available_moves.append(8)
    if board[2][2] == 0: available_moves.append(9)

    return available_moves


def computer_move(board, player, available_moves):
    rand_idx = randint(0, len(available_moves)-1)
    space = available_moves[rand_idx]
    row_num = (space-1) // 3
    col_num = (space-1) % 3
    board[row_num][col_num] = player


def main():
    # Welcome
    print("Welcome to tictactoe!")

    # Proceed?
    play_resp = input("Play game? y/n: ")
    if play_resp != 'y':
        print("Until next time!")
        return
    
    # how many players?
    while True:
        num_players_inp = input("How many players? Enter 1 or 2: ")
        if num_players_inp in "12" and len(num_players_inp)==1 and num_players_inp.isdigit():
            num_players = int(num_players_inp)
            break
        else:
            print("Invalid entry")


    # Who goes first? Set player map
    while True:
        first_resp = input("Who will go first? Enter X, O, or R for random: ")
        if first_resp in "rRxXoO" and len(first_resp)==1:
            player_map = get_player_map(first_resp)
            break
        else:
            print("Invalid entry")
    
    # Initialize game
    board = new_board()
    player = 1

    # Loop for each turn until we reach an end state
    while True:
        display_board(board, player_map)
        available_moves = get_available_moves(board)

        if num_players == 1 and player == 2:
            computer_move(board, player, available_moves)

        else:
            while True:
                print("Select a space by its number.")
                selection = input(f"Player {player} ({player_map[player]}), what's your move? ")
                if len(selection) == 1 and int(selection) in available_moves and selection.isdigit():
                    break
                else:
                    print("Invalid entry")
        
            make_move(board, player, selection)
        end_state = win_or_draw(board)
        if end_state:
            display_board(board, player_map)
            break

        player = next_player(player)

    if end_state == -1:
        print("\nit was a draw\n")
    if end_state == 1:
        print("\nPlayer 1 wins!\n")
    if end_state == 2:
        print("\nPlayer 2 wins!\n")
    

if __name__ == "__main__":
    main()
