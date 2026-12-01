class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        degrees = [0] * 26
        adj = [[] for _ in range(26)]
        order = []
        vis = [False] * 26

        for w in words:
            for c in w:
                vis[ord(c) - ord('a')] = True

        for i in range(len(words) - 1):
            curr, nxt = words[i], words[i + 1]
            
            pos = 0
            while pos < min(len(curr), len(nxt)):
                if curr[pos] != nxt[pos]:
                    break
                pos += 1
            
            if pos == min(len(curr), len(nxt)):
                if len(curr) > len(nxt):
                    return ""
            else:
                first, sec = ord(curr[pos]) - ord('a'), ord(nxt[pos]) - ord('a')
                adj[first].append(sec)
                degrees[sec] += 1

        q = deque()
        for i in range(26):
            if degrees[i] == 0 and vis[i]:
                q.append(i)

        while q:
            curr = q.popleft()
            order.append(chr(curr + ord('a')))

            for neighbor in adj[curr]:
                degrees[neighbor] -= 1
                if degrees[neighbor] == 0:
                    q.append(neighbor)
        

        if len(order) < sum(vis):
            return ""

        return "".join(order)

