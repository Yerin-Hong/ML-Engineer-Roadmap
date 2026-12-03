def calculate_average(scores):
  return sum(scores) / len(scores)

def is_pass(scores):
  return calculate_average(scores) >= 80