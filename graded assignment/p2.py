#2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

def position(arr,low,high):
    pivote=arr[low]
    i=low
    j=high
    while i<=j:
        while(i<=j and arr[i]<=pivote):
            i=i+1
        while (i <= j and arr[j] > pivote):
            j=j-1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]
    return j

def quick_sort(arr,low,high):
    if low<high:
        p=position(arr,low,high)
        quick_sort(arr,low,p-1)
        quick_sort(arr,p+1,high)
    return arr
arr=list(map(int,input("Enter the elements in array").split(",")))
result=quick_sort(arr,0,len(arr)-1)
print("sorted array",result)
    