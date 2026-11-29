class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return True

        adj = { i:[] for i in range(n)}
        for n1, n2 in edges: # edges goes both way
            adj[n1].append(n2)
            adj[n2].append(n1)

        visit = set()
        def dfs(i, prev):
            if i in visit: # already visited
                return False

            visit.add(i)
            for j in adj[i]: # go through every neighbors of i
                if j == prev: # if j is the node we came from(prev)
                    continue
                if not dfs(j, i):
                    return False # find a loop
            return True

        return dfs(0, -1) and n == len(visit)

