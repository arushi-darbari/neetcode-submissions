from collections import Counter, defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=defaultdict(list)
        
        num_count=Counter(nums)
        
        for num, count in num_count.items():
            freq[count].append(num)
        
        result=[]

        for i in range(len(nums),0,-1):
            for num in freq[i]:
                result.append(num)
                if len(result)==k:
                    return result

        return result

        
        