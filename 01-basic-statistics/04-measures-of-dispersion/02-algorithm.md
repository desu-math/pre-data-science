# Part IV: Measures of Dispersion — Algorithms and Python Implementation

## 1. Introduction

This section presents algorithms and Python implementations of the measures of dispersion covered in Part IV of Basic Statistics.

The objective is to translate mathematical formulas into computational procedures using basic Python programming concepts, including functions, lists, loops, conditional statements, and built-in functions.

The implementations cover:

1. Range
2. Interquartile Range (IQR)
3. Quartile Deviation (QD)
4. Mean Absolute Deviation (MAD)
5. Variance
6. Standard Deviation
7. Coefficient of Variation (CV)

---

## 2. Range

### Mathematical Idea

Range measures the total spread of observations by finding the difference between the maximum and minimum values.

**Formula:**

Range = Maximum value − Minimum value

### Algorithm

**Input:** A list of numerical observations.

**Output:** Range of the observations.

1. Check whether the input list is empty.
2. Find the maximum observation.
3. Find the minimum observation.
4. Subtract the minimum observation from the maximum observation.
5. Return the result.

### Python Implementation

```python
def data_range(data):
    if len(data) == 0:
        raise ValueError("The dataset cannot be empty.")

    max_value = max(data)
    min_value = min(data)

    return max_value - min_value
```

---

## 3. Interquartile Range (IQR)

### Mathematical Idea

The interquartile range measures the spread of the middle 50% of observations.

**Formula:**

IQR = Q3 − Q1

Where:
- Q1 = First quartile
- Q3 = Third quartile

### Algorithm

**Input:** First quartile (Q1) and third quartile (Q3).

**Output:** Interquartile range.

1. Receive Q1 and Q3 as inputs.
2. Subtract Q1 from Q3.
3. Return the result.

### Python Implementation

```python
def interquartile_range(Q1, Q3):
    if Q1 > Q3:
        raise ValueError("Q1 cannot be greater than Q3.")

    return Q3 - Q1
```

**Note:** The calculation of quartiles from raw observations will be implemented separately in Part V, Measures of Position and Distribution.

---

## 4. Quartile Deviation (QD)

### Mathematical Idea

Quartile deviation measures half of the spread of the middle 50% of observations.

**Formula:**

QD = (Q3 − Q1) / 2

Alternatively:

QD = IQR / 2

### Algorithm

**Input:** First quartile (Q1) and third quartile (Q3).

**Output:** Quartile deviation.

1. Calculate the interquartile range.
2. Divide the interquartile range by 2.
3. Return the result.

### Python Implementation

```python
def quartile_deviation(Q1, Q3):
    iqr = interquartile_range(Q1, Q3)

    return iqr / 2
```

---

## 5. Mean Absolute Deviation (MAD)

### Mathematical Idea

Mean absolute deviation measures the average absolute distance of observations from their arithmetic mean.

**Formula:**

MAD = Σ|x − x̄| / n

Where:
- x = Individual observation
- x̄ = Arithmetic mean
- n = Number of observations

### Algorithm

**Input:** A list of numerical observations.

**Output:** Mean absolute deviation.

1. Check whether the input list is empty.
2. Calculate the arithmetic mean:
   - Add all observations.
   - Count the number of observations.
   - Divide the sum by the number of observations.
3. Create an empty list to store absolute deviations.
4. For each observation:
   - Subtract the mean from the observation.
   - Calculate the absolute value of the difference.
   - Store the result in the absolute deviation list.
5. Add all absolute deviations.
6. Divide their sum by the number of observations.
7. Return the result.

### Python Implementation

```python
def mean_absolute_deviation(data):
    if len(data) == 0:
        raise ValueError("The dataset cannot be empty.")

    mean = sum(data) / len(data)

    absolute_deviation = []

    for value in data:
        absolute_deviation.append(abs(value - mean))

    return sum(absolute_deviation) / len(data)
```

---

## 6. Variance

### Mathematical Idea

Variance measures dispersion by calculating the average squared deviation of observations from their arithmetic mean.

There are two types of variance:

**Population variance:**

σ² = Σ(x − μ)² / N

**Sample variance:**

s² = Σ(x − x̄)² / (n − 1)

### Algorithm

**Input:** A list of numerical observations.

**Output:** Population variance or sample variance.

1. Check whether the dataset contains the required number of observations.
2. Calculate the arithmetic mean.
3. Create an empty list to store squared deviations.
4. For each observation:
   - Subtract the mean from the observation.
   - Multiply the difference by itself.
   - Store the squared deviation.
5. Add all squared deviations.
6. For population variance, divide the sum by N.
7. For sample variance, divide the sum by n − 1.
8. Return the result.

### Python Implementation

#### A. Population Variance

```python
def population_variance(data):
    if len(data) == 0:
        raise ValueError("The dataset cannot be empty.")

    mean = sum(data) / len(data)

    deviation_square = []

    for value in data:
        deviation_square.append((value - mean) ** 2)

    return sum(deviation_square) / len(data)
```

#### B. Sample Variance

```python
def sample_variance(data):
    if len(data) < 2:
        raise ValueError("Sample variance requires at least two observations.")

    mean = sum(data) / len(data)

    deviation_square = []

    for value in data:
        deviation_square.append((value - mean) ** 2)

    return sum(deviation_square) / (len(data) - 1)
```

---

## 7. Standard Deviation

### Mathematical Idea

Standard deviation is the positive square root of variance. It measures dispersion in the original measurement units.

**Population standard deviation:**

σ = √σ²

**Sample standard deviation:**

s = √s²

### Algorithm

**Input:** A list of numerical observations.

**Output:** Population standard deviation or sample standard deviation.

1. Calculate the corresponding variance.
2. Find the positive square root of the variance.
3. Return the result.

### Python Implementation

#### A. Population Standard Deviation

```python
def population_standard_deviation(data):
    variance = population_variance(data)

    return variance ** 0.5
```

#### B. Sample Standard Deviation

```python
def sample_standard_deviation(data):
    variance = sample_variance(data)

    return variance ** 0.5
```

---

## 8. Coefficient of Variation (CV)

### Mathematical Idea

The coefficient of variation measures relative dispersion by comparing standard deviation with the arithmetic mean.

**Population CV:**

CV = (σ / μ) × 100%

**Sample CV:**

CV = (s / x̄) × 100%

### Algorithm

**Input:** A list of numerical observations.

**Output:** Population coefficient of variation or sample coefficient of variation.

1. Check whether the dataset is empty.
2. Calculate the arithmetic mean.
3. Check whether the mean is zero.
4. Calculate the corresponding standard deviation.
5. Divide the standard deviation by the mean.
6. Multiply the result by 100.
7. Return the result.

### Python Implementation

#### A. Population CV

```python
def population_cv(data):
    if len(data) == 0:
        raise ValueError("The dataset cannot be empty.")

    mean = sum(data) / len(data)

    if mean == 0:
        raise ValueError("CV is undefined when the mean is zero.")

    std = population_standard_deviation(data)

    return (std / mean) * 100
```

#### B. Sample CV

```python
def sample_cv(data):
    if len(data) < 2:
        raise ValueError("Sample CV requires at least two observations.")

    mean = sum(data) / len(data)

    if mean == 0:
        raise ValueError("CV is undefined when the mean is zero.")

    std = sample_standard_deviation(data)

    return (std / mean) * 100
```

**Note:** CV is most meaningful for ratio-scale data with a meaningful, nonzero mean. Its interpretation is generally unsuitable for measurements such as Celsius temperature.

---

## 9. Average Function

The arithmetic mean is required by several measures of dispersion. Therefore, a separate function can be created and reused.

### Mathematical Idea

Mean = Sum of observations / Number of observations

### Algorithm

**Input:** A list of numerical observations.

**Output:** Arithmetic mean.

1. Check whether the dataset is empty.
2. Calculate the sum of observations.
3. Count the observations.
4. Divide the sum by the number of observations.
5. Return the result.

### Python Implementation

```python
def average(data):
    if len(data) == 0:
        raise ValueError("The dataset cannot be empty.")

    return sum(data) / len(data)
```

---

## 10. Practical Application: Comparing Two Datasets

### Problem Description

Consider the examination scores of two classes:

- Class A = [60, 65, 70, 75, 80]
- Class B = [30, 50, 70, 90, 110]

Compare their measures of dispersion and determine which class has more consistent scores.

### Python Implementation

```python
import pandas as pd

# Examination scores
class_A = [60, 65, 70, 75, 80]
class_B = [30, 50, 70, 90, 110]

# Quartile values under the median-of-halves convention
Q1_A, Q3_A = 62.5, 77.5
Q1_B, Q3_B = 40, 100

# Calculate and organize the statistical measures
output = pd.DataFrame({
    "Range": [
        data_range(class_A),
        data_range(class_B)
    ],

    "IQR": [
        interquartile_range(Q1_A, Q3_A),
        interquartile_range(Q1_B, Q3_B)
    ],

    "QD": [
        quartile_deviation(Q1_A, Q3_A),
        quartile_deviation(Q1_B, Q3_B)
    ],

    "MAD": [
        mean_absolute_deviation(class_A),
        mean_absolute_deviation(class_B)
    ],

    "Population Variance": [
        population_variance(class_A),
        population_variance(class_B)
    ],

    "Sample Variance": [
        sample_variance(class_A),
        sample_variance(class_B)
    ],

    "Population SD": [
        population_standard_deviation(class_A),
        population_standard_deviation(class_B)
    ],

    "Sample SD": [
        sample_standard_deviation(class_A),
        sample_standard_deviation(class_B)
    ],

    "Population CV (%)": [
        population_cv(class_A),
        population_cv(class_B)
    ],

    "Sample CV (%)": [
        sample_cv(class_A),
        sample_cv(class_B)
    ],

    "Mean": [
        average(class_A),
        average(class_B)
    ]
}, index=["Class A", "Class B"])

# Display the comparison
print(output.round(2))
```

### Expected Output

| Measure | Class A | Class B |
|---|---:|---:|
| Range | 20 | 80 |
| IQR | 15 | 60 |
| QD | 7.5 | 30 |
| MAD | 6 | 24 |
| Population Variance | 50 | 800 |
| Sample Variance | 62.5 | 1000 |
| Population SD | 7.07 | 28.28 |
| Sample SD | 7.91 | 31.62 |
| Population CV (%) | 10.10 | 40.41 |
| Sample CV (%) | 11.30 | 45.18 |
| Mean | 70 | 70 |

### Interpretation

Both classes have the same arithmetic mean of 70. However, their measures of dispersion are different.

Class A has smaller values for all the displayed measures of dispersion. This indicates that its examination scores are more closely concentrated around the mean.

Class B has greater variability, meaning its scores are more widely spread.

Therefore, **Class A has more consistent examination scores than Class B.**


