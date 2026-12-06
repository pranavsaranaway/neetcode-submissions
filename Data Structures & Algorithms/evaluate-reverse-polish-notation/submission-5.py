import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {'+','-','*','/'}
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                stack.append(int(tokens[i]))
            elif tokens[i] == '+':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a+b)
            elif tokens[i] == '-':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a-b)
            elif tokens[i] == '*':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a*b)
            else:
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(int(a/b))
        
        return stack[0]

            

