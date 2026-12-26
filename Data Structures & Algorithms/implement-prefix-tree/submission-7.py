class PrefixTree:

    def __init__(self):
        self.root = {}
        

    def insert(self, word: str) -> None:
        key = self.root

        for c in word:
            if c not in key:
                key[c] = {}
            
            key = key[c]
        key['#'] = True
      

       
        


    def search(self, word: str) -> bool:
        key = self.root
        for c in word:
            if c not in key:
                return False
            key = key[c]

       
        return '#' in key
        
        
        

    def startsWith(self, prefix: str) -> bool:

        key = self.root
        for c in prefix:
            if c not in key:
                return False
            key = key[c]
        
        return True

        
        

     


        
        