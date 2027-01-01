class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        #to obtain target, need to choose two diff triplets and update triplets j to be 
        #the max of both of the elements
        newTripletArr = []
        for i in range(len(triplets)):
            if triplets[i] == target:
                return True
            elif triplets[i][0] > target[0] or triplets[i][1] > target[1] or triplets[i][2] > target[2]:
                continue
            else:
                newTripletArr.append(triplets[i])
        returnElem = [0,0,0]
        for i in range(len(newTripletArr)):
            if newTripletArr[i][0] == target[0]:
                returnElem[0] = newTripletArr[i][0]
            if newTripletArr[i][1] == target[1]:
                returnElem[1] = newTripletArr[i][1]
            if newTripletArr[i][2] == target[2]:
                returnElem[2] = newTripletArr[i][2]
        return returnElem == target

