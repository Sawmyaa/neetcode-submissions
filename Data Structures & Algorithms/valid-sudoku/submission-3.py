class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #Rows
        for r in range(9):
            seen = []
            for c in range(9):
                value = board[r][c]
                if value != ".":
                    if value in seen:
                        return False
                    seen.append(value)

        #Columns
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

# Time Complexity: O(1)
#   3 checks × 81 cells = 243 cell visits, always the same
#
# Space Complexity: O(1)
#   seen holds at most 9 digits
#
# If the board were n × n (interview follow-up):
#   Time:  O(n³)  -> n² cells, each may search up to n items in seen
#   Space: O(n)   -> seen holds at most n digits
# Using a set instead of a list would make the time O(n²)
        