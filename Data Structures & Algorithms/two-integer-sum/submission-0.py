class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        trash = []

        for idx, n in enumerate(nums):
            rest = target - n
            if rest in trash:
                return [trash.index(rest),idx]
            else:
                trash.append(n)

                