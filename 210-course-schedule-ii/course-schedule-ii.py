from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        adj = [[] for _ in range(numCourses)]
        indegree = [0]*numCourses

        for u,v in prerequisites:
            adj[v].append(u)
            indegree[u]+=1

        queue = deque()
        result = []

        for i in range(numCourses):
            if indegree[i]==0:
                queue.append(i)

        while queue:
            e = queue.popleft()
            result.append(e)
            for num in adj[e]:
                indegree[num]-=1
                if indegree[num]==0:
                    queue.append(num)
        if len(result)==numCourses:
            return result 
        else:return []