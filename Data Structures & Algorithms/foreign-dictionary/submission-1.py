class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        """
        The idea
        1. Build a graph. Each pair of neighboring words reveals at most one rule, 
        "letter X comes before letter Y," which becomes an edge X → Y.
        2. Topologically sort it. Find an order in which every letter appears 
        before the letters it points to. 
        If the rules form a loop (X before Y before X), no order exists.
        """
        # One entry for every distinct letter that appears anywhere,
        # each starting with no outgoing edges. 
        # Sets are used so the same rule isn't stored twice.
        adj = { c:set() for w in words for c in w}

        for i in range(len(words) - 1):
            # Compare each word with the next one, up to the length of the shorter word.
            w1, w2 = words[i], words[i+1]
            minLen = min(len(w1), len(w2))

            # This is the invalid-input check. 
            # If the shorter word is a prefix of the longer one, the shorter must come first
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            # Find the first position where the two words differ. 
            # That pair of letters is what put w1 ahead of w2, so it becomes an edge. 
            # The break matters: once the words differ, 
            # the letters after that point tell you nothing.
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visit = {} # missing = not visited, True = on current path, False = finished
        res = []

        # dfs returns True when it finds a cycle.
        def dfs(c):
            if c in visit:
                return visit[c]

            # Mark c as on the path, then explore every letter that must come after it. 
            # If any of them hits a cycle, pass True straight up.
            visit[c] = True
            for nei in adj[c]:
                if dfs(nei):
                    return True

            visit[c] = False
            res.append(c)
            
        # Run dfs from every letter, because the graph may have disconnected pieces. 
        # Any cycle means no valid order. Otherwise, reverse res to get the answer.
        for c in adj:
            if dfs(c):
                return ""

        res.reverse()
        return "".join(res)










