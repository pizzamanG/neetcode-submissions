class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:



        root = {}
        def add_word(word):
            dic = root
            for char in word:
                if char not in dic:
                    dic[char] = {}
                dic = dic[char]

            dic['#'] = True


        for word in words:
            add_word(word)

        results = set()

        def dfs(cell, dic, word):
            l, r = cell
            char = board[l][r]

            if cell in visited:
                return None
           


            if char not in dic:
                return None

            
            word +=char
            if '#' in dic[char]:
            
                results.add(word)

         
            
          
            if cell not in visited:
                visited.add(cell)
        
            directions = [(l+1, r), (l-1, r), (l, r+1), (l, r-1)]


            for move in directions:
                r , c = move 
                if (0 <=  r  <len(board) ) and 0 <= c < len(board[0]):
                    
                   
                    res =   dfs((r,c), dic[char], word)
            

            visited.remove(cell)



        visited = set()
        for i in range(len(board)):
            for j in range(len(board[0])):
               
                dfs((i,j), root, "")



        return list(results)
              




               
        