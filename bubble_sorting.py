import time

def bubble_sort(bubble):
    print(f"Step 1: {bubble} (Starting position)")
    for i in range(len(bubble)):
        if i == 0:
            continue
        else:
            if bubble[i-1] > bubble[i]:
                back = bubble.pop(i)
                bubble.insert(i-1, back)
                time.sleep(1)
                print(f"Step {i + 1}: {bubble} (Swapped index {i-1} and {i})")
            else:
                time.sleep(1)
                print(f"Step {i + 1}: {bubble} (Nothing)")

    print("Big O notation is n^2")
    
bubble_sort([7, 5, 3, 9, 2])