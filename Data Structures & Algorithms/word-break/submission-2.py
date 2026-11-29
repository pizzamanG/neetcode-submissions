class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:



        memo = {}
        def finder(word):

            if word in memo:
                return memo[word]

        
            for prefix in wordDict:
                if prefix == word:
                    return True

                if word.startswith(prefix):
                    res = finder(word[len(prefix):])
                    
                    if res == True:
                        memo[word] = res
                        return True
                

                res = False
            
            memo[word] = res
            return res
                   
                


            
  
        return finder(s)


        