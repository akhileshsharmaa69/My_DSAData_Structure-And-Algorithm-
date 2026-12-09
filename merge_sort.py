def merge(arr,low,mid,high):
    left=arr[low:mid + 1] # left sub array
    right=arr[mid + 1:high+1]# right sub array

    i=0
    j=0
    k=low

    while i<len(left)and j<len(right): # loop tabhi run hoga jb left aur right dono array me element bacche ho..
        if left[i]<=right[j]:
            arr[k]=left[i]
            i+=1
        else:
            arr[k]=right[j]
            j+=1
        k+=1

    while i<len(left):
        arr[k]=left[i]
        i+=1
        k+=1

    while j<len(right):
        arr[k]=right[j]
        j+=1
        k+=1

def merge_sort(arr,low,high):
    if low>=high: # base case of recursion
        return
    mid=(low+high) //2

    merge_sort(arr,low,mid) # left half sort
    merge_sort(arr,mid+1,high) # right half sort

    merge(arr,low,mid,high)# both the merge
    
arr=[8,2,5,9,1,6]
merge_sort(arr,0,len(arr)-1)
print(arr)


           


