class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges)+1
        adj =[0]*(n)
        res = 0
        currdeg =0
        for pair in edges:
            u,v =pair[0], pair[1]
            adj[u-1]+=1
            adj[v-1]+=1
            
            if adj[u-1]> currdeg:
                currdeg = adj[u-1]
                res =u
            if adj[v-1]> currdeg:
                currdeg = adj[v-1]
                res =v          
            
        return res    