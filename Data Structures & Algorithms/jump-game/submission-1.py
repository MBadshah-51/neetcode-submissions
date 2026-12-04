class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reach = 0

        for i in nums:
            if reach < 0 : return False
            if i > reach:
                reach = i
            reach -= 1
        
        return True