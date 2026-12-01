class Solution:
    def buildMatrix(self, k: int, rowConditions: list[list[int]], colConditions: list[list[int]]) -> list[list[int]]:
        deg1, deg2 = [0] * (k + 1), [0] * (k + 1)
        adj1, adj2 = [set() for _ in range(k + 1)], [set() for _ in range(k + 1)]
        ord1, ord2 = [], []

        for r1, r2 in rowConditions:
            if r2 not in adj1[r1]:
                deg1[r2] += 1
                adj1[r1].add(r2)

        for c1, c2 in colConditions:
            if c2 not in adj2[c1]:
                deg2[c2] += 1
                adj2[c1].add(c2)

        q1, q2 = deque(), deque()
        for i in range(1, k + 1):
            if deg1[i] == 0:
                q1.append(i)
            if deg2[i] == 0:
                q2.append(i)

        while q1:
            curr = q1.popleft()
            ord1.append(curr)
            for nxt in adj1[curr]:
                deg1[nxt] -= 1
                if deg1[nxt] == 0:
                    q1.append(nxt)
        
        while q2:
            curr = q2.popleft()
            ord2.append(curr)
            for nxt in adj2[curr]:
                deg2[nxt] -= 1
                if deg2[nxt] == 0:
                    q2.append(nxt)

        if len(ord1) != k or len(ord2) != k:
            return []

        res = [[0] * k for _ in range(k)]
        d = {}
        for idx, num in enumerate(ord2):
            d[num] = idx

        for idx1, num in enumerate(ord1):
            idx2 = d[num]
            res[idx1][idx2] = num

        return res
            
