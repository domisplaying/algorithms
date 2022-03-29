import time
final_sorted = []

def selection_sort(selection):
    print("Step 1 :", *selection, "(Starting position)")
    for i in range(len(selection)):
        final_sorted.append(min(selection))
        selection.remove(min(selection))
        time.sleep(1)
        print("Step", i + 2, ":", *final_sorted, *selection, "(Smallest value placed at index", i, ")")
        
    print("The big O notation is n^2")
    
    
selection_sort([7, 5, 3, 9, 2])