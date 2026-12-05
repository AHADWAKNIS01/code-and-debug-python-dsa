# **Bit Manipulation – Python DSA Revision Notes**

## **1. Binary Number System**

Binary uses only two digits: `0` and `1`.

| Decimal | Binary |
| ------- | ------ |
| 0       | 0000   |
| 1       | 0001   |
| 2       | 0010   |
| 5       | 0101   |
| 10      | 1010   |
| 15      | 1111   |

### **Decimal to Binary**

Repeatedly divide by 2, store the remainder and reverse the result.

```
def decimalToBinary(num):    if num == 0:        return "0"    result = ""    while num > 0:        result += str(num % 2)        num = num // 2    return result[::-1]
```

### **Binary to Decimal**

Multiply each digit by its corresponding power of 2.

```
def binaryToDecimal(binary):    result = 0    for bit in binary:        result = result * 2 + int(bit)    return result
```

Example: `101 = 1×4 + 0×2 + 1×1 = 5`

**Python built-in methods:**

```
bin(5)[2:]      # '101'int("101", 2)   # 5
```

## **2. Computer Memory Representation**

- 1 bit = 0 or 1
- 1 byte = 8 bits
- 32-bit integer = 4 bytes
- 64-bit integer = 8 bytes
- In signed two's complement representation, the leftmost bit indicates the sign.

```
5 in 32-bit representation:

00000000 00000000 00000000 00000101
```

| Integer type    | Range         |
| --------------- | ------------- |
| Signed 32-bit   | −2³¹ to 2³¹−1 |
| Unsigned 32-bit | 0 to 2³²−1    |
| Signed 64-bit   | −2⁶³ to 2⁶³−1 |

**Note:** Python integers have arbitrary precision, unlike fixed-width integers in Java and C.

## **3. One's and Two's Complement**

### **One's Complement**

Flip every bit: `0 → 1` and `1 → 0`.

```
5                 = 0101
One's complement  = 1010
```

### **Two's Complement**

Take one's complement and add 1.

```
5                 = 0101
One's complement  = 1010
Add 1             = 0001
------------------------
Two's complement  = 1011
```

In signed 4-bit representation, `1011` represents `-5`.

## **4. Bitwise Operators**

### **Truth Table**

| A | B | AND (&) | OR (\|) | XOR (^) |
| - | - | ------- | ------- | ------- |
| 0 | 0 | 0       | 0       | 0       |
| 0 | 1 | 0       | 1       | 1       |
| 1 | 0 | 0       | 1       | 1       |
| 1 | 1 | 1       | 1       | 0       |

### **AND (**`&`**)**

Returns 1 only when both bits are 1.

```
5 = 0101
3 = 0011
--------
    0001 = 1
```

```
5 & 3  # 1
```

### **OR (**`|`**)**

Returns 1 when at least one bit is 1.

```
5 = 0101
3 = 0011
--------
    0111 = 7
```

```
5 | 3  # 7
```

### **XOR (**`^`**)**

Returns 1 when both bits are different.

```
5 = 0101
3 = 0011
--------
    0110 = 6
```

```
5 ^ 3  # 6
```

**Important XOR properties:**

```
n ^ n = 0n ^ 0 = na ^ b ^ a = b
```

### **NOT (**`~`**)**

Flips bits. In Python:

```
~n = -(n + 1)~5  # -6~0  # -1~-5 # 4
```

## **5. Bit Shifting Operators**

### **Left Shift (**`<<`**)**

Shifts bits towards the left.

```
5      = 00000101
5 << 1 = 00001010 = 10
5 << 2 = 00010100 = 20
```

**Formula:** `n << k = n × 2ᵏ`

### **Right Shift (**`>>`**)**

Shifts bits towards the right.

```
20      = 00010100
20 >> 1 = 00001010 = 10
20 >> 2 = 00000101 = 5
```

**Formula:** `n >> k = floor(n / 2ᵏ)`

```
5 << 2   # 2020 >> 2  # 5
```

## **6. Negative Number Storage**

Negative integers in fixed-width signed representation are stored using two's complement.

Example: Store `-5` using 8 bits.

```
Positive 5        = 00000101
One's complement  = 11111010
Add 1             = 00000001
----------------------------
Negative 5        = 11111011
```

Python can display the 32-bit representation using:

```
format(-5 & 0xFFFFFFFF, "032b")
```

## **7. Important Bit Manipulation Tricks**

Bit indexing starts from the rightmost bit at index `0`.

### **Check, Set, Clear and Toggle Bits**

| Operation                 | Python expression |
| ------------------------- | ----------------- |
| Check ith bit             | `(n >> i) & 1`    |
| Set ith bit to 1          | `n \\| (1 << i)`  |
| Clear ith bit to 0        | `n & ~(1 << i)`   |
| Toggle ith bit            | `n ^ (1 << i)`    |
| Clear rightmost set bit   | `n & (n - 1)`     |
| Extract rightmost set bit | `n & -n`          |

### **Check Odd or Even**

```
if n & 1:    print("Odd")else:    print("Even")
```

### **Swap Two Numbers Using XOR**

```
a = a ^ bb = a ^ ba = a ^ b
```

### **Check Power of Two**

```
def isPowerOfTwo(n):    return n > 0 and (n & (n - 1)) == 0
```

### **Count Set Bits**

```
def countBits(n):    count = 0    while n > 0:        n = n & (n - 1)        count += 1    return count
```

Bitwise NOT (~)
- Flips every bit: 0 → 1 and 1 → 0.
- Formula: ~n = -(n + 1)
n = 5print(~n)  # -6



Binary representation (8-bit):
 5 = 00000101
~5 = 11111010 = -6


Flip only existing bits (Binary Complement):
n = 5mask = (1 << n.bit_length()) - 1print(n ^ mask)  # 2



101 → 010 = 2


## **8. LeetCode Practice Questions**

| No. | Question            | Difficulty |
| --- | ------------------- | ---------- |
| 136 | Single Number       | Easy       |
| 191 | Number of 1 Bits    | Easy       |
| 231 | Power of Two        | Easy       |
| 338 | Counting Bits       | Easy       |
| 268 | Missing Number      | Easy       |
| 476 | Number Complement   | Easy       |
| 190 | Reverse Bits        | Easy       |
| 137 | Single Number II    | Medium     |
| 260 | Single Number III   | Medium     |
| 371 | Sum of Two Integers | Medium     |

## **9. Quick Revision Cheat Sheet**

| Expression  | Purpose                   |
| ----------- | ------------------------- |
| `n & 1`     | Check odd/even            |
| `n << 1`    | Multiply by 2             |
| `n >> 1`    | Floor divide by 2         |
| `n ^ n`     | Always 0                  |
| `n ^ 0`     | Always n                  |
| `~n`        | −(n+1)                    |
| `n & (n-1)` | Remove rightmost set bit  |
| `n & -n`    | Extract rightmost set bit |
| `1 << i`    | Generate bit mask         |
| `bin(n)`    | Decimal to binary         |
| `int(s, 2)` | Binary to decimal         |