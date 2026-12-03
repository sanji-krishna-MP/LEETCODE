class Solution(object):
    def decodeString(self, s):
        numbers = []
        letters = []
        current_number = ""
        
        for char in s:
            if char.isdigit():
                # Keep adding digits together as text (e.g., "1" + "2" = "12")
                current_number = current_number + char
                
            elif char == "[":
                # Convert the number text to a real number and save it
                numbers.append(int(current_number))
                current_number = ""
                letters.append("[")
                
            elif char == "]":
                # Grab all letters until we hit the matching "["
                word = ""
                while letters[-1] != "[":
                    word = letters.pop() + word
                
                letters.pop()  # Delete the "["
                
                # Repeat the word and put it back in the pile
                repeat = numbers.pop()
                letters.append(word * repeat)
                
            else:
                # It's just a normal letter, add it to the pile
                letters.append(char)
                
        return "".join(letters)
