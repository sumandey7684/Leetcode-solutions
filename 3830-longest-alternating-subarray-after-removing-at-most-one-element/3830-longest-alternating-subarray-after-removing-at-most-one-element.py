class Solution(object):
    def longestAlternating(self, nums):
        n = len(nums)
        if n == 1:
            return 1
        
        l0 = [1] * n
        l1 = [1] * n
        ans = 1
        
        for i in range(1, n):
            if nums[i - 1] < nums[i]:
                l0[i] = l1[i - 1] + 1
                if l0[i] > ans:
                    ans = l0[i]
            elif nums[i - 1] > nums[i]:
                l1[i] = l0[i - 1] + 1
                if l1[i] > ans:
                    ans = l1[i]
                    
        r0 = [1] * n
        r1 = [1] * n
        
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                r0[i] = r1[i + 1] + 1
            elif nums[i] > nums[i + 1]:
                r1[i] = r0[i + 1] + 1
                
        for i in range(1, n - 1):
            a, b = nums[i - 1], nums[i + 1]
            if a < b:
                cur = l1[i - 1] + r1[i + 1]
                if cur > ans:
                    ans = cur
            elif a > b:
                cur = l0[i - 1] + r0[i + 1]
                if cur > ans:
                    ans = cur
                    
        return ans