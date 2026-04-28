def pred(k, n):
    if(k*k<=n):
        return 0
    else:
        return 1
def sqroot(n):    
    l = 0.0
    r = float(n)
    steps = 150
    while(steps>0):
        steps -=1
        mid = l+ (r-l)/2
        if(pred(mid,n)==0):
            l = mid
        else:
            r = mid
    print(l)
        
if __name__ =="__main__":
  n = int(input())
  sqroot(n)
