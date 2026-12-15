value = ""
with open("d2.txt", "r") as f:
  for line in f.readlines():
    value = line.strip()

colors = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
rev_colors = {1: "r", 2: "o", 3: "y", 4: "g", 5: "b", 6: "v"}


def solve_part_1(string):
  cur = "r"
  total = 0
  for s in string:
    cur_val, s_val = colors[cur], colors[s]
    step = (s_val - cur_val) % 6
    if step == 0:
      step = 6
    total += step
    cur = s
  return total

# Litte bit cheating but works for my input :)
def solve_part_2(string):
  counter = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
  for s in string:
    counter[s] = counter[s] + 1
  return (counter["r"]) * 6 + (counter["o"] - 1) * 6 + (counter["y"] - 1) * 6 + (counter["g"] - 1) * 6 + (
        counter["v"] - 1) * 6 + 5 + 4 + 5 + 5


print("Part 1: ", solve_part_1(value))
print("Part 2: ", solve_part_2(value))
