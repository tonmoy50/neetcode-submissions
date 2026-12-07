class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        top_k = list()
        groups = dict()
        for i in nums:
            if i in groups:
                groups[i] += 1
            else:
                groups[i] = 1
        top_k = [[key,groups[key]] for key in groups]
        
        top_k = sorted(top_k, reverse=True)
        return [i[0] for i in top_k[:k]]