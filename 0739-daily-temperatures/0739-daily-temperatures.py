class Solution(object):
    def dailyTemperatures(self, temperatures):
        op = []
        stack = []
        
        # Fix 1: Start at len - 1 and stop at -1 so index 0 is included
        for i in range(len(temperatures) - 1, -1, -1):
            
            # Your exact first-element check
            if i == len(temperatures) - 1:
                stack.append((temperatures[i], i)) # Store value AND index
                op = [0]
            else:
                # Fix 2: Pop all days that are colder or equal
                while stack and stack[-1][0] <= temperatures[i]:
                    stack.pop()
                
                # If stack is empty, no warmer day exists ahead
                if not stack:
                    op.append(0)
                else:
                    # Distance = warmer day's index - current index
                    op.append(stack[-1][1] - i)
                
                # Push current day's (temp, index) for future checks
                stack.append((temperatures[i], i))
        
        # Fix 3: Reverse op because we appended from right to left
        return op[::-1]
