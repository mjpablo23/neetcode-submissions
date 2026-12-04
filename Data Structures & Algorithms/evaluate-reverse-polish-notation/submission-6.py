class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops=['+','-','*','/']
        st=[]
        # res = 0
        for t in tokens:
            
            if t in ops: # and len(st) >= 2:
                t1 = st.pop()
                t2 = st.pop()
                if t == '+':
                    t3 = t2 + t1
                elif t == '-':
                    t3 = t2 - t1
                elif t == '*':
                    t3 = t2 * t1
                elif t == '/':
                    t3 = int(t2 / t1)
                st.append(t3)
            else:
                st.append(int(t))

        return st.pop()
























    def evalRPN0(self, tokens: List[str]) -> int:
        ops=['+','-','*','/']
        st = []
        for c in tokens:
            if c not in ops:

                st.append(int(c))
            else:
                n2=st.pop()
                n1=st.pop()
                t=c
                if t == '/':
                    val = int(n1 / n2)  
                    # val = n1 // n2  
                elif t == '*':
                    val = n1 * n2
                elif t == '+':
                    val = n1 + n2
                elif t == '-':
                    val = n1 - n2                              
                st.append(val)
                print(f"append {val} to stack: {n1} {t} {n2}")
            print(f"st: {st}")
        # at the end, stack len should be 1 and should be the value
        return st[0]

    def evalRPN0(self, tokens: List[str]) -> int:
        # if not tokens:
        #     return 0
        # print(f"tokens input print: {tokens}")
        st=[]
        ev=['+','-','*','/']
        tokens.reverse()
        st=tokens

        # tokens = ["1","2","+","3","*","4","-"]
        # n="1", n1=1, n2=2, t="+", val=1+2=3
        # tokens = ["3","3","*","4","-"]
        # n=3, n1=3, n2=3, t=*, val=3*3=9, 
        # tokens = ["9","4","-"]
        # n=9, n1=9, n2=4, t=-, val9-4=5
        # tokens0=tokens
        # tokens=st
        while st:                        
            if len(st)==1:                
                return int(st[0])

            n = st[-1]
            # print(f"n: {n}")
            if n not in ev:                
                n1s = st.pop()
                n2s = st.pop()
                n1 = int(n1s)
                n2 = int(n2s)

                print(f"n:{n}, n1s:{n1s}, n2s:{n2s}, st:{st}")
                t = st.pop()

                print(f"operator: {t}")

                if t == '/':
                    val = n1 // n2  
                elif t == '*':
                    val = n1 * n2
                elif t == '+':
                    val = n1 + n2
                elif t == '-':
                    val = n1 - n2              
                st.append(val)
        return 0