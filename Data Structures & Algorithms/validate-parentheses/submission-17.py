class Solution:
    def isValid(self, s: str) -> bool:
        my_mapping = {')' : '(', '}' : '{', ']' : '['}
        arr = []

        for i in s:
            if i in '({[':
                arr.append(i)
            elif i in my_mapping:
                if len(arr) == 0:
                    return False
                arr.pop() 
        
        if len(arr) == 0:
            return True
        else:
            return False

