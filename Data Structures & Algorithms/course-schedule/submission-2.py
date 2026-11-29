class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        The answer is no only when prerequisites form a loop: 
        A needs B, B needs C, C needs A.      
        None of them can ever be taken first. 
        So the task is cycle detection in a directed graph.
        """
        # map each course to prereq list
        preMap = { i:[] for i in range(numCourses)}
        for crs, pre in prerequisites: # course, prerequisit
            preMap[crs].append(pre)

        # visitSet = all courses along the curr DFS path = courses I'm still in the middle of checking
        visitSet = set()
        def dfs(crs):
            if crs in visitSet: # a loop of crs cannot be completed
                return False
            if preMap[crs] == []:
                return True

            visitSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False

            visitSet.remove(crs)
            preMap[crs] = []
            """
            This is memoization. Clearing the list records "crs is proven completable." 
            If another course later depends on crs, the preMap[crs] == [] check returns 
            True immediately instead of redoing the whole search.
            """

            return True

        for crs in range(numCourses): # for every course we have, bc courses might not be fully connected
            if not dfs(crs): return False 
        return True






