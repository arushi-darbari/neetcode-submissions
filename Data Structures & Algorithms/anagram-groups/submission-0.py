from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hashmap=defaultdict(list)
        
        for st in strs:
            sorted_ele=tuple(sorted(st))
            hashmap[sorted_ele].append(st)

        return list(hashmap.values())
      