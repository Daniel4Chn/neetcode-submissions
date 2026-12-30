class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        #n gas stations circular route
        #2 integer arrs gas and cost
        #gas is amt of gas at ith station
        #cost is amount of gas needed to travel from ith to (i+1th) station
        #car can store unlimited gas but you begin journey with empty tank at one of the gas stations
        
        #if amount of gas you currently have is less than the cost to travel to the next station you cant do it

        resNum = 0
        totalTank = 0
        currTank = 0
        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            totalTank+=diff
            currTank += diff

            if currTank < 0:
                currTank = 0
                resNum = i+1
        if totalTank < 0:
            return -1
        else:
            return resNum
