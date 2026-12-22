class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count,maxx = 0,0
        for i in nums:
            if i ==1:
                count+=1
                maxx = max(count,maxx)
            else:
                count = 0
        return maxx
        