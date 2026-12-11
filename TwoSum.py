class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        x=[]
        for i in range(len(nums)):
            x.append((nums[i],i))
        x.sort()
        i=0
        j=len(x)-1
        while i<j:
            if x[i][0]+x[j][0]==target:
                return [x[i][1],x[j][1]]
            elif x[i][0]+x[j][0]>target: 
                j-=1
            else:
                i+=1   
