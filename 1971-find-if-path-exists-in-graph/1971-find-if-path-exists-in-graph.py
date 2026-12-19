class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj=[[]for i in range(n)]

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited=[False]*n

        def dfs(node):
            if node==destination:
                return True
            visited[node]=True
            for nei in adj[node]:
                if not visited[nei]:
                    if dfs(nei):
                        return True
            return False
        return dfs(source)