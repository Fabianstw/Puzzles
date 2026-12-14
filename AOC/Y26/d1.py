from sympy import true
from torch_geometric.typing import MAX_INT64

values = []
with open("d1.txt","r") as f:
  for line in f.readlines():
    values.append(int(line))


def solve_part_1(vals):
  counter = {}
  for val in vals:
    if val in counter:
      counter[val] = counter[val] + 1
    else:
      counter[val] = 1
      
  best = [0,0,0]
  nums = [0,0,0]
  
  for c in counter:
    if counter[c] > best[0]:
      best[0] = counter[c]
      nums[0] = c
      
      best_sorted, nums_sorted = zip(*sorted(zip(best, nums)))
      
      best = list(best_sorted)
      nums = list(nums_sorted)
      
  return nums[0] * nums[1] * nums[2]


def solve_part_2(vals):
  counter = {}
  for val in vals:
    if val in counter:
      counter[val] = counter[val] + 1
    else:
      counter[val] = 1
  
  best = [9999,9999,9999]
  nums = [0,0,0]
  
  for c in counter:
    if counter[c] < best[0]:
      best[0] = counter[c]
      nums[0] = c
      
      best_sorted, nums_sorted = zip(*sorted(zip(best, nums), reverse=true))
      
      best = list(best_sorted)
      nums = list(nums_sorted)
  
  return nums[0] * nums[1] * nums[2]
  
  

print("Part 1: ", solve_part_1(values))
print("Part 2: ", solve_part_2(values))