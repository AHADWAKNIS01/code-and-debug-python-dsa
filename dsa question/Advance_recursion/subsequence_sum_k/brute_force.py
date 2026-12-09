
def func(index,subset,nums,result,target):
    #base condition
    if index>=len(nums):
        if sum(subset)==target:
            result.append(subset.copy())
        return
    #include the current element
    subset.append(nums[index])

    func(index+1,subset,nums,result,target)
    #backtracking (remove the last element)
    subset.pop()

    #2 exclude the current element
    func(index+1,subset,nums,result,target)


nums=[1,2,3]
result=[]
target=5
func(0,[],nums,result,target)
print("the subsequence are",result)