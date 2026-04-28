
def first1_last0(arr):
  l=-1
  r=len(arr)
  while(l+1<r):
      m = l + (r-l)//2
      if(arr[m]==1):
          r = m
      else:
          l = m
  print(l,r)
  
if __name__ == "__main__":
  n = int(input())
  arr = list(map(int,input().split()))
  first1_last0(arr)