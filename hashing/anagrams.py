from collections import defaultdict
'''
Write a function, anagrams, that takes in two strings as arguments.
The function should return a boolean indicating whether or not the strings are anagrams. Anagrams are strings that contain the same characters, but in any order.

Complexity using dictionaries and Counters:
n = length of string 1
m = length of string 2
Time: O(n + m)
Space: O(n + m)
'''

def anagrams(s1, s2):
  # O(n log n)
  if len(s1) != len(s2):
    return False
  s1 = sorted(s1)
  s2 = sorted(s2)
  return s1 == s2


def anagrams1(s1, s2):
  # O(n)
  if len(s1) != len(s2):
    return False
  counter1 = {}
  counter2 = {}
  for letter in s1:
    # check if the dictionary is created
    if letter not in counter1:
      # initialize the key to the first element
      counter1[letter] = 0
    counter1[letter] += 1
  for letter in s2:
    # check if the dictionary is created
    if letter not in counter2:
      # initialize the key to the first element
      counter2[letter] = 0
    counter2[letter] += 1
  return counter1 == counter2
  
    
def anagrams2(s1, s2):
  # O(n)
  if len(s1) != len(s2):
    return False
  counter1 = defaultdict(int)
  counter2 = defaultdict(int)
  for letter in s1:
    counter1[letter] += 1
  for letter in s2:
    counter2[letter] += 1
  return counter1 == counter2