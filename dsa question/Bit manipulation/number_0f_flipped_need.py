# Problem: Minimum Bit Flips to Convert a Number
# Find the minimum number of bits to flip
# to convert start into goal.

# Approach: XOR + Counting Set Bits
# 1. XOR gives 1 wherever the bits are different.
# 2. Check each bit using (ans & (1 << i)).
# 3. Count all set bits to get the minimum flips.

def flip_bit(start, goal):
    ans = start ^ goal
    count = 0

    for i in range(32):
        if (ans & (1 << i)) != 0:
            count += 1

    return count


# Function Call
print(flip_bit(10, 7))

# Dry Run:
# start = 10  → 1010
# goal  = 7   → 0111
# XOR         → 1101
# Set Bits    = 3

# Output: 3

# Time Complexity: O(32) = O(1)
# Space Complexity: O(1)

# Note: Assumes 32-bit non-negative integers.