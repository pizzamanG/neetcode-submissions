class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        #need a way to check if one word differs by a character
        #we should memoize. if we tried a word and we run out of words we mark it as no good
        #same as we get stuck in a cycle
        #track best scores, and keep a counter that we propagate.

        memo = {}
        def compare(a, b ):
            return len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1

        visited = set()
        def finder(start):
            if start == endWord:
                return 0
            if start in memo:
                return memo[start]

            visited.add(start)
            
            best = float('inf')
            for word in wordList:
                if compare(start, word) and word not in visited:
                    best = min(best, 1+  finder(word))
                    print(start, best, word, finder(word))
            
            memo[start] = best
            visited.remove(start)
            return best
        res =  finder(beginWord) 
        return 0 if res == float('inf') else res +1