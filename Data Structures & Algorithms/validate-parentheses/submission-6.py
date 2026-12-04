class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        openP = ['(', '[', '{']
        closeP = [')', ']', '}']
        for c in s:
            if c in openP:
                st.append(c)
            elif c in closeP:
                if len(st) == 0:
                    return False
                top = st.pop()
                if top == '[' and c == ']':
                    continue 
                elif top == '{' and c == '}':
                    continue
                elif top == '(' and c == ')':
                    continue
                else:
                    return False
        if len(st) > 0:
            return False

        return True 
























    # def isValid(self, s: str) -> bool:
    #     # [(]{})
    #     stack = []
    #     op = ['[','(','{']
    #     cp = [']',')','}']
    #     for p in s:
    #         if p in op:
    #             stack.append(p)
    #         elif p in cp:
    #             if len(stack) == 0:
    #                 return False
    #             op1 = stack.pop()
    #             # if op1 == None or len(op1) == 0:
    #             #     return False
    #             if op1 == '[' and p == ']':
    #                 continue
    #             elif op1 == '{' and p == '}':
    #                 continue
    #             elif op1 == '(' and p == ')':
    #                 continue
    #             else:
    #                 return False
    #     if len(stack) > 0:
    #         return False
    #     return True 
