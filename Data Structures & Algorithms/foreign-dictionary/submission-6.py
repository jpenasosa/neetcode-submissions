from collections import defaultdict, deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set(words[0])
        adj = defaultdict(list)
        indegree = defaultdict(int)

        n = len(words)
        for i in range(1, n):
            prev, cur = words[i-1], words[i]
            chars.update(cur)

            prev_len, cur_len = len(prev), len(cur)
            length = min(prev_len, cur_len)
            if prev[:length] == cur[:length] and cur_len < prev_len:
                return ""
            
            for j in range(length):
                a, b = prev[j], cur[j]
                if a != b:
                    adj[a].append(b)
                    indegree[b] += 1
                    break

        q = deque()
        for c in chars:
            if c not in indegree:
                q.appendleft(c)

        ans = ""
        while q:
            char = q.pop()
            ans += char
            for u in adj[char]:
                indegree[u] -= 1
                if indegree[u] == 0:
                    q.appendleft(u)

        if len(ans) < len(chars):
            return ""

        return ans