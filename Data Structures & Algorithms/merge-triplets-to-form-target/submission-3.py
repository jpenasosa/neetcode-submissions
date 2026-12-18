class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:        
        # Filter down to keep only useable triplets
        keep = 0
        is_present = [False, False, False]

        for trip in triplets:
            cur = [False, False, False]
            for i in range(3):
                cur[i] = trip[i] == target[i]
                if trip[i] > target[i]:
                    break
            else:
                keep += 1
                for i in range(3):
                    is_present[i] = is_present[i] or cur[i]


        if not keep or any(present is False for present in is_present):
            return False

        return True
