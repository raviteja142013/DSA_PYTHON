# Problem: Given an array in ascending order and a target value, return indexes 
# of pair of numbers in the array that add up to the target value. If none found
# return empty array
# Example: 
#   Input : [-5,-2,3,4,6] target = 7
#   output : [2,3]



def PairSumSorted(nums:list[int],target:int) ->list[int]:
    i,j = 0, len(nums)-1
    while(i<j):
        if nums[i]+nums[j] == target:
            return [i,j]
        elif nums[i]+nums[j] < target:
            i +=1
        else:
            j -=1
        
    return []

nums = [-3,-2,-1]
target = -5
print(PairSumSorted(nums,target))


# Time complexity : O(n)
# Space complexity: O(1)
            
