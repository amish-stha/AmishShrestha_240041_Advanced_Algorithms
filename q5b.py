# Multithreaded Sorting Application in Python
# -------------------------------------------------
# This program demonstrates the use of multithreading
# to sort a list of integers.
# 
# Steps:
# 1. User enters a list of integers
# 2. The list is divided into two equal halves
# 3. Two sorting threads sort each half independently
# 4. A merging thread merges the two sorted halves
# 5. The final sorted list is displayed
# -------------------------------------------------

import threading

# -------- Global shared data --------
original_list = []     # Shared list to be sorted
merged_list = []       # Shared list to store merged result

# -------- Sorting thread function --------
def sorting_thread(start, end, thread_id):
    """
    Sorts a portion of the global original_list.

    Parameters:
    start (int): Starting index of the sublist
    end (int): Ending index of the sublist
    thread_id (int): ID of the sorting thread
    """
    # Extract the portion of the list
    sublist = original_list[start:end]

    # Sort the sublist
    sublist.sort()

    # Write back the sorted sublist to the global list
    original_list[start:end] = sublist

    print(f"Sorting Thread {thread_id} output ->", sublist)


# -------- Merging thread function --------
def merging_thread(mid):
    """
    Merges two sorted halves of original_list into merged_list.

    Parameters:
    mid (int): Index separating the two sorted halves
    """
    i = 0          # Pointer for first half
    j = mid        # Pointer for second half
    k = 0          # Pointer for merged_list

    while i < mid and j < len(original_list):
        if original_list[i] <= original_list[j]:
            merged_list[k] = original_list[i]
            i += 1
        else:
            merged_list[k] = original_list[j]
            j += 1
        k += 1

    # Copy remaining elements from first half
    while i < mid:
        merged_list[k] = original_list[i]
        i += 1
        k += 1

    # Copy remaining elements from second half
    while j < len(original_list):
        merged_list[k] = original_list[j]
        j += 1
        k += 1

    print("Merged Thread output ->", merged_list)


# -------- Main (Parent Thread) --------
if __name__ == "__main__":

    # ---- User Input ----
    user_input = input("Enter integers separated by spaces: ")

    try:
        # Convert input string into a list of integers
        original_list = list(map(int, user_input.split()))

        # Validate input
        if len(original_list) < 2 or len(original_list) % 2 != 0:
            raise ValueError("Please enter an EVEN number of integers (minimum 2).")

        # Initialize merged list with same size
        merged_list = [0] * len(original_list)

        print("Original List ->", original_list)

        # Find midpoint
        mid = len(original_list) // 2

        # ---- Create sorting threads ----
        t1 = threading.Thread(target=sorting_thread, args=(0, mid, 0))
        t2 = threading.Thread(target=sorting_thread, args=(mid, len(original_list), 1))

        # Start sorting threads
        t1.start()
        t2.start()

        # Wait for both sorting threads to finish
        t1.join()
        t2.join()

        # ---- Create and start merging thread ----
        t3 = threading.Thread(target=merging_thread, args=(mid,))
        t3.start()
        t3.join()

        # ---- Final Output ----
        print("Final Sorted List ->", merged_list)

    except ValueError as ve:
        print("Input Error:", ve)
    except Exception as e:
        print("Unexpected Error:", e)
