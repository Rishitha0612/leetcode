class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        a=nums[0]
        for i in nums:
            if abs(i)<abs(a):
                a=i
        if a<0 and abs(a) in nums:
            return abs(a)
        return a 
