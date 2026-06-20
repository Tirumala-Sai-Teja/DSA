# 1 ≤ V = adj.size() ≤ 104
# 0 ≤ adj[i][j] ≤ 104
# Input: adj[][] = [[2, 3, 1], [0], [0, 4], [0], [2]]

from collections import deque
class Solution:
    def bfs(self, adj):
        # code here
        res=[]
        visited=[False]*len(adj)
        src=0
        q=deque([src])
        
        visited[src]=True
        while q:
            node=q.popleft()
            res.append(node)
            for i in adj[node]:
                if not visited[i]:
                    visited[i]=True
                    q.append(i)
        return res
            
        