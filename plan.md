

# thoughts
during gameplay, show an ASCII grid for the tictactoe board
available empty spaces will have a number in them, indicating the can be selected, or they'll display the X's and O's 

the player enters a number to select a spot
upon an invalid selection, get looped back to enter the number


How do I want to store the tictactoe grid?
I guess just a list of lists
```
board = [
    [0,1,1],
    [2,1,2],
    [0,0,2]
]
```

board gets initialized with all zeroes:
```
board = [[0]*3]*3
>>> board
[
    [0,0,0],
    [0,0,0],
    [0,0,0]
]
```
after the player takes a turn, their player number is stored in the board variable in the position where they selected

storing player 2's move in the middle-left space:
```
board[1][0] = 2
```

I guess I'll need something to translate from "player 2 selects space 4" to `board[1][0] = 2`
```
def make_move(board, player, space):
    row_num = (space-1)//3
    col_num = (space-1)%3
    board[row_num][col_num] = player
    return
```



Is that it?

- start with a blank board : `new_board()`
- decide who is X and who is O : display a message
- optional: decide who goes first : `get_player_map(random=True)`
- players take turns until win or draw condition : `until win_or_draw(board):`
- if win, break, say who won : display a message
- if draw, break, say it was a draw : display a message
- if neither, loop : -

turn loop:
- figure out possible selections : `get_remaining_selections(board)` (return indices of all zeroes)
- display board with possible selections : `display_board(board)`
- player enters number to make a selection : `get_move(player)` prompt player N for move, read in selection
- validate selection, if invalid, go back to prev step : `validate_selection(selection, remaining_selections)` simple `is in` test
- if valid, store move in board : `make_move(board, player, space)`

```
---+
/\ |
\/ |
---+
\/ |
/\ |
---+

X| |
-+-+-
O|O|X
-+-+-
 | |O


 X |  2|  3 
---+---+---
 X |  5| X 
---+---+---
  7| O | O 
   '   '   
```