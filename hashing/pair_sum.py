"""
Write a function, pair_sum, that takes in a list and a target sum as arguments. The function should return a tuple containing a pair of indices whose elements sum to the given target. The indices returned must be unique.

Be sure to return the indices, not the elements themselves.

There is guaranteed to be one such pair that sums to the target.

Complexity: 
n = length of numbers list
Time: O(n)
Space: O(n)
"""
def pair_sum(numbers, target_sum):
  for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
      if numbers[i] + numbers[j] == target_sum:
        return (i, j)


def pair_sum1(numbers, target_sum):
  number_diff = {}
  
  for i in range(len(numbers)):
    num = numbers[i]
    result = target_sum - num
    if result in number_diff:
      return (i, number_diff[result])
    number_diff[num] = i