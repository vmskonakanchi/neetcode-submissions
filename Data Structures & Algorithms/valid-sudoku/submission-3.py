class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = set()
        col_set = set()
        grid_set = set()

        for row in range(9):
            for col in range(9):
                val = board[row][col]
                if val == '.':
                    continue

                row_key = ("row",row,val)
                col_key = ("col",col,val)
                grid_key = ("grid", row // 3, col // 3,val)

                if row_key in row_set or col_key in col_set or grid_key in grid_set:
                    return False

                row_set.add(row_key)
                col_set.add(col_key)
                grid_set.add(grid_key)

        return True
