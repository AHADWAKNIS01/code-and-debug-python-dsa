#subquences is an combination of character but it sshould be in order as there in array [2,4,5]
#sub array should have be continous [1,2,3]
#1. Subsequence – Python (Recursion + Backtracking)
#A subsequence is a combination of elements that maintains their original order, but elements do not need to be continuous.

#xample: nums = [1, 2, 3]
#Valid subsequences: [1, 2], [1, 3], [2, 3], [1, 2, 3], [].

def func(index,subset,nums,result):
    #base condition
    if index>=len(nums):
        result.append(subset.copy())
        return
    #include the current element
    subset.append(nums[index])

    func(index+1,subset,nums,result)
    #backtracking (remove the last element)
    subset.pop()

    #2 exclude the current element
    func(index+1,subset,nums,result)


nums=[1,2,3]
result=[]
func(0,[],nums,result)
print("the subsequence are",result)

