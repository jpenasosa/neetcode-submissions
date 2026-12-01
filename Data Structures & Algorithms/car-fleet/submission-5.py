class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1

        n = len(speed)
        cars = list(zip(position, speed))
        cars.sort(key=lambda x: -x[0])

        b1, m1 = cars[0]
        for i in range(1, n):
            # Check when cars will meet
            b2, m2 = cars[i]
            if m2 == m1:
                meet = float("inf")

            else:
                meet = (m2*b1 - m1*b2)/(m2 - m1)

            if meet < b1 or meet > target:
                m1, b1 = m2, b2
                fleets += 1

        return fleets
