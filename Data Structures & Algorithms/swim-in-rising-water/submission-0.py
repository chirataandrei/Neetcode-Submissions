import heapq

class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        vis = [[False] * n for _ in range(n)]
        pq =  [(grid[0][0], 0, 0)]
        dirR = [1, 0, -1, 0]
        dirC = [0, 1, 0, -1]

        while pq:
            h, r, c = heapq.heappop(pq)
            if r == n - 1 and c == n - 1:
                return h

            for k in range(4):
                newR = r + dirR[k]
                newC = c + dirC[k]
                if newR >= 0 and newR < n and newC >= 0 and newC < n and vis[newR][newC] == False:
                    heapq.heappush(pq, (max(grid[newR][newC], h), newR, newC))
                    vis[newR][newC] = True
            
        return -1