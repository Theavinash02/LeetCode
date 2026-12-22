class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        c = [0] * (len(nums)+1)
        for x in nums:
            c[x] +=1
        for i in range(0,len(c)):
            if c[i] ==2:
                dup = i
            elif c[i]==0:
                miss = i
        return [dup,miss]

