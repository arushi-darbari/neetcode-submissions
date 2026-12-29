from collections import Counter, defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        int_count=Counter(nums).most_common()
        result={item for item,count in int_count[:k]}
        return list(result)