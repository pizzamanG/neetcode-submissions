class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
            dic = {}
            found = set()
            def insert_word(word):
                key = dic
                for char in word:
                    if char not in key:
                        key[char] = {}
                    key = key[char]
                key['#'] = True
            
            for word in words:
                insert_word(word)
        
            visited = set()

            def dfs(i,j, trie, s):
                if ((i,j)) in visited:
                    return

                visited.add((i,j))
                letter = board[i][j]

                if letter not in trie:  
                    visited.remove((i,j))
                    return 
                

                if '#' in trie[letter]:
                   
                    s+= letter
                    found.add(s)
                    # del trie[letter]['#']
                else:
                    s+=letter
                
               
    
                moves = [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]

                for move in moves:
                    new_i, new_j = move
                    if (0 <= new_i < len(board) ) and ( 0 <= new_j < len(board[0])):
                        dfs(new_i, new_j, trie[letter], s)
                
                visited.remove((i,j))

            for i in range(len(board)):
                for j in range(len(board[0])):
                   
                    dfs(i,j,dic, "")
            return list(found)
                




                

            
        
            
