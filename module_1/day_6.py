# Completion evidence

# Five-step algorithm:
# 1. Start with total = 0.
# 2. Take the list of study minutes for the three days.
# 3. For each entry in the list, check that it is a number; if it is text, stop and return an error message.
# 4. If the number is >= 0, add it to total; if it is negative, skip it.
# 5. After checking all entries, display total.

# Three predicted examples:
# 1. Normal input: [30, 45, 25], result: 100
# 2. Empty input: [],  result: 0
# 3. Invalid input: [25, -5, 35], result: 60 (-5 is ignored)


# Short design explanation:
# - Initializing total to 0 returns 0 when the input list is empty. Checking for text first prevents crashes during addition, while the '>= 0' check filters out negative numbers without losing valid study minutes from the other days.
