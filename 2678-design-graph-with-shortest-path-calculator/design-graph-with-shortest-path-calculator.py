
import heapq

class Graph:

    def __init__(self, n: int, edges: list[list[int]]):

        self.adj = [[] for _ in range(n)]

        for u, v, w in edges:
            self.adj[u].append((v, w))


    def addEdge(self, edge: list[int]) -> None:

        u, v, w = edge

        self.adj[u].append((v, w))


    def shortestPath(self, node1: int, node2: int) -> int:

        n = len(self.adj)

        dist = [float('inf')] * n
        dist[node1] = 0

        pq = [(0, node1)]

        while pq:

            curr_dist, node = heapq.heappop(pq)

            if curr_dist > dist[node]:
                continue

            if node == node2:
                return curr_dist

            for nei, wt in self.adj[node]:

                new_dist = curr_dist + wt

                if new_dist < dist[nei]:

                    dist[nei] = new_dist

                    heapq.heappush(pq, (new_dist, nei))

        return -1
