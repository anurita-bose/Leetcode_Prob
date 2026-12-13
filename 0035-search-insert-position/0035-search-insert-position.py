class Solution(object):
    def searchInsert(self, nums, target):
        if(target>max(nums)):
            return len(nums)
        for i in range(len(nums)):
            if(nums[i]>=target):
                return i

