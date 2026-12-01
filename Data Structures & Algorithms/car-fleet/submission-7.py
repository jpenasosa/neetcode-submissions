class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1

        n = len(speed)
        cars = list(zip(position, speed))
        cars.sort(key=lambda x: -x[0])

        b1, m1 = cars[0]
        prev = (target - b1)/m1
        for i in range(1, n):
            # Check when cars will meet
            b2, m2 = cars[i]
            cur = (target - b2)/m2

            if cur <= prev:
                continue

            else:
                prev = cur
                fleets += 1

        return fleets
