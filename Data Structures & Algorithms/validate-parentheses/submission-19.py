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
                elif arr[-1] == my_mapping[i]:
                    arr.pop()
                else:
                    return False
        
        return len(arr) == 0

