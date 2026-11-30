class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        
        q = deque([(beginWord, 1)])
        while q:
            curr_str, d = q.popleft()
            for i in range(0, len(curr_str)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    candidat = curr_str[:i] + ch + curr_str[i+1:]
                    if candidat in word_set:
                        if candidat == endWord:
                            return d + 1
                        q.append([candidat, d + 1])
                        word_set.remove(candidat)
        
        return 0

