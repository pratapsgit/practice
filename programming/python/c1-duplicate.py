class Solution:

    # 1 2 3 2 1
    def brute_force(self):
        found = False
        for i in range(len(self.nums)):
            for j in range(i+1, len(self.nums)):
                if i != j and self.nums[i] == self.nums[j]:
                    found = True
                    break

        return found

    def sort_n_find(self):
        found = False
        the_nums = sorted(self.nums)

        for i in range(len(the_nums)-1):
            if the_nums[i] == the_nums[i+1]:
                found = True
                break

        return found

    def hash_method(self):
        found = False

        the_hash = set()

        for i in range(len(self.nums)):
            if self.nums[i] in the_hash:
                found = True
                break
            else:
                the_hash.add(self.nums[i])

        return found
    def solution(self, nums):
        self.nums = nums
        print(self.brute_force())
        print(self.sort_n_find())
        print(self.hash_method())


if __name__ == "__main__":
    nums = [1, 3, 2, 4]
    s=Solution();

    s.solution(nums)

