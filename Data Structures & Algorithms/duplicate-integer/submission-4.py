from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        element_count=defaultdict(int)

        for i,value in enumerate(nums):
            element_count[value]+=1
            if element_count[value]>1:
                return True

        return False 