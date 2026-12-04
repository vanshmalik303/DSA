from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:

        adj = [[] for _ in range(numCourses)]

        for u, v in prerequisites:
            adj[u].append(v)

        result = []

        for i in range(numCourses):
            queue = deque([i])
            visited = [False] * numCourses
            visited[i] = True

            while queue:
                e = queue.popleft()

                for nebi in adj[e]:
                    if not visited[nebi]:
                        visited[nebi] = True
                        queue.append(nebi)

            result.append(visited)

        ans = []

        for u, v in queries:
            ans.append(result[u][v])

        return ans
