class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        

    # Empty Dict
        seen_number = []

        for num in nums:
            if num in seen_number:
                return True
            else:
                seen_number.append(num)

        return False

