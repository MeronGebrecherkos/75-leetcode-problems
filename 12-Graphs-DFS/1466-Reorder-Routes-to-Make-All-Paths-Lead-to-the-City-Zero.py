class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:

        graph = [[] for _ in range(n)]

        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        visited = set()
        changes = 0

        def dfs(city):
            nonlocal changes
            visited.add(city)

            for neighbor, cost in graph[city]:
                if neighbor not in visited:
                    changes += cost
                    dfs(neighbor)

        dfs(0)

        return changes 
