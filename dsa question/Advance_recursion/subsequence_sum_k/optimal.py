
def backtrack(index,target,total,result,subset,nums):

    if total==target:
        result.append(subset.copy())
    elif total>target:
        return

    if index>=len(nums):
        return

    subset.append(nums[index])
    sum=total+nums[index]
    backtrack(index+1,target,sum,result,subset,nums)
    e=subset.pop()
    sum-=e
    backtrack(index+1,target,sum,result,subset,nums)




nums=[1,2,3]
result=[]
target=5
backtrack(0,target,0,result,[],nums)
print("the subsequence are",result)