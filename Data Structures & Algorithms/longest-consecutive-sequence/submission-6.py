class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        if len(nums)==1:
            return 1

        nums.sort()
        current_count= max_count=1

        for i in range(1,len(nums)):
            
            if nums[i]-nums[i-1]==1:
                current_count+=1
            
            elif nums[i]-nums[i-1]==0:
                continue
        
            else:
                current_count=1
                
            max_count=max(max_count,current_count)

        return (0 if max_count==0 else max_count)
