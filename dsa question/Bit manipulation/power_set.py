def power_set(nums):
    #1 << n = 2ⁿ
    n=len(nums)
    total_subset=1<<n
    result=[]

    for mask in range(0,total_subset):
        subset=[]
        for i in range(0,n):
            if mask & (1<<i)!=0:
                subset.append(nums[i])
        result.append(subset)
    return result


nums=[1,2,3]

result_new=power_set(nums)
print(result_new)