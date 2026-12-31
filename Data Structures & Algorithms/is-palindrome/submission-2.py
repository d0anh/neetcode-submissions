class Solution:
    def isPalindrome(self, s: str) -> bool:
        # create a new string 
        # strip all the non character, convert them to lower 
        # then compare the og vs reverse 
        new = ''

        for c in s: 
            if c.isalnum(): 
                new += c.lower()
        
        return new == new[::-1]