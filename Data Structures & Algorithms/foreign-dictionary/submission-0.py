class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)

        adj = {c: set() for w in words for c in w}
        indegree = {c:0 for c in adj}

        for i in range(n-1):
            w1, w2 = words[i], words[i+1]
            minLen = min(len(w1), len(w2))
            if len(w1)>len(w2) and w1[:minLen] == w2:
                return ""
            
            for j in range(minLen):
                if w1[j] == w2[j]:
                    continue
                if w2[j] not in adj[w1[j]]:
                    adj[w1[j]].add(w2[j])
                    indegree[w2[j]] +=1
                break
            
        from collections import deque
        que = deque()

        for c in indegree:
            if indegree[c] == 0:
                que.append(c)
        res = []
        while que:
            node = que.popleft()
            res.append(node)
            for neighbor in adj[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    que.append(neighbor)

        
        if len(res) != len(indegree):
            return ""
        
        return "".join(res)
            