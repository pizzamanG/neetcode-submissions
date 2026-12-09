class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        memo = {}


        def search(i ):

            if i in memo:
                return memo[i]
            
            if s[i:] =="":
                return True

            for word in wordDict:
                new_i = (i+ len(word))
                if s[i:].startswith(word):
                    res = search(new_i)
                    if res == True:
                        return True
            res = False
            memo[i] = res
            return False
        
        return search(0)





        