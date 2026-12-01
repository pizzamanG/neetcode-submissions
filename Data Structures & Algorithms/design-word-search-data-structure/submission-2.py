class WordDictionary:

    def __init__(self):
        from collections import defaultdict
        self.word_dic = {}


        

    def addWord(self, word: str) -> None:

        root = self.word_dic
        for char in word:
            if char not in root:
                root[char] = {}

           
            root = root[char]
        root['#'] = True
        

    def search(self, word: str) -> bool:


        def finder(word, i, dic):
           
            root = dic
            for index in range(i, len(word)):
                char = word[index]

                if char == '.':
                    for letter in root:

                        if letter == '#':
                            continue
                      
                        res = finder(word, index+1 ,root[letter])
                        if res == True:
                            return True

                    return False
                
                elif char not in root:
                    return False

                root = root[char]
           
            if '#' in root:
                return True
            
            return False

        root = self.word_dic
        return finder(word, 0,root)

            
