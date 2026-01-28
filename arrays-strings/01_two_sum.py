"""
Problem 1: Two Sum
https://leetcode.com/problems/two-sum/

Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.

Example:
    Input: nums = [2,7,11,15], target = 9
    Output: [0,1]
    Explanation: nums[0] + nums[1] = 2 + 7 = 9

Pattern: HashMap lookup
Time Complexity: O(n)
Space Complexity: O(n)

YOUR TASK: Implement the solution below WITHOUT using AI or Google
"""

def two_sum(nums: list[int], target: int) -> list[int]:
    # Write your solution here
    pass


# Test cases - run these after implementing
if __name__ == "__main__":
    # Test 1
    assert two_sum([2, 7, 11, 15], 9) == [0, 1], "Test 1 failed"
    
    # Test 2
    assert two_sum([3, 2, 4], 6) == [1, 2], "Test 2 failed"
    
    # Test 3
    assert two_sum([3, 3], 6) == [0, 1], "Test 3 failed"
    
    print("All tests passed! ✅")
