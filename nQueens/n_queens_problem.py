def n_queens(n):
    solutions = []
    board = []

    def safe(row, col):
        for r, c in enumerate(board):
            if c == col or abs(c - col) == abs(r - row):
                return False
        return True

    def dfs(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if safe(row, col):
                board.append(col)
                dfs(row + 1)
                board.pop()

    dfs(0)
    return solutions

solutions = n_queens(8)
print("Number of solutions:", len(solutions))
print("One solution (column positions per row):", solutions[0])
