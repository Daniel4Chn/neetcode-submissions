class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        totalNumGroups = len(hand) // groupSize
        counts = {}
        for i in range(len(hand)):
            counts[hand[i]] = counts.get(hand[i], 0) + 1
        
        sortedCounts = sorted(counts.keys())
        for startCard in sortedCounts:
            while counts[startCard] > 0:
                for i in range(groupSize):
                    curr_card = startCard + i
                    if counts.get(curr_card, 0) == 0:
                        return False
                    counts[curr_card] -= 1
        return True






        # groups = [[] for i in range(totalNumGroups)]
        # groupNum = 0
        # hand.sort()
        # groups[0].append(hand[0])
        # hand.pop(0)
        # while groupNum < totalNumGroups:
        #     i = 0
        #     while i < len(hand) and len(groups[groupNum]) < groupSize:
        #         if len(groups[groupNum]) == 0 or hand[i] == groups[groupNum][-1] + 1:
        #             groups[groupNum].append(hand[i])
        #             hand.pop(i)
        #         else:
        #             i+=1
        #     if len(groups[groupNum]) != groupSize:
        #         return False
        #     groupNum+=1
        
        # return True
        