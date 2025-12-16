class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m, n = len(board), len(board[0])
        newMatrix = [[0]*n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                cell = board[i][j]
                live = 0

                directions = [(-1,-1), (-1, 0), (1,1), (0, 1), (0, -1), (1, 0), (1, -1), (-1, 1)]

                for dr, dc in directions:
                    dr += i
                    dc += j
                    if(0<=dr<m and 0<=dc<n):
                        live += board[dr][dc]
                
                if(cell == 1):
                    if(live < 2):
                        newMatrix[i][j] = 0
                    if(live == 2 or live == 3):
                        newMatrix[i][j] = 1
                    if(live > 3):
                        newMatrix[i][j] = 0

                if(cell == 0 and live == 3):
                    newMatrix[i][j] = 1

        for i in range(m):
            for j in range(n):
                board[i][j] = newMatrix[i][j]
