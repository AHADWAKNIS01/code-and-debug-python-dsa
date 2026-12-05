# **Bit Manipulation – Python Revision Notes**

## **1. Bitwise Operators**

Bitwise operators perform operations on the binary representation of numbers.

| Operator | Name        | Description                  |
| -------- | ----------- | ---------------------------- |
| `&`      | AND         | 1 if both bits are 1         |
| `\\|`    | OR          | 1 if at least one bit is 1   |
| `^`      | XOR         | 1 if both bits are different |
| `~`      | NOT         | Inverts all bits             |
| `<<`     | Left Shift  | Shifts bits to the left      |
| `>>`     | Right Shift | Shifts bits to the right     |

```
a = 5  # 0101b = 3  # 0011print(a & b)   # 1print(a | b)   # 7print(a ^ b)   # 6print(~a)      # -6print(a << 1)  # 10print(a >> 1)  # 2
```

**Note:** Bit indexing starts from 0, from right to left.

```
Number:     1  1  0  1
Bit index:  3  2  1  0
```

## **2. Swap Two Numbers Using XOR**

**Logic:** Swap two numbers without using a temporary variable.

```
a = 5b = 7a = a ^ bb = a ^ ba = a ^ bprint(a, b)  # 7 5
```

**XOR properties:**

```
a ^ a = 0
a ^ 0 = a
a ^ b ^ b = a
```

In Python, swapping can also be done using `a, b = b, a`.

## **3. Check if the i-th Bit Is Set**

**Logic:** Check whether the i-th bit is 1 or 0.

### **Method 1: Left Shift**

```
n = 13i = 2if n & (1 << i):    print("Set")else:    print("Not Set")
```

**Dry run:**

```
n       = 1101  (13)
1 << 2  = 0100  (4)
          ----
AND     = 0100  (Non-zero)

Output: Set
```

### **Method 2: Right Shift**

```
n = 13i = 2if (n >> i) & 1:    print("Set")else:    print("Not Set")
```

## **4. Set the i-th Bit to 1**

**Formula:** `n | (1 << i)`

**Logic:** Use OR to make the required bit 1.

```
n = 13i = 1result = n | (1 << i)print(result)  # 15
```

**Dry run:**

```
n       = 1101  (13)
1 << 1  = 0010  (2)
          ----
OR      = 1111  (15)
```

## **5. Clear the i-th Bit**

**Formula:** `n & ~(1 << i)`

**Logic:** Make the required bit 0 without changing other bits.

```
n = 13i = 2result = n & ~(1 << i)print(result)  # 9
```

**Dry run (lowest 4 bits):**

```
n        = 1101  (13)
1 << 2   = 0100
~(1<<2)  = 1011
           ----
AND      = 1001  (9)
```

## **6. Toggle the i-th Bit**

**Formula:** `n ^ (1 << i)`

**Logic:** Change 0 to 1 or 1 to 0 using XOR.

```
n = 13i = 2result = n ^ (1 << i)print(result)  # 9
```

**Dry run:**

```
n       = 1101  (13)
1 << 2  = 0100
          ----
XOR     = 1001  (9)
```

## **7. Remove the Rightmost Set Bit**

**Formula:** `n & (n - 1)`

**Logic:** Remove the first occurrence of 1 from the right.

```
n = 12result = n & (n - 1)print(result)  # 8
```

**Dry run:**

```
n       = 1100  (12)
n - 1   = 1011  (11)
          ----
AND     = 1000  (8)
```

## **8. Check if a Number Is a Power of 2**

**Formula:** `n > 0 and (n & (n - 1)) == 0`

**Logic:** A positive power of 2 contains exactly one set bit.

```
n = 8if n > 0 and (n & (n - 1)) == 0:    print("Power of 2")else:    print("Not a power of 2")
```

**Dry run:**

```
n       = 1000  (8)
n - 1   = 0111  (7)
          ----
AND     = 0000  (0)

Output: Power of 2
```

## **Quick Revision Cheat Sheet**

| Operation                       | Formula                        |
| ------------------------------- | ------------------------------ |
| Check i-th bit                  | `n & (1 << i)`                 |
| Check using right shift         | `(n >> i) & 1`                 |
| Set i-th bit                    | `n \\| (1 << i)`               |
| Clear i-th bit                  | `n & ~(1 << i)`                |
| Toggle i-th bit                 | `n ^ (1 << i)`                 |
| Remove rightmost set bit        | `n & (n - 1)`                  |
| Get rightmost set bit           | `n & -n`                       |
| Check power of 2                | `n > 0 and (n & (n - 1)) == 0` |
| Check odd number                | `n & 1`                        |
| Multiply by 2                   | `n << 1`                       |
| Floor divide by 2               | `n >> 1`                       |
| Count set bits (non-negative n) | `n.bit_count()`                |
| Decimal to binary               | `bin(n)`                       |
| Binary to decimal               | `int("1101", 2)`               |

**Time Complexity:** O(1) per basic bitwise operation for fixed-size integers.

**Space Complexity:** O(1) auxiliary space for fixed-size integers.

Python supports arbitrary-size integers, so the actual complexity can increase with the integer's bit length.