class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

    
        out = []


        def fun(l, r, s):
            if l == 0 and r ==0:
                out.append(s)
                return

            if l>0:
          
                fun(l-1, r+1, s+'(')
            if r >0:
                fun(l, r-1, s+ ')')
        
        fun(n, 0, '')
        return out
            
            

            
        

      


            





        "((("

        "()(())"
        