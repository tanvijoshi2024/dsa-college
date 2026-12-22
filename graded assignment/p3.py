#b. Create Binary_Search  Function to search any elements in the data set
def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1

arr=input("Enter the array:").split(",")
for i in range(len(arr)):
    arr[i]=int(arr[i])
arr.sort()
key=int(input("Enter elemant to search:"))
result=binary_search(arr,key)

if result !=-1:
    print("element found",result)
else:
    print("Element not found")
    