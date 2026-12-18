print("Enter a digits :")
no1 = int(input())
no2 = int(input())
no3 = int(input())
no4 = int(input())

if(no1<65 | no2<65 | no3<65):
    print("Number must be greater than 64")

else:
    print(no1,"-",chr(no1))
    print(no2,"-",chr(no2))
    print(no3,"-",chr(no3))
    print(no4,"-",chr(no4))