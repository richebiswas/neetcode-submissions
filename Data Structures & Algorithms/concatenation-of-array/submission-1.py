class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=[]
        ans=nums.copy() #copying nums array into ans
        ans.extend(nums.copy()) #here extend is extending the list by again copying     nums in the "ans" array
        return ans