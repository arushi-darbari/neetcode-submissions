from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        value_index_hash=defaultdict(int)
        output=[]
        
        for index,value in enumerate(nums):

            diff=target-value
            
            if diff in value_index_hash:
                output.append(value_index_hash[diff])
                output.append(index)
                return output
            
            else:
                value_index_hash[value]=index

        