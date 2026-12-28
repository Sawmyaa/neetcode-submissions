class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # ===== Rule 1: rows =====              # row 0: 5 3 . . 7 . . . .
        for r in range(9):              # pick a row          | r = 0
            seen = []                   # digits in this row  | []
            for c in range(9):          # go right            | c = 0, 1, 2, 3, 4...
                value = board[r][c]     # read the cell       | "5","3",".",".","7"
                if value != ".":        # filled cell?        | Y, Y, N, N, Y
                    if value in seen:   # repeated?           | N, N, N
                        return False    # invalid board       | not run
                    seen.append(value)  # remember it         | [5] → [5,3] → [5,3,7]

        # ===== Rule 2: columns =====           # col 0: 5 6 . 8 4 7 . . .
        for c in range(9):              # pick a column       | c = 0
            seen = []                   # digits in column    | []
            for r in range(9):          # go down             | r = 0, 1, 2, 3, 4, 5...
                value = board[r][c]     # read the cell       | "5","6",".","8","4","7"
                if value != ".":        # filled cell?        | Y, Y, N, Y, Y, Y
                    if value in seen:   # repeated?           | N every time
                        return False    # invalid board       | not run
                    seen.append(value)  # remember it         | [5,6,8,4,7]

        # ===== Rule 3: boxes =====             # box 1: 5 3 . / 6 . . / . 9 8
        for start_row in [0, 3, 6]:     # box's first row     | 0
            for start_col in [0, 3, 6]: # box's first column  | 0
                seen = []               # digits in this box  | []
                for r in range(start_row, start_row + 3):     # | 0, 1, 2
                    for c in range(start_col, start_col + 3): # | 0, 1, 2 each
                        value = board[r][c]     # read cell   | 5,3,. / 6,.,. / .,9,8
                        if value != ".":        # filled?     |
                            if value in seen:   # repeated?   | N every time
                                return False    #             | not run
                            seen.append(value)  # remember    | [5,3,6,9,8]

        return True                     # nothing repeated    | True       