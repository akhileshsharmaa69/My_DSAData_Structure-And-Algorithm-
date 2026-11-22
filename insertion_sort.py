#manually created
arr=[22,34,56,78,12,89,10]
n=len(arr)
for i in range(1,n):
    key=arr[i]
    j=i-1
    while j>=0 and key<arr[j]:
        arr[j+1]=arr[j]
        j-=1
        arr[j+1]=key
print("sorted array is",arr) 

# with function programm
def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and key<arr[j]:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key

arr=[50,90,70,30,10,20]

insertion_sort(arr)
print("sorted array is",arr)

       
    

       
