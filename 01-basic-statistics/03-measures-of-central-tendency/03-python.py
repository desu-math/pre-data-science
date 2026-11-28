# Measures of Central Tendency
# Python implementation

def arithmetic_mean(data):

    # Check whether the dataset is empty
    if len(data) == 0:
        raise ValueError("Data cannot be empty.")

    # Calculate the sum of observations
    sum_of_data = 0
    for value in data:
        sum_of_data += value

    # Calculate and return the arithmetic mean
    return sum_of_data / len(data)

# Mean Using Frequency
def frequency_mean(values, frequencies):

    # Check whether both lists have equal lengths
    if len(values) != len(frequencies):
        raise ValueError("Values and frequencies must have equal lengths.")

    # Check for negative frequencies
    for freq in frequencies:
        if freq < 0:
            raise ValueError("Frequencies cannot be negative.")

    # Calculate the sum of value-frequency products
    fx_sum = 0
    for i in range(len(values)):
        fx_sum += values[i] * frequencies[i]

    # Calculate the total frequency
    frequency_sum = 0
    for freq in frequencies:
        frequency_sum += freq

    # Check whether total frequency is positive
    if frequency_sum == 0:
        raise ValueError("Total frequency must be positive.")

    return fx_sum / frequency_sum


# Mean for Grouped Data
def grouped_mean(lower_limits, upper_limits, frequencies):

    # Check whether all lists have equal lengths
    if not (len(lower_limits) == len(upper_limits) == len(frequencies)):
        raise ValueError("All input lists must have equal lengths.")

    # Check for negative frequencies
    for freq in frequencies:
        if freq < 0:
            raise ValueError("Frequencies cannot be negative.")

    # Calculate total frequency
    frequency_sum = 0
    for freq in frequencies:
        frequency_sum += freq

    if frequency_sum == 0:
        raise ValueError("Total frequency must be positive.")

    # Calculate the sum of midpoint-frequency products
    fx_sum = 0

    for i in range(len(frequencies)):

        # Calculate midpoint to represent observations in the class
        midpoint = (lower_limits[i] + upper_limits[i]) / 2

        # Multiply midpoint by its corresponding frequency
        fx_sum += midpoint * frequencies[i]

    # Return the grouped mean
    return fx_sum / frequency_sum   

# Weighted Mean   
def weighted_mean(values, weights):

    # Check whether both lists have equal lengths
    if len(values) != len(weights):
        raise ValueError("Values and weights must have equal lengths.")

    # Check for negative weights
    for weight in weights:
        if weight < 0:
            raise ValueError("Weights cannot be negative.")

    # Calculate the sum of weighted observations
    weighted_sum = 0

    for i in range(len(values)):
        weighted_sum += values[i] * weights[i]

    # Calculate the total weight
    total_weights = 0
    for weight in weights:
        total_weights += weight

    # Check whether total weight is positive
    if total_weights == 0:
        raise ValueError("Total weight must be positive.")

    return weighted_sum / total_weights   

# Median for Ungrouped Data   
def median(data):

    # Check whether the dataset is empty
    if len(data) == 0:
        raise ValueError("Data cannot be empty.")

    # Arrange observations in ascending order
    arranged_data = sorted(data)

    # Count the number of observations
    n = len(arranged_data)

    # Calculate median
    if n % 2 == 0:

        # Average the two middle observations
        median_value = (
            arranged_data[n // 2 - 1] +
            arranged_data[n // 2]
        ) / 2

    else:

        # Select the middle observation
        median_value = arranged_data[n // 2]

    return median_value    

# Median for Frequency Data  
def frequency_median(values, frequencies):

    # Check whether both lists have equal lengths
    if len(values) != len(frequencies):
        raise ValueError("Values and frequencies must have equal lengths.")

    # Check whether observations are arranged in ascending order
    if values != sorted(values):
        raise ValueError("Values must be arranged in ascending order.")

    # Check for negative frequencies
    for freq in frequencies:
        if freq < 0:
            raise ValueError("Frequencies cannot be negative.")

    # Calculate cumulative frequencies
    cumulative_frequencies = []
    running_total = 0

    for freq in frequencies:
        running_total += freq
        cumulative_frequencies.append(running_total)

    # Calculate total frequency
    n = running_total

    if n == 0:
        raise ValueError("Total frequency must be positive.")

    # Find the observation at a given mathematical position
    def find_observation(position):

        for i in range(len(cumulative_frequencies)):
            if cumulative_frequencies[i] >= position:
                return values[i]

    # Calculate median
    if n % 2 == 0:

        # Find the two middle observations
        first_middle = find_observation(n // 2)
        second_middle = find_observation(n // 2 + 1)

        return (first_middle + second_middle) / 2

    else:

        # Find the single middle observation
        return find_observation((n + 1) // 2)    

# Median for Grouped Data   
def grouped_median(lower_limits, upper_limits, frequencies):

    # Check whether all lists have equal lengths
    if not (len(lower_limits) == len(upper_limits) == len(frequencies)):
        raise ValueError("All input lists must have equal lengths.")

    # Check for negative frequencies
    for freq in frequencies:
        if freq < 0:
            raise ValueError("Frequencies cannot be negative.")

    # Calculate total frequency
    total_frequency = sum(frequencies)

    if total_frequency == 0:
        raise ValueError("Total frequency must be positive.")

    # Find the middle position
    median_position = total_frequency / 2

    # Calculate cumulative frequencies
    cumulative_frequencies = []
    running_total = 0

    for freq in frequencies:
        running_total += freq
        cumulative_frequencies.append(running_total)

    # Identify the median class
    median_class_index = None

    for i in range(len(cumulative_frequencies)):
        if cumulative_frequencies[i] >= median_position:
            median_class_index = i
            break

    # Calculate lower class boundary
    lower_boundary = lower_limits[median_class_index] - 0.5

    # Calculate class width
    class_width = (
        upper_limits[median_class_index] -
        lower_limits[median_class_index]
    )

    # Calculate cumulative frequency before median class
    if median_class_index == 0:
        previous_cumulative_frequency = 0
    else:
        previous_cumulative_frequency = cumulative_frequencies[median_class_index - 1]

    # Get frequency of median class
    median_class_frequency = frequencies[median_class_index]

    # Calculate grouped median
    median_value = lower_boundary + (
        (median_position - previous_cumulative_frequency)
        / median_class_frequency
    ) * class_width

    return median_value   

# Mode for Ungrouped Data   
def mode(data):

    # Check whether the dataset is empty
    if len(data) == 0:
        raise ValueError("Data cannot be empty.")

    # Identify distinct values
    distinct_values = []

    for value in data:
        if value not in distinct_values:
            distinct_values.append(value)

    # Calculate frequency of each distinct value
    frequencies = []

    for value in distinct_values:
        frequencies.append(data.count(value))

    # Find maximum and minimum frequencies
    max_frequency = max(frequencies)
    min_frequency = min(frequencies)

    # Check whether all distinct values have equal frequencies
    if max_frequency == min_frequency:
        return "No mode"

    # Identify all values having maximum frequency
    modes = []

    for i in range(len(frequencies)):
        if frequencies[i] == max_frequency:
            modes.append(distinct_values[i])

    return modes  

# Mode for Discrete Frequency Data   
def frequency_mode(values, frequencies):

    # Check whether both lists have equal lengths
    if len(values) != len(frequencies):
        raise ValueError("Values and frequencies must have equal lengths.")

    # Check for negative frequencies
    for freq in frequencies:
        if freq < 0:
            raise ValueError("Frequencies cannot be negative.")

    # Check whether the frequency list is empty
    if len(frequencies) == 0:
        raise ValueError("Frequency data cannot be empty.")

    # Find maximum and minimum frequencies
    max_frequency = max(frequencies)
    min_frequency = min(frequencies)

    # Check whether all values have equal frequencies
    if max_frequency == min_frequency:
        return "No mode"

    # Identify all observations having maximum frequency
    modes = []

    for i in range(len(frequencies)):
        if frequencies[i] == max_frequency:
            modes.append(values[i])

    return modes  

# Mode for Grouped Data  
def grouped_mode(lower_limits, upper_limits, frequencies):

    # Check whether all lists have equal lengths
    if not (len(lower_limits) == len(upper_limits) == len(frequencies)):
        raise ValueError("All input lists must have equal lengths.")

    # Check for negative frequencies
    for freq in frequencies:
        if freq < 0:
            raise ValueError("Frequencies cannot be negative.")

    if len(frequencies) == 0:
        raise ValueError("Frequency data cannot be empty.")

    # Find maximum frequency
    max_frequency = max(frequencies)

    if max_frequency == 0:
        raise ValueError("At least one frequency must be positive.")

    # Identify modal class
    modal_class_indices = []

    for i in range(len(frequencies)):
        if frequencies[i] == max_frequency:
            modal_class_indices.append(i)

    # Check whether there is a unique modal class
    if len(modal_class_indices) != 1:
        return "No unique modal class"

    modal_class_index = modal_class_indices[0]

    # Frequency of modal class
    f1 = frequencies[modal_class_index]

    # Frequency of preceding class
    if modal_class_index == 0:
        f0 = 0
    else:
        f0 = frequencies[modal_class_index - 1]

    # Frequency of following class
    if modal_class_index == len(frequencies) - 1:
        f2 = 0
    else:
        f2 = frequencies[modal_class_index + 1]

    # Calculate lower class boundary
    lower_boundary = lower_limits[modal_class_index] - 0.5

    # Calculate class width
    class_width = (
        upper_limits[modal_class_index] -
        lower_limits[modal_class_index]
    )

    # Calculate denominator of grouped mode formula
    denominator = 2 * f1 - f0 - f2

    if denominator == 0:
        raise ValueError("Grouped mode formula cannot be evaluated.")

    # Calculate grouped mode
    mode_value = lower_boundary + (
        (f1 - f0) / denominator
    ) * class_width

    return mode_value  

# Ungrouped Data To Test The Code  
scores = [45, 50, 55, 60, 65, 70, 75, 80, 85, 95]

print("Arithmetic Mean:", arithmetic_mean(scores))
print("Median:", median(scores))
print("Mode:", mode(scores))  

# Discrete Frequency Data  
books = [1, 2, 3, 4]
book_frequencies = [2, 3, 4, 1]

print("Frequency Mean:", frequency_mean(books, book_frequencies))
print("Frequency Median:", frequency_median(books, book_frequencies))
print("Frequency Mode:", frequency_mode(books, book_frequencies))  

# Grouped Data  
lower_limits = [10, 20, 30, 40]
upper_limits = [20, 30, 40, 50]
class_frequencies = [2, 5, 8, 5]

print("Grouped Mean:", grouped_mean(
    lower_limits, upper_limits, class_frequencies
))

print("Grouped Median:", grouped_median(
    lower_limits, upper_limits, class_frequencies
))

print("Grouped Mode:", grouped_mode(
    lower_limits, upper_limits, class_frequencies
))  

# Weighted Mean 
assessment_scores = [80, 70, 90]
assessment_weights = [20, 30, 50]

print("Weighted Mean:", weighted_mean(
    assessment_scores, assessment_weights
))  

