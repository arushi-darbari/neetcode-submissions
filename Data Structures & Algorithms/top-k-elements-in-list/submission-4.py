import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count=Counter(nums)
        heap=[]
        for num, count in num_count.items():
            if len(heap)<k or heap[0][0]<count:
                heapq.heappush(heap,[count,num])
            if len(heap)>k:
                heapq.heappop(heap)
            
        return [num[1] for num in heap]

        