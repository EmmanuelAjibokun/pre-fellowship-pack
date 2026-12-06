
# Inputs:
# - fare_per_person
# - passengers

# Expected output:
# - total (the calculated fare) or an error message if an input is invalid

# Three rules:
# 1. total = fare_per_person * passengers
# 2. passengers must be a number >= 1
# 3. fare_per_person must be >= 0


# Completion evidence
# fare_per_person | passengers | Expected Output    
# 500             | 3          | 1500   
# 500             | -2         | Invalid passenger count
# 500             | 0          | Invalid passenger count

