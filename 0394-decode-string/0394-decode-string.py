class Solution(object):
    def decodeString(self, s):
        numstack = []
        stack = []
        for i in s:
            if(i.isdigit()):
                if len(numstack) > 0 and isinstance(numstack[-1], int) and prev_is_digit:
                    numstack[-1] = numstack[-1] * 10 + int(i)
                else:
                    numstack.append(int(i))
                prev_is_digit = True
            else:
                prev_is_digit = False
                
            if(i.isalpha() or i == "["):
                stack.append(i)
            elif(i == "]"):
                v = ""
                while(stack[-1] != "["):
                    v = stack.pop() + v
                v = v * numstack.pop()
                stack.pop()
                stack.append(v)
        return "".join(stack)
