from typing import List

class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:

        MOD = 10**9 + 7
        n = len(conversions) + 1

        adj = [[] for _ in range(n)]

        for u, v, factor in conversions:
            adj[u].append((v, factor))

        ans = [0] * n
        ans[0] = 1

        def dfs(node):
            for nei, factor in adj[node]:
                ans[nei] = (ans[node] * factor) % MOD
                dfs(nei)

        dfs(0)

        return ans
        