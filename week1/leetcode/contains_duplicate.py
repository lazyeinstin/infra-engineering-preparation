class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # Approach1: 
        #return len(set(nums))!=len(nums) TC, SC: O(n), O(n)

        #approach 2:
        # for idx,num in enumerate(nums):
        #     if num in nums[idx+1:]:
        #         return True
        # return False 
        #TC, SC: O(n*n, O(n))

        #Approach 3:
        # unique=set()
        # for num in nums:
        #     if num in unique:
        #         return True
        #     unique.add(num)
        # return False
        # TC, SC: O(n), O(n)

