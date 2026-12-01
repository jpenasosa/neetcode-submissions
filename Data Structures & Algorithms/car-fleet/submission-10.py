class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1

        n = len(speed)
        cars = list(zip(position, speed))
        cars.sort(reverse=True)

        b, m = cars[0]
        prev = (target - b)/m
        for b, m in cars[1:]:
            # Check when cars will reach target
            cur = (target - b)/m

            if cur > prev:
                prev = cur
                fleets += 1

        return fleets
