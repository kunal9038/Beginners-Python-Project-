
def bubble_sort(items):
    n = len(items)   #Find how many items are there in the list. 
    for i in range(n):  # repeat n times 
        for j in range(0, n - i - 1):  #loop through the list, but stop before the sorted part
            if items[j] > items[j+1]:  #Compare two neighbors
                items[j], items[j+1] = items[j+1], items[j]  #swap them if needed 
    return items 


def bubble_sort(items):
    n = len(items) 
    for i in range(n):
        min_index = 1 # assume that the current item is the smallest
        for j in range(i+1, n): #look at the rest of the list
            if items[j] < items[min_index]:  #found something smaller?
                min_index = j  #remember its position
        #swap the smallest items with the current position
        items[i], items[min_index] = items[min_index], items[i]
    return items 

numbers = [5,8,4,3,6,1]
print("Orignals: ", numbers)
print("Sorted: ",bubble_sort(numbers))


words = ["apple", "orange", "guava", "fig"]
print("Orignals: ", words)
print("Sorted: ",bubble_sort(words))




