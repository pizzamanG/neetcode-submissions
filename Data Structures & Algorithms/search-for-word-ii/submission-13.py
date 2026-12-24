class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        word_dic = {}
       

        for word in words:
            key = word_dic

            for char in word:
                if char not in key:
                    key[char] = {}
                key = key[char]

            key['#'] = True

        
        def finder(i, j, dic, s,nwords):

            letter = board[i][j]
            
           
            if letter not in dic:
                return False
            
            if (i,j ) not in visited:
                visited.add((i,j))
                new_s = s + letter
                if '#' in dic[letter] and new_s not in nwords:
                    nwords.add(new_s)
        
            
           
                moves = [(i+1,j),(i-1,j),(i,j-1),(i,j+1)]

                for move in  moves:
                    new_i, new_j = move
                    if 0 <= new_i < len(board) and 0 <= new_j < len(board[0]) and (new_i, new_j) not in visited:
                        finder(new_i, new_j, dic[letter], new_s,nwords)
                visited.remove((i,j))

        nwords = set()
        for i in range(len(board)):
            for j in range(len(board[0])):
                 visited = set()
                 finder(i,j, word_dic, '',nwords)
        
        

       
        return list(nwords)











        