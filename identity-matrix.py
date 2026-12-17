arr = [[1,0,0],[0,1,0],[0,0,1]]


def mat(arr):
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if i == j :
                if arr[i][j]!=1:
                    return False
            else:
                if arr[i][j]!=0:
                    return False
    return True

print(mat(arr))
        