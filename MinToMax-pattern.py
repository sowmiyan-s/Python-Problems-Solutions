n = 3
s = n*2 -1
for i in range(s):
    ans =""
    for j in range(s):
        top = i
        bottom = s - 1 - i 
        left =j
        right = s - 1 -j
        val = min( min(right,left) , min(top,bottom))
        ans = ans + str(n+1-(n-(val))) + " "
    print(ans)