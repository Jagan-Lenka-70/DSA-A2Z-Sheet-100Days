from typing import List

class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:

        adj = [[] for i in range(n)]

        for u, v in invocations:
            adj[u].append(v)

        visited = [False] * n

        def dfs(node):
            visited[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)

        dfs(k)

        # Check whether a non-suspicious method
        # invokes a suspicious method
        for u, v in invocations:
            if not visited[u] and visited[v]:
                return list(range(n))

        # Remove all suspicious methods
        return [i for i in range(n) if not visited[i]]