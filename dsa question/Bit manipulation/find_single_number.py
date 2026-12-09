def single_number(nums):

    #brute force solutioon using hashmap

    # hashmap={}
    # for arr in nums:
    #     hash_map=hash_map.get(nums,0)+1

    # for key in hash_map:
    #     if hash_map[key]==1:
    #         return key

#time complexity:Tc:O(N)

  #optimal solution:using bit manupulation
  #every number xor with itself   give zero 
  #and number xor 

    ans=0
    for num in nums:
        ans=ans^num

    return ans


nums=[5,5,2,4,6,8,8,4,6]
result=single_number(nums)

print(result)





    
    

