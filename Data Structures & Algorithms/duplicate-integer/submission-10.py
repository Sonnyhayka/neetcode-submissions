class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        #Empty set
        seen_number = set()

        for num in nums:
            if num in seen_number:
                return True
            else:
                seen_number.add(num)
        return False
