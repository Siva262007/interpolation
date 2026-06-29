def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and arr[low] <= target <= arr[high]:
        if low == high:
            if arr[low] == target:
                return low
            return -1

        # Estimate the position using interpolation formula
        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])

        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1


# ---- Get input from the user ----
n = int(input("Enter the number of elements in the array: "))

print(f"Enter {n} sorted numbers, separated by spaces:")
arr = list(map(int, input().split()))

# Make sure the array is sorted (interpolation search requires this)
arr.sort()

target = int(input("Enter the number you want to search for: "))

# ---- Run the search ----
result = interpolation_search(arr, target)

if result != -1:
    print(f"✅ Element {target} found at index {result}")
else:
    print(f"❌ Element {target} not found in the array")
