class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        left = [1] * n
        right = [1] * n

        for i in range(1,n):
            # prevL = left[i-1]
            # prevN = nums[i-1]
            # left[i] = prevL * prevN
            left[i] = left[i-1] * nums[i-1]
        
        for i in range(n-2, -1, -1):
            # nextR = right[i+1]
            # nextN = nums[i+1]
            # right[i] = nextR * nextN
            right[i] = right[i+1] * nums[i+1] 
        
        for i in range(n):
            res[i] = left[i] * right[i]
        
        return res

            