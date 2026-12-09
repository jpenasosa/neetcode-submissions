from collections import defaultdict

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize:
            return False

        counts = defaultdict(int)
        for num in hand:
            counts[num] += 1
        
        total = n
        for num in sorted(counts):
            count = counts[num]
            if count == 0:
                continue

            for i in range(groupSize):
                counts[num+i] -= count
                if counts[num+i] < 0:
                    return False

                total -= count

        return True
