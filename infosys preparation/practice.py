#Prefix sum
arr=[2,3,4,6,8]
prefix=[]
total=0
for num in arr:
    total+=num
    prefix.append(total)
print(prefix)

#Linear search
def Linear(arr,tar):
    for num in arr:
        if num==tar:
            return num
arr=[2,4,9,10]
tar=9
print(Linear(arr,tar))

'''
Time complexity
best:O(1)
avg:O(n)
worst:O(n)
space:O(1)'''

#Binary search
def Binary(arr,tar):
    left=0
    right=len(arr)-1
    while left<=right:
        mid=(left+right)//2
        if arr[mid]==tar:
            return mid
        elif arr[mid]<tar:
            left+=1
        else:
            right-=1
    return -1
arr=[1,2,3,4,5]
tar=4
print(Binary(arr,tar))#time=O(logn),space:O(1)

#Recursive binary search
def binary(arr,left,right,tar):
    if left>right:
        return -1
    mid=(left+right)//2
    if arr[mid]==tar:
        return mid
    elif arr[mid]<tar:
        return binary(arr,mid+1,right,tar)
    return binary(arr,mid-1,right,tar)
arr=[4,5,6,7,8]
print(binary(arr,0,len(arr)-1,7)) #time=space=O(logn)

#Bubble sort
def Bubble(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[32,20,70,10]
print(Bubble(arr))

'''
Best:O(n)
avg:O(n*2)
worst:O(n*2)
space:O(1)'''

#selection sort
def selection(arr):
    n=len(arr)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
    return arr
arr=[64,25,12,22,11]
print(selection(arr))  #time:O(n*2),space:O(1)

#Insertion sort
def Insertion(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
arr=[5,3,4,1,2]
print(Insertion(arr))
'''
Best:O(n)
avg:O(n**2)
worst:O(n**2)
space:O(1)
'''

#Merge sort
def Merge(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=Merge(arr[:mid])
    right=Merge(arr[mid:])
    result=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
print(Merge([5,2,8,1,3])) #time:O(nlogn),space:O(n)

#quick sort
def quick(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[-1]
    left=[]
    right=[]
    for i in arr[:-1]:
        if i<=pivot:
            left.append(i)
        else:
            right.append(i)
    return quick(left)+[pivot]+quick(right)
arr=[5,3,8,1,2]
print(quick(arr))   

'''
Best:O(nlogn),avg:O(nlogn),worst:O(n**2),space:O(n)'''

#Two-pointer technique
#Find whether two numbers add up to a target in a sorted array.
def pair_sum(arr,tar):
    left=0
    right=len(arr)-1
    while left<right:
        total=arr[left]+arr[right]
        if total==tar:
            return True
        elif total<tar:
            left+=1
        else:
            right-=1
    return False
print(pair_sum([1,2,3,4,5],5))

#sliding window
#Find the maximum sum of any subarray of size 3.
def max_sum(arr,k):
    window_sum=sum(arr[:k])
    maximum=window_sum
    for i in range(k,len(arr)):
        window_sum+=arr[i]
        window_sum-=arr[i-k]
        maximum=max(maximum,window_sum)
    return maximum
arr = [2, 1, 5, 1, 3, 2]
k = 3
print(max_sum(arr,k)) #time:O(n),space:O(1)

#Longest substring without repeating characters
def Long_substring(s):
    left=0
    seen=set()
    max_len=0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left+=1
        seen.add(s[right])
        max_len=max(max_len,right-left+1)
    return max_len
s='abcdeabc'
print(Long_substring(s))




        



