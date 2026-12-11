class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        found=0
        max=0
        for i in nums:
            if i == 1:
                found = found + 1 
                if max < found:
                    max = found 
            else:
                found = 0
        return max
            

        