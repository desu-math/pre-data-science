# Algorithms for Measures of Central Tendency

## 1. Introduction

This document presents step-by-step algorithms for calculating measures of central tendency. These algorithms translate the statistical formulas into logical procedures that can be implemented using Python.

The following measures are covered:

1. Arithmetic Mean
2. Mean Using Frequency
3. Mean for Grouped Data
4. Weighted Mean
5. Median for Ungrouped Data
6. Median for Frequency Data
7. Median for Grouped Data
8. Mode for Ungrouped Data
9. Mode for Discrete Frequency Data
10. Mode for Grouped Data

---

## 2. Arithmetic Mean

**Input:** A list of numerical observations.

**Output:** Arithmetic mean.

**Algorithm:**

1. Check whether the dataset contains observations.
2. Initialize the sum of observations to zero.
3. Add all observations to calculate their total.
4. Count the total number of observations.
5. Divide the sum of observations by their total number.
6. Display the arithmetic mean.

**Mathematical formula:**

Mean = Σx / n

---

## 3. Mean Using Frequency

**Input:** Observed values and their corresponding frequencies.

**Output:** Arithmetic mean of frequency data.

**Algorithm:**

1. Check whether the values and frequencies have equal lengths.
2. Initialize the sum of value-frequency products to zero.
3. Multiply each observation by its corresponding frequency.
4. Add all the products to calculate Σfx.
5. Calculate the sum of all frequencies, Σf.
6. Divide Σfx by Σf.
7. Display the arithmetic mean.

**Mathematical formula:**

Mean = Σfx / Σf

---

## 4. Mean for Grouped Data

**Input:** Lower class limits, upper class limits, and corresponding frequencies.

**Output:** Estimated arithmetic mean of grouped data.

**Algorithm:**

1. Calculate the midpoint of each class using:

   Midpoint = (Lower limit + Upper limit) / 2

2. Multiply each midpoint by its corresponding frequency.
3. Add all midpoint-frequency products to calculate Σfm.
4. Calculate the sum of all frequencies, Σf.
5. Divide Σfm by Σf.
6. Display the estimated arithmetic mean.

**Mathematical formula:**

Mean = Σfm / Σf

Where m represents the midpoint of each class.

---

## 5. Weighted Mean

**Input:** Numerical observations and their corresponding weights.

**Output:** Weighted mean.

**Algorithm:**

1. Check whether the observations and weights have equal lengths.
2. Multiply each observation by its corresponding weight.
3. Calculate the sum of all weighted observations, Σwx.
4. Calculate the sum of all weights, Σw.
5. Divide Σwx by Σw.
6. Display the weighted mean.

**Mathematical formula:**

Weighted Mean = Σwx / Σw

---

## 6. Median for Ungrouped Data

**Input:** A list of numerical observations.

**Output:** Median.

**Algorithm:**

1. Check whether the dataset contains observations.
2. Arrange the observations in ascending order.
3. Count the total number of observations, n.
4. Check whether n is odd or even.

   **If n is odd:**
   - Find the observation at position (n + 1) / 2.

   **If n is even:**
   - Find the observations at positions n / 2 and (n / 2) + 1.
   - Calculate their arithmetic mean.

5. Display the median.

**Mathematical formulas:**

For odd n:

Median = Observation at position (n + 1) / 2

For even n:

Median = [Observation at position n/2 + Observation at position (n/2 + 1)] / 2

---

## 7. Median for Frequency Data

**Input:** Observed values arranged in ascending order and their corresponding frequencies.

**Output:** Median.

**Algorithm:**

1. Check whether the values and frequencies have equal lengths.
2. Calculate the cumulative frequency for each observation.
3. Calculate the total frequency, N.
4. Determine the middle position or positions.

   **If N is odd:**
   - Find the observation at position (N + 1) / 2 using cumulative frequency.

   **If N is even:**
   - Find the observations at positions N / 2 and (N / 2) + 1 using cumulative frequency.
   - Calculate their arithmetic mean.

5. Display the median.

**Important:** Cumulative frequency helps identify the required observation without expanding the frequency table into a complete list of repeated observations.

---

## 8. Median for Grouped Data

**Input:** Lower class limits, upper class limits, and corresponding frequencies.

**Output:** Estimated median.

**Algorithm:**

1. Calculate the total frequency, N.
2. Calculate N / 2.
3. Calculate the less-than cumulative frequency.
4. Identify the median class: the first class whose cumulative frequency is greater than or equal to N / 2.
5. Identify the cumulative frequency before the median class, CF.
6. Determine the lower class boundary of the median class, L.
7. Calculate the class width, h.
8. Identify the frequency of the median class, f.
9. Substitute the values into the grouped median formula.
10. Display the estimated median.

**Mathematical formula:**

Median = L + [(N/2 − CF) / f] × h

---

## 9. Mode for Ungrouped Data

**Input:** A list of observations.

**Output:** Mode or modes, or "No mode".

**Algorithm:**

1. Identify all distinct values in the dataset.
2. Calculate the frequency of each distinct value.
3. Find the maximum frequency.
4. Find the minimum frequency.
5. If all distinct values have equal frequencies, display "No mode".
6. Otherwise, identify all values whose frequencies equal the maximum frequency.
7. Display the identified mode or modes.

**Note:** A dataset may have one mode, multiple modes, or no mode. In this project, when all distinct values have equal frequencies, we report no mode.

---

## 10. Mode for Discrete Frequency Data

**Input:** Observed values and their corresponding frequencies.

**Output:** Mode or modes, or "No mode".

**Algorithm:**

1. Check whether the values and frequencies have equal lengths.
2. Find the maximum frequency.
3. Find the minimum frequency.
4. If all frequencies are equal, display "No mode".
5. Otherwise, identify all observations whose frequencies equal the maximum frequency.
6. Display the mode or modes.

---

## 11. Mode for Grouped Data

**Input:** Lower class limits, upper class limits, and corresponding frequencies.

**Output:** Estimated mode.

**Algorithm:**

1. Identify the modal class, which has the highest frequency.
2. Find the frequency of the modal class, f₁.
3. Find the frequency of the preceding class, f₀.
4. Find the frequency of the following class, f₂.
5. Determine the lower class boundary of the modal class, L.
6. Calculate the class width, h.
7. Substitute the values into the grouped mode formula.
8. Display the estimated mode.

**Mathematical formula:**

Mode = L + [(f₁ − f₀) / (2f₁ − f₀ − f₂)] × h
