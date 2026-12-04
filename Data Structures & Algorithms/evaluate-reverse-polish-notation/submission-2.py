class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+','-','*','/']
        stack = []
        for token in tokens:
            if token == '+':
                e1 = stack.pop()
                e2 = stack.pop()
                stack.append(e2+e1)
            elif token == '-':
                e1 = stack.pop()
                e2 = stack.pop()
                stack.append(e2-e1)
            elif token == '*':
                e1 = stack.pop()
                e2 = stack.pop()
                stack.append(e2*e1)
            elif token == '/':
                e1 = stack.pop()
                e2 = stack.pop()
                div = int(math.floor(e2/e1)) if e2/e1>0 else int(math.ceil(e2/e1))
                stack.append(div)
            else:
                stack.append(int(token))
        return stack.pop()