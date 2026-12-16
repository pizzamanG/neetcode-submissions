class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:


        memo = {}

        def finder(i):
            if i == len(s):
                return True
            
            if i in memo:
                return memo[i]
            
            res = False
            for word in wordDict:
               

                if s[i:].startswith(word):
                  

                    if finder(i + len(word)):
                        res = True

                 
            
            memo[i] = res
            return res
        

        return finder(0)
        