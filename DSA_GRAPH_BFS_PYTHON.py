# BFS BREADTH FIRST SEARCH IN python
# IN BFS USING GRAPH
from collections import deque
class Graph:
    def __init__(self,vertex):
        self.mat = [ [0]*vertex for i in range(vertex) ]
        self.size = vertex
    def add_edge(self,sourc,dest,weight):
        if 0<=sourc < self.size and 0<=dest < self.size:
            self.mat[sourc][dest] = 1
            self.mat[dest][sourc] = 1
        else:
            print("Invalid Edge")
    def print(self):
        for row in self.mat:
            print(" ".join(map(str,row)))


    def bfs(self,src):
        visited = [False]*self.size
        queue = deque([src])
        visited[src] = True

        while (queue):
            v = queue.popleft()
            print(v,end=" -> ")
            for i in range(self.size):
                if self.mat[v][i] == 1 and visited[i] == False:
                    visited[i] = True
                    queue.append(i)
g = Graph(8)
g.add_edge(0,1,1)
g.add_edge(0,3,1)
g.add_edge(1,3,1)
g.add_edge(3,5,1)
g.add_edge(3,4,1)
g.add_edge(4,5,1)
g.add_edge(4,6,1)
g.add_edge(6,2,1)
g.add_edge(6,7,1)
g.bfs(0)