class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            root.addWord(w)

        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        def dfs(r, c, node, word):# means: “I’m about to step onto cell (r, c); node is where I am in the trie, and word is what I’ve spelled so far.”
            if (r < 0 or c < 0 or r == ROWS or c == COLS # off the board
            or (r, c) in visit # cell already used in this path
            or board[r][c] not in node.children): # no word continues with this letter, if the trie has no child for this letter, the path is dead.
                return

            visit.add((r, c)) # choose: mark the cell as used
            node = node.children[board[r][c]] # advance in the trie
            word += board[r][c] # advance the spelled string
            if node.isWord:
                res.add(word) # found one, but keep going

            # up, down, left, right
            dfs(r - 1, c, node, word) # explore the four neighbors
            dfs(r + 1, c, node, word)
            dfs(r, c - 1, node, word)
            dfs(r, c + 1, node, word)
            # un-choose: free the cell for other paths
            visit.remove((r, c))

        # A word can start anywhere, so every cell gets a search that starts at the trie root.
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")

        return list(res)
        