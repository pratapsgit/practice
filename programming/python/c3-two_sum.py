class Solution:
    
    def two_sum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

    def two_sum2(self, nums, target):
        num_map = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in num_map:
                return [num_map[complement], i]
            num_map[nums[i]] = i

    def solution(self, nums, target):
        print("Two sum indices for %s and target %d : %s" %(nums, target, self.two_sum(nums, target)))
        print("Two sum indices for %s and target %d : %s" %(nums, target, self.two_sum2(nums, target)))


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    s=Solution()

    s.solution(nums, target)