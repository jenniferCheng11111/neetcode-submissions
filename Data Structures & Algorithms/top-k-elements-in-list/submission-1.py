class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen={}
        for n in nums:
            if n in seen:
                seen[n] += 1
            else:
                seen[n] = 1
        
        result = sorted(seen, key = seen.get, reverse = True)
        return result[:k]

        