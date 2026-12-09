# Part VII: Introduction to Statistical Inference — Algorithms and Python Implementation

## Introduction

This document presents algorithms and Python implementations of selected concepts in statistical inference.

The following topics are covered:

1. Simulation of Sampling Variability
2. Standard Error of the Sample Mean
3. Point Estimation of a Population Proportion
4. Confidence Interval for a Population Mean
5. Hypothesis Testing Decision

Since the calculations of the mean and standard deviation were already covered in previous parts, NumPy is used to perform these calculations where necessary.

### Required Libraries

```python
import random as rd
import numpy as np
import matplotlib.pyplot as plt
```

---

## 1. Simulation of Sampling Variability

### Algorithm

**Input:** Population data, sample size, and number of repetitions.

**Output:** Sample means and their distribution using a histogram.

1. Accept population data, sample size, and number of repetitions.
2. Randomly select a sample from the population in each repetition.
3. Calculate the sample mean.
4. Store all calculated sample means.
5. Display their distribution using a histogram.

### Python Implementation

```python
def simulate_sampling_means(data, sample_size, repetitions):
    # Validate inputs
    if sample_size <= 0 or sample_size > len(data):
        raise ValueError("Invalid sample size")

    if repetitions <= 0:
        raise ValueError("Repetitions must be positive")

    # Store the means of repeatedly selected samples
    sample_means = []

    for _ in range(repetitions):
        sample = rd.sample(list(data), sample_size)
        sample_mean = np.mean(sample)
        sample_means.append(sample_mean)

    # Display the distribution of sample means
    plt.hist(sample_means)
    plt.xlabel("Sample Mean")
    plt.ylabel("Frequency")
    plt.title("Distribution of Sample Means")
    plt.show()

    return sample_means


# Example
data = [i for i in range(1, 5000)]

simulate_sampling_means(
    data,
    sample_size=200,
    repetitions=1000
)
```

---

## 2. Standard Error of the Sample Mean

### Algorithm

**Input:** Sample dataset.

**Output:** Estimated standard error.

1. Accept sample dataset.
2. Determine sample size.
3. Calculate sample standard deviation.
4. Divide the standard deviation by the square root of sample size.
5. Return the standard error.

### Python Implementation

```python
def standard_error(sample_data):
    # Validate sample size
    if len(sample_data) < 2:
        raise ValueError("At least two observations are required")

    sample_size = len(sample_data)

    # Calculate sample standard deviation
    sample_std = np.std(sample_data, ddof=1)

    # Calculate standard error
    std_error = sample_std / np.sqrt(sample_size)

    return std_error


# Example
sample_data = [rd.randint(1, 500) for _ in range(200)]

standard_error(sample_data)
```

**Note:** `ddof=1` ensures that NumPy calculates the sample standard deviation using n − 1 in the denominator.

---

## 3. Point Estimation of a Population Proportion

### Algorithm

**Input:** Number of observations with the characteristic of interest (x) and sample size (n).

**Output:** Sample proportion and percentage.

1. Accept x and n.
2. Validate the input values.
3. Divide x by n.
4. Calculate the percentage.
5. Return the proportion and percentage.

### Python Implementation

```python
def estimate_proportion(x, n):
    # Validate inputs
    if not isinstance(x, (int, np.integer)) or isinstance(x, (bool, np.bool_)):
        raise ValueError("x must be a non-negative integer")

    if not isinstance(n, (int, np.integer)) or isinstance(n, (bool, np.bool_)):
        raise ValueError("n must be a positive integer")

    if n <= 0 or x < 0 or x > n:
        raise ValueError("Invalid values of x and n")

    # Calculate sample proportion
    sample_proportion = x / n

    # Convert proportion into percentage
    percentage = sample_proportion * 100

    return sample_proportion, percentage


# Example
estimate_proportion(120, 200)
```

**Output:**

```python
(0.6, 60.0)
```

---

## 4. Confidence Interval for a Population Mean

### Algorithm

**Input:** Sample dataset and critical value.

**Output:** Lower and upper confidence limits.

1. Accept sample dataset and critical value.
2. Calculate sample mean.
3. Calculate standard error.
4. Calculate margin of error:

   Margin of Error = Critical Value × Standard Error

5. Calculate lower limit:

   Lower Limit = Sample Mean − Margin of Error

6. Calculate upper limit:

   Upper Limit = Sample Mean + Margin of Error

7. Return the confidence interval.

### Python Implementation

```python
def confidence_interval_mean(sample_data, critical_value):
    # Validate inputs
    if len(sample_data) < 2:
        raise ValueError("At least two observations are required")

    if critical_value <= 0:
        raise ValueError("Critical value must be positive")

    # Calculate sample mean
    sample_mean = np.mean(sample_data)

    # Reuse the standard error function
    std_err = standard_error(sample_data)

    # Calculate margin of error
    margin_of_error = critical_value * std_err

    # Determine confidence interval limits
    lower_limit = sample_mean - margin_of_error
    upper_limit = sample_mean + margin_of_error

    return lower_limit, upper_limit


# Example
sample_data = [rd.randint(1, 500) for _ in range(100)]

confidence_interval_mean(sample_data, 1.984)
```

**Note:** The critical value must be appropriate for the confidence level and statistical procedure. For example, when the population standard deviation is unknown and estimated using the sample standard deviation, a t-critical value is generally appropriate under the usual one-sample t-interval assumptions.

---

## 5. Hypothesis Testing Decision

### Algorithm

**Input:** P-value and significance level.

**Output:** Statistical decision.

1. Accept p-value and significance level.
2. Validate the input values.
3. Compare the p-value with the significance level.
4. If p-value ≤ significance level, reject H₀.
5. Otherwise, fail to reject H₀.
6. Return the decision.

### Python Implementation

```python
def hypothesis_test_decision(p_value, significance_level):
    # Validate inputs
    if not 0 <= p_value <= 1:
        raise ValueError("P-value must be between 0 and 1")

    if not 0 < significance_level < 1:
        raise ValueError("Significance level must be between 0 and 1")

    # Make statistical decision
    if p_value <= significance_level:
        return "Reject H0"
    else:
        return "Fail to reject H0"


# Example
hypothesis_test_decision(0.03, 0.05)
```

**Output:**

```python
'Reject H0'
```

---

## 6. Common Programming Mistakes

1. Using too few repetitions when simulating sampling variability can produce an uninformative distribution.
2. Using the population standard deviation instead of the sample standard deviation when estimating standard error.
3. Accepting invalid values when calculating a sample proportion.
4. Using an inappropriate critical value when constructing a confidence interval.
5. Using `<` instead of `<=` in the hypothesis-testing decision rule.
6. Rewriting functions that have already been implemented in previous parts instead of reusing them.

---

## 7. Formula Summary

| Concept | Formula |
|---|---|
| Sample Proportion | p̂ = x/n |
| Estimated Standard Error | SE(x̄) = s/√n |
| Margin of Error | ME = Critical Value × SE |
| Confidence Interval | x̄ ± ME |
| Hypothesis Testing Decision | Reject H₀ if p-value ≤ α |

---

## 8. Conclusion

In this part, we implemented selected statistical inference concepts using Python.

The implementations demonstrate how programming can be used to simulate sampling variability, calculate standard errors, estimate population proportions, construct confidence intervals, and make hypothesis-testing decisions.
