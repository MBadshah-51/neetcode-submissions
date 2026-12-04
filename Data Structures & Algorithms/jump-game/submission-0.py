class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)

        reach = [False] * n 
        reach[n-1] = True

        for i in range(n-2, -1, -1):
            for j in range(i + 1, i + 1 + nums[i]):
                if reach[j]:
                    reach[i] = True
                    break
        
        return reach[0]
            

