class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prod=1
        zero_count=0

        for val in nums:

            if val!=0:
                prod*=val

            else:
                zero_count+=1

        result=[]

        for num in nums:
            
            if zero_count==0:
                result.append(prod//num)
            
            elif zero_count==1:    
                result.append(0 if num!=0 else prod)
            
            elif zero_count>1:
                result.append(0)

        return result