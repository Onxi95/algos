class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for index, num in enumerate(nums):
            
            left = index + 1
            right = len(nums) - 1

            if index > 0 and nums[index - 1] == nums[index]:
                continue

            while left < right:
                num_l = num
                num_m = nums[left]
                num_r = nums[right]

                total = num_l + num_m + num_r
                if total == 0:
                    result.append([num_l, num_m, num_r])
                    left += 1
                    right -= 1
                    while left < right and nums[left - 1] == nums[left]:
                        left+= 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1

        return result