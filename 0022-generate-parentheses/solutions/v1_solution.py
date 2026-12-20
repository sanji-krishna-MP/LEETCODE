class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        result = []

        def backtrack(current_string, open_count, close_count):
            # Base case: string is complete
            if len(current_string) == 2 * n:
                result.append(current_string)
                return

            # Add an open parenthesis if we haven't used all n
            if open_count < n:
                backtrack(current_string + "(", open_count + 1, close_count)

            # Add a closing parenthesis if it won't exceed open ones
            if close_count < open_count:
                backtrack(current_string + ")", open_count, close_count + 1)

        backtrack("", 0, 0)
        return result
