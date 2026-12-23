class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # for i in range(0, len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i]+nums[j]==target:
        #             return [i,j]
        
        #2nd way:
        # ans = [[idx1, idx2] for idx1,x in enumerate(nums) for idx2,y in enumerate(nums) if x+y==target and idx1!=idx2]
        # return ans[0]
        #3rd way
        # hm={}
        # ans=[]
        # for idx,x in enumerate(nums):
        #     if target-x in hm:
        #         return [idx,hm[target-x]]
        #     hm[x]=idx
        #4th way
        hm={}
        ans=[]
        hm = {num:idx for idx,num in enumerate(nums)}
        ans= [[idx,hm[target-x]] for idx,x in enumerate(nums) if target-x in hm and hm[target - x] != idx]
        return ans[0]
  

        
        