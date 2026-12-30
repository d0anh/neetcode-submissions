class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # check if the number have a -1 smaller than it 
        # because if there is one number smaller than it 
        # meaning it cant be the start of the sequence
        # once we found the smallest, keep adding one to the number to see if the +1 is in the set or no
        # if they do not exist, record the max length of the sequence
        longest = 0 
        numSet = set(nums)

        for num in numSet: 
            if num - 1 not in numSet: 
                length = 1

                while num + length in numSet: 
                    length += 1
                
                longest = max(longest, length)
        
        return longest