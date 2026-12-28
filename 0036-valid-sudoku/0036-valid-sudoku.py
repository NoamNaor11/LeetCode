class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        cubes = [[set() for _ in range(3)] for _ in range(3)]
        for i in range(len(board)):
            for j in range(len(board)):
                if board[i][j] == '.':
                    continue
                if (board[i][j] in rows[i]) or (board[i][j] in cols[j]) or (board[i][j] in cubes[i // 3][j // 3]):
                    return False
                rows[i].add(board[i][j])
                cols[j].add(board[i][j])
                cubes[i // 3][j // 3].add(board[i][j])     
        return True           
