class WordDictionary:
    def __init__(self):
        self.dic = {}   

    def addWord(self, word: str) -> None:
        root = self.dic
        for char in word:
            if char not in root:
                root[char] = {}
            root = root[char]
        root['#'] = True
      

    def search(self, word: str) -> bool:
        key = self.dic

        def finder(i,key):
    
            if i == len(word):
                return '#' in key

            letter = word[i]
            if letter != '.':
                if letter not in key:
                    return False

                return finder(i+1, key[letter])

            else:
                for char in key:
                    if char != '#':
                        res = finder(i+1,key[char])
                        if res == True:
                            return True
                return False
        
        return finder(0, key)



