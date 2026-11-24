import statistics

# Function 1: Return the sum of a list of numbers
def calculate_sum(numbers):
    return sum(numbers)


# Function 2: Return the average/mean of a list
def calculate_average(numbers):
    if len(numbers) == 0:
        return "List is empty"
    return sum(numbers) / len(numbers)


# Function 3: Return the median and mode
def calculate_median_mode(numbers):
    if len(numbers) == 0:
        return "List is empty"

    median = statistics.median(numbers)
    mode = statistics.multimode(numbers)

    return median, mode


# Main program
numbers = [10, 20, 30, 40, 50, 20, 30, 20, 60, 70]

print("Numbers:", numbers)

print("Sum:", calculate_sum(numbers))

print("Average:", calculate_average(numbers))

median, mode = calculate_median_mode(numbers)

print("Median:", median)
print("Mode:", mode)
