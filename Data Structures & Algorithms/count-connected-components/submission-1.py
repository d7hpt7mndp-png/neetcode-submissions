class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        At the start everyone reports to themselves, 
        so there are n groups of one. 
        rank[x] is the size of the group whose boss is x. 
        The name says rank, but the code adds sizes together, 
        so it is really union by size.
        """
        par = [i for i in range(n)] # parent folder, [0, 1, 2, ...]
        rank = [1] * n

        def find(n1):
            res = n1

            while res != par[res]:
                """
                path compression. Before moving up, the node is re-pointed to its grandparent, 
                which shortens the chain for future lookups.
                """
                par[res] = par[par[res]]
                res = par[res]
            return res

        def union(n1, n2):
            p1, p2 = find(n1), find(n2)

            if p1 == p2: # Same boss means they are already in the same group.
                return 0
                
            # Different bosses: the boss of the smaller group starts reporting to the boss of the larger one
            if rank[p2] > rank[p1]:
                par[p1] = p2
                rank[p2] += rank[p1]
            else:
                par[p2] = p1
                rank[p1] += rank[p2]
            return 1

        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)
        return res

