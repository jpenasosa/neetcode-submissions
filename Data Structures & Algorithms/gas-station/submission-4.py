import heapq

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        sum_gas = sum(gas)
        sum_cost = sum(cost)

        if sum_cost > sum_gas:
            return -1

        n = len(gas)
        heap = []

        for i in range(n):
            tank = gas[i] - cost[i]
            if tank >= 0:
                heapq.heappush_max(heap, (tank, i))
        
        while heap:
            _, i = heapq.heappop_max(heap)
            tank = 0
            for j in range(n):
                idx= (i+j)%n
                tank += gas[idx] - cost[idx]
                if tank < 0:
                    break
            else:
                return i

        return -1
