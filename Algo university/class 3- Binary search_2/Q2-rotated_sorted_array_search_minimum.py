
def find_min(nums):
    low, high = 0, len(nums) - 1
    
    while low < high:
        mid = (low + high) // 2
        
        # If mid element is greater than the rightmost element,
        # minimum lies in the right half
        if nums[mid] > nums[high]:
            low = mid + 1
        else:
            high = mid
    
    print (nums[low])

      
if __name__ == "__main__":
  n = int(input())
  arr = list(map(int, input().split()))
  find_min(arr)
