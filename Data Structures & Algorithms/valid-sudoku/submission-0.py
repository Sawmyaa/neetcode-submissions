class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #Row
        for r in range(9):
            seen = []
            for c in range(9):
                value = board[r][c]
                if value != ".":
                    if value in seen:
                        return False
                    seen.append(value)

        #Column
        for c in range(9):
            seen = []
            for r in range(9):
                value = board[r][c]
                if value != ".":
                    if value in seen:
                        return False
                    seen.append(value)

        #Boxes
        for start_row in [0,3,6]:
            for start_col in [0,3,6]:
                seen = []
                for r in range(start_row, start_row+3):
                    for c in range(start_col, start_col+3):
                        value = board[r][c]
                        if value != ".":
                            if value in seen:
                                return False
                            seen.append(value)
        return True
        