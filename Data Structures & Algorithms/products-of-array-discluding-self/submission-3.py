class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # idea is simple 
        # multiple from left except the one at the index
        # then backwards will give us the final res
        res = [1] * len(nums)
        pre = 1

        for i in range(len(nums)): 
            res[i] = pre
            pre *= nums[i]
        
        post = 1
        for i in range(len(nums) - 1, -1, -1): 
            res[i] *= post
            post *= nums[i] 
        
        return res