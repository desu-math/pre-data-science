# Part V: Measures of Position and Distribution — Algorithms and Python Implementation

## 1. Introduction

Measures of position and distribution help us understand the relative position of observations within a dataset and describe the overall distribution of data.

In this part, we implement important statistical measures using Python. We develop algorithms and functions for calculating quartiles, deciles, percentiles, percentile ranks, Z-scores, five-number summaries, identifying potential outliers, and measuring skewness.

We also use Matplotlib to visualize the distribution of observations through boxplots.

The main objective is to understand how mathematical statistical concepts can be translated into practical Python implementations.

---

## 1. Quartiles, Deciles, and Percentiles

### 1.1 Mathematical Idea

Quartiles, deciles, and percentiles divide an ordered dataset into approximately equal parts.

Their position formulas are:

**Quartiles:**

Position of Qk = k(n + 1) / 4

Where k = 1, 2, 3.

**Deciles:**

Position of Dk = k(n + 1) / 10

Where k = 1, 2, ..., 9.

**Percentiles:**

Position of Pk = k(n + 1) / 100

Where k = 1, 2, ..., 99.

Here, n represents the total number of observations.

When a calculated position is fractional, linear interpolation is used to estimate the corresponding value.

### 1.2 Algorithm

**Input:** A list of numerical observations and the required position parameters.

**Output:** The corresponding quartile, decile, or percentile.

1. Check whether the dataset contains observations.
2. Arrange the observations in ascending order.
3. Count the total number of observations (n).
4. Calculate the required position using the appropriate formula.
5. If the position is outside the observation range, use the nearest endpoint.
6. If the position is a whole number, select the observation at that position.
7. If the position is fractional:
   - Identify the observations immediately below and above the position.
   - Calculate the fractional distance between them.
   - Apply linear interpolation.
8. Return the calculated value.

### 1.3 Python Implementation

Instead of developing three separate algorithms, we can create one reusable function to calculate a selected quantile.

```python
from math import floor

def quantile(data, k, divisions):
    """
    Calculate a selected quantile using the position formula.

    Parameters:
    -----------
    data : list
        Numerical observations.
    k : int
        Required position number.
    divisions : int
        Number of divisions (4 for quartiles,
        10 for deciles, and 100 for percentiles).

    Returns:
    --------
    float
        Calculated quantile value.
    """

    if len(data) == 0:
        raise ValueError("Empty dataset")

    if not 1 <= k < divisions:
        raise ValueError("Invalid quantile position")

    # Arrange observations in ascending order.
    data = sorted(data)

    n = len(data)

    # Calculate the required position.
    position = k * (n + 1) / divisions

    # Handle positions below the first observation.
    if position <= 1:
        return data[0]

    # Handle positions above the last observation.
    if position >= n:
        return data[-1]

    # Identify the lower position and fractional part.
    lower_position = floor(position)
    fraction = position - lower_position

    # Convert mathematical positions into Python indices.
    lower_value = data[lower_position - 1]
    upper_value = data[lower_position]

    # Apply linear interpolation.
    return lower_value + fraction * (upper_value - lower_value)
```

### 1.4 Quartiles

```python
def quartiles(data):
    """
    Calculate the first, second, and third quartiles.
    """

    return {
        "Q1": quantile(data, 1, 4),
        "Q2": quantile(data, 2, 4),
        "Q3": quantile(data, 3, 4)
    }
```

### 1.5 Deciles

```python
def deciles(data):
    """
    Calculate the nine deciles of a dataset.
    """

    return {
        f"D{k}": quantile(data, k, 10)
        for k in range(1, 10)
    }
```

### 1.6 Percentiles

```python
def percentile(data, k):
    """
    Calculate a selected percentile.

    Parameters:
    -----------
    data : list
        Numerical observations.
    k : int
        Required percentile (1 to 99).
    """

    return quantile(data, k, 100)


def percentiles(data):
    """
    Calculate all percentiles from P1 to P99.
    """

    return {
        f"P{k}": percentile(data, k)
        for k in range(1, 100)
    }
```

**Important note:** The position formula and interpolation method represent one statistical convention. Different statistical methods and software packages may produce slightly different quantile values. For positions outside the observation range, this implementation uses the nearest endpoint.

---

## 2. Percentile Rank

### 2.1 Mathematical Idea

Percentile rank describes the percentage of observations in a dataset that are equal to or below a particular value.

Formula:

Percentile Rank = (Number of observations ≤ x / n) × 100

### 2.2 Algorithm

**Input:** A list of observations and a particular value x.

**Output:** Percentile rank of x.

1. Check whether the dataset is empty.
2. Count the total number of observations (n).
3. Initialize a counter to zero.
4. Examine each observation.
5. If an observation is less than or equal to x, increase the counter by one.
6. Divide the counter by n.
7. Multiply the result by 100.
8. Return the percentile rank.

### 2.3 Python Implementation

```python
def percentile_rank(data, x):
    """
    Calculate the percentile rank of a given value.
    """

    if len(data) == 0:
        raise ValueError("Empty dataset")

    # Count observations at or below x.
    count = sum(1 for value in data if value <= x)

    # Calculate percentile rank.
    return (count / len(data)) * 100
```

---

## 3. Z-Scores

### 3.1 Mathematical Idea

A Z-score measures how many standard deviations an observation is above or below the mean.

Formula:

Z = (x − μ) / σ

Where:

- x = Observation
- μ = Population mean
- σ = Population standard deviation

For sample-based standardization:

Z = (x − x̄) / s

### 3.2 Algorithm

**Input:** A list of numerical observations.

**Output:** Standardized scores of the observations.

1. Check whether the dataset is empty.
2. Calculate the arithmetic mean.
3. Calculate the appropriate standard deviation.
4. Check whether the standard deviation is zero.
5. For each observation:
   - Subtract the mean from the observation.
   - Divide the difference by the standard deviation.
6. Return the calculated Z-scores.

### 3.3 Python Implementation

```python
def z_scores(data, sample=False):
    """
    Calculate Z-scores for all observations.

    Parameters:
    -----------
    data : list
        Numerical observations.
    sample : bool
        If False, use population standard deviation.
        If True, use sample standard deviation.
    """

    n = len(data)

    if n == 0:
        raise ValueError("Empty dataset")

    if sample and n < 2:
        raise ValueError("At least two observations are required")

    # Calculate the mean.
    mean = sum(data) / n

    # Calculate the sum of squared deviations.
    squared_deviations = sum((x - mean)**2 for x in data)

    # Select the appropriate denominator.
    denominator = n - 1 if sample else n

    # Calculate standard deviation.
    std = (squared_deviations / denominator)**0.5

    if std == 0:
        raise ValueError("Standard deviation is zero")

    # Calculate Z-scores.
    return [(x - mean) / std for x in data]
```

We can also calculate the Z-score of a single observation when its mean and standard deviation are already known.

```python
def z_score(x, mean, std):
    """
    Calculate the Z-score of a single observation.
    """

    if std <= 0:
        raise ValueError("Standard deviation must be positive")

    return (x - mean) / std
```

---

## 4. Five-Number Summary

### 4.1 Mathematical Idea

The five-number summary consists of:

1. Minimum value
2. First quartile (Q1)
3. Median (Q2)
4. Third quartile (Q3)
5. Maximum value

It provides a compact description of the distribution of observations.

### 4.2 Algorithm

**Input:** A list of numerical observations.

**Output:** Five-number summary.

1. Check whether the dataset is empty.
2. Arrange observations in ascending order.
3. Identify the minimum and maximum values.
4. Calculate the first quartile.
5. Calculate the median.
6. Calculate the third quartile.
7. Return the five values.

### 4.3 Python Implementation

```python
def five_number_summary(data):
    """
    Calculate the five-number summary of a dataset.

    Returns:
    --------
    tuple
        (Minimum, Q1, Median, Q3, Maximum)
    """

    if len(data) == 0:
        raise ValueError("Empty dataset")

    data = sorted(data)

    minimum = data[0]
    maximum = data[-1]

    # Calculate quartiles using the same convention.
    q1 = quantile(data, 1, 4)
    median = quantile(data, 2, 4)
    q3 = quantile(data, 3, 4)

    return minimum, q1, median, q3, maximum
```

Using the same quantile function ensures consistency between the five-number summary and the quartile calculations.

---

## 5. Boxplots

### 5.1 Mathematical Idea

A boxplot is a graphical representation of the distribution of numerical observations.

It helps us visualize:

- First quartile.
- Median.
- Third quartile.
- Spread of the observations.
- Potential outliers.

### 5.2 Algorithm

**Input:** A list of numerical observations.

**Output:** Boxplot.

1. Check whether the dataset contains observations.
2. Pass the original observations to the boxplot function.
3. Add an appropriate title and axis label.
4. Display the boxplot.

### 5.3 Python Implementation

```python
import matplotlib.pyplot as plt

def plot_boxplot(data):
    """
    Display a boxplot of the original dataset.
    """

    if len(data) == 0:
        raise ValueError("Empty dataset")

    plt.boxplot(data)

    plt.title("Boxplot of the Dataset")
    plt.ylabel("Values")

    plt.show()
```

**Important:** The original observations must be passed to `plt.boxplot()`, not the five-number summary. The visualization function calculates the boxplot statistics from the original data.

---

## 6. Identifying Potential Outliers

### 6.1 Mathematical Idea

The Interquartile Range (IQR) method identifies observations that fall unusually far from the central 50% of a dataset.

Formulas:

IQR = Q3 − Q1

Lower Fence = Q1 − 1.5 × IQR

Upper Fence = Q3 + 1.5 × IQR

An observation is flagged as a potential outlier if:

x < Lower Fence

or

x > Upper Fence

### 6.2 Algorithm

**Input:** A list of numerical observations.

**Output:** Potential outliers.

1. Check whether the dataset is empty.
2. Calculate the five-number summary.
3. Extract Q1 and Q3.
4. Calculate the IQR.
5. Calculate the lower fence.
6. Calculate the upper fence.
7. Examine every observation.
8. Select observations below the lower fence or above the upper fence.
9. Return the potential outliers.

### 6.3 Python Implementation

```python
def identify_outliers(data):
    """
    Identify potential outliers using the IQR method.
    """

    if len(data) == 0:
        raise ValueError("Empty dataset")

    # Calculate the five-number summary once.
    summary = five_number_summary(data)

    q1 = summary[1]
    q3 = summary[3]

    # Calculate the interquartile range.
    iqr = q3 - q1

    # Calculate the lower and upper fences.
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    # Identify observations outside the fences.
    outliers = [
        x for x in data
        if x < lower_fence or x > upper_fence
    ]

    return outliers
```

**Note:** An observation identified by this method is a potential outlier. It does not necessarily mean that the observation is incorrect or should be removed.

---

## 7. Distribution Shape and Skewness

### 7.1 Mathematical Idea

Pearson's second coefficient of skewness measures the direction and approximate degree of skewness in a distribution.

Formula:

Skewness = 3(Mean − Median) / Standard Deviation

Interpretation:

- Positive value: Positive skewness.
- Negative value: Negative skewness.
- Zero value: Mean and median are equal.

### 7.2 Algorithm

**Input:** A list of numerical observations.

**Output:** Pearson's second coefficient of skewness.

1. Check whether the dataset is empty.
2. Calculate the arithmetic mean.
3. Calculate the median.
4. Calculate the population standard deviation.
5. Check whether the standard deviation is zero.
6. Subtract the median from the mean.
7. Multiply the difference by three.
8. Divide the result by the standard deviation.
9. Return the coefficient.

### 7.3 Python Implementation

```python
def pearson_skewness(data):
    """
    Calculate Pearson's second coefficient of skewness.
    """

    n = len(data)

    if n == 0:
        raise ValueError("Empty dataset")

    # Calculate the mean.
    mean = sum(data) / n

    # Calculate the median using the quantile function.
    median = quantile(data, 2, 4)

    # Calculate population standard deviation.
    variance = sum((x - mean)**2 for x in data) / n
    std = variance**0.5

    if std == 0:
        raise ValueError("Standard deviation is zero")

    # Calculate Pearson's second coefficient.
    return (3 * (mean - median)) / std
```

**Important:** A positive coefficient indicates positive skewness, while a negative coefficient indicates negative skewness. A coefficient of zero means the mean and median are equal, but it does not necessarily prove that the distribution is perfectly symmetric.

---

## 8. Practical Example

To demonstrate the implemented functions, consider the following examination scores:

```python
score = [10, 20, 30, 40, 50, 60, 70, 80, 90]
```

### 8.1 Applying the Functions

```python
# Quartiles
print("Quartiles:", quartiles(score))

# Deciles
print("Deciles:", deciles(score))

# Percentiles
print("25th Percentile:", percentile(score, 25))
print("50th Percentile:", percentile(score, 50))
print("90th Percentile:", percentile(score, 90))

# Percentile Rank
print("Percentile Rank:", percentile_rank(score, 55))

# Z-scores
print("Z-scores:", z_scores(score))

# Five-number summary
print("Five-number Summary:", five_number_summary(score))

# Potential outliers
print("Potential Outliers:", identify_outliers(score))

# Pearson's second coefficient of skewness
print("Pearson's Skewness:", pearson_skewness(score))

# Boxplot
plot_boxplot(score)
```

### 8.2 Expected Results

| Statistical Measure | Result |
|---|---|
| Q1 | 30 |
| Q2 | 50 |
| Q3 | 70 |
| P25 | 30 |
| P50 | 50 |
| P90 | 90 |
| Percentile rank of 55 | 55.56% |
| Minimum | 10 |
| Maximum | 90 |
| Five-number summary | (10, 30, 50, 70, 90) |
| Potential outliers | [] |
| Pearson's skewness | 0 |

**Note:** These expected quartile values follow the position formula used in this implementation. The results depend on the selected quantile convention.

---

## 9. Common Programming Mistakes

While implementing statistical algorithms in Python, several programming mistakes should be avoided.

### 9.1 Confusing Mathematical Positions with Python Indices

Mathematical positions begin at 1, while Python indices begin at 0.

For example:

- Mathematical position 1 corresponds to Python index 0.
- Mathematical position 2 corresponds to Python index 1.

Always convert positions into appropriate Python indices.

### 9.2 Incorrect Interpolation

When a calculated position is fractional, simply averaging the two surrounding observations is not always correct.

Linear interpolation considers the fractional distance between the observations.

### 9.3 Returning Values Inside a Loop

A return statement inside a loop may terminate a function before all required values have been calculated.

Collect the results first and return them after completing the loop.

### 9.4 Confusing Original Data with Summary Statistics

A boxplot should receive the original dataset when using the standard Matplotlib boxplot function.

Passing only the five-number summary does not represent the original distribution correctly.

### 9.5 Using Incorrect Division

The `/` operator performs ordinary division, while `//` performs floor division.

Statistical calculations involving decimal results generally require ordinary division.

### 9.6 Ignoring Invalid Inputs

Functions should handle:

- Empty datasets.
- Invalid percentile positions.
- Zero standard deviation.
- Insufficient observations for sample calculations.

Input validation helps make statistical programs more reliable.

---

## 10. Summary of Implemented Functions

| No. | Function | Purpose |
|---|---|---|
| 1 | `quantile(data, k, divisions)` | Calculate a selected quantile |
| 2 | `quartiles(data)` | Calculate Q1, Q2, and Q3 |
| 3 | `deciles(data)` | Calculate D1 through D9 |
| 4 | `percentile(data, k)` | Calculate a selected percentile |
| 5 | `percentiles(data)` | Calculate P1 through P99 |
| 6 | `percentile_rank(data, x)` | Calculate percentile rank |
| 7 | `z_scores(data, sample=False)` | Calculate standardized observations |
| 8 | `z_score(x, mean, std)` | Calculate an individual Z-score |
| 9 | `five_number_summary(data)` | Calculate the five-number summary |
| 10 | `plot_boxplot(data)` | Visualize data using a boxplot |
| 11 | `identify_outliers(data)` | Identify potential outliers |
| 12 | `pearson_skewness(data)` | Calculate Pearson's second coefficient of skewness |

