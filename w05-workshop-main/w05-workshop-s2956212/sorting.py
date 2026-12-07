import numpy as np
def bubble_sort(arr):
    l=len(arr)
    for i in range(l-1):
        for j in range(l-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=np.random.default_rng().integers(0, 100, 10)
print(arr)
print(bubble_sort(arr))

my_list = [5, 5, 5, 5, 5]

def my_func(some_list):
    some_list[1] = 999

# Note that the function doesn't return anything, and here we don't assign any new variables either
my_func(my_list)
print(my_list)

my_list = [5, 5, 5, 5, 5]

def my_func(some_list):
    new_list = some_list.copy()
    new_list[1] = 999
    return new_list

my_new_list = my_func(my_list)
print(my_list)  # Now the same as before
print(my_new_list)