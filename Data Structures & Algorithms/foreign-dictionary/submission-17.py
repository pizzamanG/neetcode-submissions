class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        adj = {j:set()  for word in words for j in word}

        for i in range(len(words)-1):
            word1 = words[i]
            word2= words[i+1]

            j = 0

            if len(word2) < len(word1) and word1.startswith(word2):
                return ''

            while  (j  <min(  len(word1), len(word2) )  ) and word1[j] == word2[j]  :
                j+=1
            

            if (j  <min(  len(word1), len(word2) )  ) and word1[j] != word2[j] :
                adj[word1[j]].add(word2[j])
        





        memo = {}
        visited = set()

        out = []


        def topsort(char):
            if char in memo:
                return memo[char]
            
            if char in visited:
                return False
            
            visited.add(char)

            for nei in adj[char]:
                res = topsort(nei)
                if res == False:
                    
                    memo[char] = False
                    return False
            
            out.append(char)
            memo[char] = True
            return True
        
        for i in adj.keys():
            r = topsort(i)
            if r == False:
                return ''


        return ''.join(out[::-1])
            



        

  

            




            
        