arr = [1,2,4,6,7,9,1]
a = 10

def pair(arr,t):
    count = []
    for i in range(len(arr)):
        for j in range(i,len(arr)):
            if i!=j:
                if arr[i]+arr[j] == t:
                    count.append([arr[i],arr[j]])
                    
    return count
print(pair(arr,a))