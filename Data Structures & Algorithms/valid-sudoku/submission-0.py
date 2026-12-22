class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r = {}
        c = {}
        s = {}

        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] != ".":
                    if board[row][col] in r.setdefault(row, set()):
                        return False
                    r[row].add(board[row][col])
                    if board[row][col] in c.setdefault(col, set()):
                        return False
                    c[col].add(board[row][col])
                    if board[row][col] in s.setdefault((row//3,col//3),set()):
                        return False
                    s[(row//3,col//3)].add(board[row][col])
        return True