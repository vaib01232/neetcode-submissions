class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for c in tokens:
            if c == '+' or c == '-' or c == '*' or c == '/':
                n1 = st[-1]
                st.pop()
                n2 = st[-1]
                st.pop()
                res = 0
                if c == '+':
                    res = n1+n2
                elif c == '-':
                    res = n2-n1
                elif c == '*':
                    res = n1*n2
                elif c == '/':
                    res = int(n2/n1)
                st.append(res)
            else:
                num = int(c)
                st.append(num)
        
        return st[-1]