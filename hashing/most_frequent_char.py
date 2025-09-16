"""
Write a function, most_frequent_char, that takes in a string as an argument. The function should return the most frequent character of the string. If there are ties, return the character that appears earlier in the string.

You can assume that the input string is non-empty.

Complexity using dictionaries and Counters:
n = length of string
Time: O(n)
Space: O(n)
"""

def most_frequent_char(s):
  count = {}
  
  for letter in s:
    if letter not in count:
      count[letter] = 0
    count[letter] += 1

  max_value = None
  
  for letter in s:
    if max_value is None or count[letter] > count[max_value]:
      max_value = letter
      
  return max_value

from collections import Counter


def most_frequent_char1(s):
  count = Counter(s)
  best = None
  for char in s:
    if best is None or count[char] > count[best]:
      best = char
  return best
