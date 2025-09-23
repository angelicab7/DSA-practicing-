'''
Write a function, intersection, that takes in two lists, a,b, as arguments. The function should return a new list containing elements that are in both of the two lists.

You may assume that each input list does not contain duplicate elements

'''

def intersection(a, b):
  common_element = []
  # O(n)
  items_set = set(a)
  # O(n)
  for num in b:
    # O(1)
    if num in items_set:
      common_element.append(num)
    
  return common_element