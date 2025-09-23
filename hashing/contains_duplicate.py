'''
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.
'''
from collections import Counter
from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        count = Counter(nums)
        for key, value in count.items():
            if value > 1:
                return True
        return False