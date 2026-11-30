# Part IV: Measures of Dispersion

## 1. Introduction

Have you ever wondered why two classes can have the same average examination score but perform very differently? Or why two businesses with the same average monthly sales may face different levels of uncertainty?

The answer lies in **Measures of Dispersion**.

Measures of central tendency help us understand the center of a dataset. However, they do not tell us how closely the observations are grouped around that center or how widely they are spread.

Measures of dispersion describe the variability or spread of observations within a dataset. They help us understand consistency, uncertainty, and differences between datasets.

In Data Science, measures of dispersion are important because data scientists use them to understand data variability, identify unusual observations, compare datasets, and prepare data for analytical models.

This part introduces the major measures of dispersion and explains how they are calculated, interpreted, and applied.

## 2. Table of Contents

1. [Learning Objectives](#3-learning-objectives)
2. [Introduction to Measures of Dispersion](#4-introduction-to-measures-of-dispersion)
3. [Range](#5-range)
4. [Interquartile Range and Quartile Deviation](#6-interquartile-range-and-quartile-deviation)
5. [Mean Absolute Deviation](#7-mean-absolute-deviation)
6. [Variance](#8-variance)
7. [Standard Deviation](#9-standard-deviation)
8. [Coefficient of Variation](#10-coefficient-of-variation)
9. [Choosing an Appropriate Measure of Dispersion](#11-choosing-an-appropriate-measure-of-dispersion)
10. [Importance of Measures of Dispersion in Data Science](#12-importance-of-measures-of-dispersion-in-data-science)
11. [Common Mistakes and Important Distinctions](#13-common-mistakes-and-important-distinctions)
12. [Summary of Important Concepts](#14-summary-of-important-concepts)
13. [Practice Questions with Solutions](#15-practice-questions-with-solutions)
14. [Conclusion](#16-conclusion)

---

## 3. Learning Objectives

After studying this part, you should be able to:

- Define measures of dispersion and explain their importance.
- Calculate and interpret the range of a dataset.
- Explain and calculate the interquartile range and quartile deviation.
- Understand the concept of mean absolute deviation.
- Calculate population and sample variance.
- Distinguish between population variance and sample variance.
- Calculate and interpret standard deviation.
- Explain the relationship between variance and standard deviation.
- Calculate and interpret the coefficient of variation.
- Choose an appropriate measure of dispersion for a given dataset.
- Understand the importance of dispersion in Data Science.

---

## 4. Introduction to Measures of Dispersion

### 4.1 What Is Dispersion?

**Dispersion** refers to the extent to which observations in a dataset are spread out or scattered.

Measures of dispersion are statistical methods used to describe the variability of observations.

To understand why dispersion is important, consider the examination scores of two classes:

**Class A:**

60, 65, 70, 75, 80

**Class B:**

30, 50, 70, 90, 110

Both classes have the same arithmetic mean:

Mean of Class A = 70

Mean of Class B = 70

Although their averages are equal, their scores are distributed differently.

- In Class A, the scores are relatively close to the mean.
- In Class B, the scores are more widely spread.

Therefore, the arithmetic mean alone cannot describe the complete behavior of these datasets.

We need measures of dispersion to understand their variability.

### 4.2 Importance of Measures of Dispersion

Measures of dispersion help us:

1. **Understand Variability:** Determine whether observations are close together or widely spread.
2. **Compare Consistency:** Identify which dataset has more consistent observations.
3. **Measure Uncertainty:** Understand the degree of variation in business, financial, and other measurements.
4. **Compare Different Datasets:** Examine differences in variability between groups.
5. **Support Decision-Making:** Make decisions using both the center and spread of data.

### 4.3 Types of Measures of Dispersion

The major measures of dispersion covered in this part are:

| Measure | Main Idea |
|---|---|
| Range | Difference between the maximum and minimum values. |
| Interquartile Range (IQR) | Spread of the middle 50% of observations. |
| Quartile Deviation (QD) | Half of the interquartile range. |
| Mean Absolute Deviation (MAD) | Average absolute deviation from the mean. |
| Variance | Average squared deviation from the mean, with the appropriate population or sample denominator. |
| Standard Deviation (SD) | Square root of the variance. |
| Coefficient of Variation (CV) | Standard deviation expressed relative to the mean. |

These measures describe variability from different perspectives. Therefore, understanding their differences helps us select the most appropriate one.

---

## 5. Range

### 5.1 What Is Range?

The **range** is the simplest measure of dispersion. It measures the difference between the largest and smallest observations in a dataset.

In other words, it describes the total distance covered by the observations from the minimum value to the maximum value.

The formula is:

Range = Maximum Value − Minimum Value

### 5.2 Worked Example

Consider the following examination scores:

10, 15, 20, 25, 30, 35, 40

Step 1: Identify the maximum value.

Maximum = 40

Step 2: Identify the minimum value.

Minimum = 10

Step 3: Calculate the range.

Range = 40 − 10

**Range = 30**

Therefore, the difference between the highest and lowest observations is 30.

### 5.3 Advantages and Limitations of Range

**Advantages:**

- Simple to understand and calculate.
- Requires only the maximum and minimum values.
- Provides a quick description of the total spread.

**Limitations:**

- Uses only two observations.
- Ignores the distribution of the remaining observations.
- Is highly sensitive to extreme values or outliers.

**Example:**

Consider two datasets:

Dataset A: 10, 20, 30, 40, 50

Dataset B: 10, 20, 30, 40, 100

Range of A = 50 − 10 = 40

Range of B = 100 − 10 = 90

The second dataset has a larger range because its maximum value is much higher.

This demonstrates that an extreme observation can substantially affect the range.

### 5.4 Applications of Range

Range can be useful when we need a quick understanding of the total spread of observations.

Examples include:

- Comparing the highest and lowest examination scores.
- Measuring daily temperature variation.
- Examining the difference between minimum and maximum monthly sales.
- Identifying the overall variation in production measurements.

However, because it depends only on two observations, it should not always be used as the only measure of dispersion.

---

## 6. Interquartile Range and Quartile Deviation

### 6.1 What Are Quartiles?

Quartiles divide an ordered dataset into four parts, each containing approximately 25% of the observations.

The three main quartiles are:

- **First Quartile (Q1):** The value below which approximately 25% of the observations lie.
- **Second Quartile (Q2):** The median, which divides the dataset into two equal parts.
- **Third Quartile (Q3):** The value below which approximately 75% of the observations lie.

The detailed methods of calculating quartiles will be discussed in Part V: Measures of Position and Distribution.

### 6.2 What Is Interquartile Range?

The **Interquartile Range (IQR)** measures the spread of the middle 50% of observations.

It is calculated as the difference between the third and first quartiles.

Formula:

IQR = Q3 − Q1

Unlike the range, which depends on the minimum and maximum values, the IQR focuses on the central half of the dataset.

Therefore, it is less affected by extreme observations.

### 6.3 Worked Example

Consider the following ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Using the median-of-halves method:

Step 1: Identify the median.

Q2 = 50

Step 2: Calculate the first quartile.

Lower half = 10, 20, 30, 40

Q1 = (20 + 30) / 2 = 25

Step 3: Calculate the third quartile.

Upper half = 60, 70, 80, 90

Q3 = (70 + 80) / 2 = 75

Step 4: Calculate the interquartile range.

IQR = Q3 − Q1

IQR = 75 − 25

**IQR = 50**

Therefore, the middle 50% of the observations are spread across an interval of 50.

**Note:** Different statistical conventions may produce slightly different quartile values for the same dataset. The quartile calculation method should be stated or followed consistently.

### 6.4 What Is Quartile Deviation?

The **Quartile Deviation (QD)**, also called the semi-interquartile range, is half of the interquartile range.

It measures half the spread of the middle 50% of observations.

Formula:

QD = (Q3 − Q1) / 2

Since:

IQR = Q3 − Q1

We can also write:

QD = IQR / 2

Using the previous example:

QD = 50 / 2

**QD = 25**

### 6.5 Advantages and Limitations of IQR

**Advantages:**

- Focuses on the middle 50% of observations.
- Less affected by extreme values.
- Useful for datasets containing outliers.
- Suitable for describing the spread of skewed data.

**Limitations:**

- Does not describe the spread of all observations.
- Ignores the lowest 25% and highest 25% of observations.
- Requires quartile calculations.

### 6.6 Applications of IQR and QD

IQR and QD are useful when the dataset contains extreme observations or when the middle portion of the distribution is more important.

For example:

- Comparing household incomes when a few individuals have exceptionally high incomes.
- Studying examination scores when some students have unusually high or low scores.
- Describing the variability of business transactions.
- Identifying potential outliers in a dataset.

---

## 7. Mean Absolute Deviation

### 7.1 What Is Mean Absolute Deviation?

The **Mean Absolute Deviation (MAD)** measures the average absolute distance of observations from their arithmetic mean.

To understand this measure, consider the following dataset:

60, 65, 70, 75, 80

The mean is:

Mean = (60 + 65 + 70 + 75 + 80) / 5

Mean = 350 / 5

Mean = 70

Now, calculate the deviations of each observation from the mean:

| Observation (x) | Deviation (x − Mean) |
|---:|---:|
| 60 | -10 |
| 65 | -5 |
| 70 | 0 |
| 75 | 5 |
| 80 | 10 |
| **Total** | **0** |

Notice that the sum of the deviations is zero.

This happens because observations below the mean produce negative deviations, while observations above the mean produce positive deviations.

If we simply calculate their average, the positive and negative deviations cancel each other.

To prevent this cancellation, we take the absolute value of each deviation.

### 7.2 Formula for Mean Absolute Deviation

For a population:

MAD = Σ|x − μ| / N

For a sample:

MAD = Σ|x − x̄| / n

Where:

- x = Individual observation.
- μ = Population mean.
- x̄ = Sample mean.
- N = Population size.
- n = Sample size.
- | | = Absolute value.

### 7.3 Worked Example

Consider the dataset:

60, 65, 70, 75, 80

We already calculated the mean:

Mean = 70

Step 1: Calculate the deviations.

- 60 − 70 = -10
- 65 − 70 = -5
- 70 − 70 = 0
- 75 − 70 = 5
- 80 − 70 = 10

Step 2: Take the absolute values.

| Observation (x) | Deviation | Absolute Deviation |
|---:|---:|---:|
| 60 | -10 | 10 |
| 65 | -5 | 5 |
| 70 | 0 | 0 |
| 75 | 5 | 5 |
| 80 | 10 | 10 |
| **Total** | **0** | **30** |

Step 3: Calculate the mean absolute deviation.

MAD = 30 / 5

**MAD = 6**

Therefore, the average absolute distance of the observations from their mean is 6.

### 7.4 Advantages and Limitations of MAD

**Advantages:**

- Easy to understand and interpret.
- Uses all observations.
- Expressed in the same units as the original data.
- Avoids cancellation of positive and negative deviations.

**Limitations:**

- Less convenient for some mathematical and statistical procedures than variance.
- Can still be affected by extreme observations because it uses distances from the mean.

**Important:** In this part, MAD refers to the mean absolute deviation calculated around the arithmetic mean. Some textbooks also use the term MAD for median absolute deviation, which is a different measure.

---

## 8. Variance

### 8.1 What Is Variance?

**Variance** is a measure of dispersion that describes the average squared deviation of observations from their arithmetic mean.

In the previous section, we used absolute values to prevent positive and negative deviations from cancelling each other.

Variance solves the same cancellation problem by squaring the deviations.

Squaring also gives greater weight to observations that are farther from the mean.

To understand this, consider:

- A deviation of 2 becomes 2² = 4.
- A deviation of 5 becomes 5² = 25.
- A deviation of 10 becomes 10² = 100.

Therefore, larger deviations contribute more to the variance.

### 8.2 Population Variance

When we have information about every member of a population, we calculate population variance.

Formula:

σ² = Σ(x − μ)² / N

Where:

- σ² = Population variance.
- x = Individual observation.
- μ = Population mean.
- N = Population size.

### 8.3 Sample Variance

When we have information from a sample and want to estimate the population variance, we calculate sample variance.

Formula:

s² = Σ(x − x̄)² / (n − 1)

Where:

- s² = Sample variance.
- x = Individual observation.
- x̄ = Sample mean.
- n = Sample size.

### 8.4 Why Does Sample Variance Use n − 1?

This is an important distinction between population and sample variance.

When we calculate the sample mean, we use the same sample observations to determine their center.

Because the sample mean is calculated from those observations, the deviations around it tend to be smaller than the deviations around the unknown population mean.

Consequently, dividing the sum of squared deviations by n tends to underestimate the population variance.

Dividing by n − 1 corrects this tendency under the usual random-sampling assumptions.

This adjustment is called **Bessel's correction**.

Therefore:

- Population variance uses N.
- Sample variance uses n − 1.

### 8.5 Worked Example

Consider the dataset:

60, 65, 70, 75, 80

Step 1: Calculate the mean.

Mean = 70

Step 2: Calculate the deviations and their squares.

| Observation (x) | Deviation (x − Mean) | Squared Deviation |
|---:|---:|---:|
| 60 | -10 | 100 |
| 65 | -5 | 25 |
| 70 | 0 | 0 |
| 75 | 5 | 25 |
| 80 | 10 | 100 |
| **Total** | **0** | **250** |

Step 3: Calculate population variance.

σ² = 250 / 5

**σ² = 50**

Step 4: Calculate sample variance.

s² = 250 / (5 − 1)

s² = 250 / 4

**s² = 62.5**

Therefore:

- Population variance = 50.
- Sample variance = 62.5.

The difference comes from the denominator used in each calculation.

### 8.6 Interpretation of Variance

A larger variance indicates that observations are generally more spread out around their mean.

A smaller variance indicates that observations are generally closer to their mean.

However, variance is expressed in squared units.

For example, if the original observations are measured in Birr, the variance is expressed in Birr squared.

This makes variance less intuitive to interpret directly, which is why standard deviation is commonly used alongside it.

---

## 9. Standard Deviation

### 9.1 What Is Standard Deviation?

**Standard Deviation (SD)** is the positive square root of variance.

It measures the spread of observations around their arithmetic mean.

Formula for population standard deviation:

σ = √σ²

Formula for sample standard deviation:

s = √s²

Where:

- σ = Population standard deviation.
- s = Sample standard deviation.
- σ² = Population variance.
- s² = Sample variance.

### 9.2 Why Do We Take the Square Root of Variance?

Variance is calculated using squared deviations.

As a result, it is expressed in squared units rather than the original measurement units.

For example:

- If observations are measured in centimeters, variance is measured in square centimeters.
- If observations are measured in Birr, variance is measured in Birr squared.

Taking the square root returns the measure to the original unit.

Therefore, standard deviation is generally easier to interpret than variance.

### 9.3 Worked Example

Consider the same dataset:

60, 65, 70, 75, 80

From the previous section:

Population variance = 50

Sample variance = 62.5

Step 1: Calculate population standard deviation.

σ = √50

**σ ≈ 7.07**

Step 2: Calculate sample standard deviation.

s = √62.5

**s ≈ 7.91**

Therefore:

- Population standard deviation ≈ 7.07.
- Sample standard deviation ≈ 7.91.

### 9.4 Comparing Standard Deviations

Recall the two datasets introduced earlier:

**Class A:**

60, 65, 70, 75, 80

**Class B:**

30, 50, 70, 90, 110

Both datasets have a mean of 70.

Their population variances and standard deviations are:

| Measure | Class A | Class B |
|---|---:|---:|
| Mean | 70 | 70 |
| Population Variance | 50 | 800 |
| Population Standard Deviation | 7.07 | 28.28 |

Class B has a much larger standard deviation.

This means its observations are more widely spread around the mean than those of Class A.

Therefore, although both classes have the same average score, Class A has more consistent observations.

### 9.5 Interpretation of Standard Deviation

- **Small standard deviation:** Observations are relatively close to the mean.
- **Large standard deviation:** Observations are relatively far from the mean.
- **Zero standard deviation:** All observations have the same value.

**Important:** Standard deviation is not simply the average absolute distance from the mean. It is the square root of the average squared deviations, using the appropriate population or sample denominator.

### 9.6 Applications of Standard Deviation

Standard deviation is widely used in statistical analysis.

Examples include:

- Comparing the consistency of examination scores.
- Measuring variability in monthly business sales.
- Examining variation in investment returns.
- Understanding the spread of measurements.
- Preparing and evaluating statistical models.

---

## 10. Coefficient of Variation

### 10.1 What Is Coefficient of Variation?

The **Coefficient of Variation (CV)** is a relative measure of dispersion that expresses the standard deviation as a percentage of the arithmetic mean.

Unlike range, variance, and standard deviation, which describe absolute variability, CV describes variability relative to the size of the mean.

Formula for population:

CV = (σ / μ) × 100%

Formula for sample:

CV = (s / x̄) × 100%

Where:

- σ = Population standard deviation.
- μ = Population mean.
- s = Sample standard deviation.
- x̄ = Sample mean.

### 10.2 Why Do We Need Coefficient of Variation?

Consider two companies:

**Company A:**

- Average monthly sales = 100,000 ETB.
- Standard deviation = 10,000 ETB.

**Company B:**

- Average monthly sales = 10,000 ETB.
- Standard deviation = 2,000 ETB.

If we compare only their standard deviations:

- Company A = 10,000 ETB.
- Company B = 2,000 ETB.

Company A has the larger absolute standard deviation.

However, their average sales are also very different.

We therefore need a relative measure to compare their variability fairly.

### 10.3 Worked Example

Step 1: Calculate the coefficient of variation for Company A.

CV(A) = (10,000 / 100,000) × 100%

**CV(A) = 10%**

Step 2: Calculate the coefficient of variation for Company B.

CV(B) = (2,000 / 10,000) × 100%

**CV(B) = 20%**

Step 3: Compare the results.

Company A has a CV of 10%, while Company B has a CV of 20%.

Therefore, Company B has greater relative variability in its monthly sales.

Although Company A has a larger standard deviation, its sales are more consistent relative to its average sales.

### 10.4 Interpretation of Coefficient of Variation

- **Lower CV:** Less variability relative to the mean.
- **Higher CV:** Greater variability relative to the mean.

CV is particularly useful when comparing datasets with different means or different measurement scales.

### 10.5 Limitations of Coefficient of Variation

CV should be used carefully.

- The mean should be meaningfully different from zero.
- It is most appropriate for ratio-scale data with a meaningful zero.
- It can be misleading when the mean is close to zero.
- It is generally not appropriate for interval-scale measurements such as Celsius temperature because their zero point is arbitrary.

---

## 11. Choosing an Appropriate Measure of Dispersion

Different measures of dispersion provide different information about a dataset.

Therefore, choosing an appropriate measure depends on the nature of the data and the purpose of the analysis.

| Measure | When to Use It |
|---|---|
| Range | When a quick description of the total spread is needed. |
| IQR | When the middle 50% of observations are important or extreme values are present. |
| Quartile Deviation | When a simple measure of the spread around the middle half is needed. |
| MAD | When the average absolute deviation from the mean is required. |
| Variance | When squared deviations are needed for further statistical analysis. |
| Standard Deviation | When the spread around the mean should be expressed in the original measurement units. |
| Coefficient of Variation | When comparing relative variability between datasets with different means or scales. |

### 11.1 Relationship with Measures of Central Tendency

Measures of dispersion should be considered together with measures of central tendency.

For example:

- Mean and standard deviation are commonly used together when the mean is an appropriate measure of center.
- Median and IQR are useful together when data are skewed or contain extreme observations.

This is because the measure of center and the measure of spread should describe the same general characteristics of the distribution.

---

## 12. Importance of Measures of Dispersion in Data Science

Measures of dispersion are important foundations for understanding datasets in Data Science.

They provide information that cannot be obtained from averages alone.

Some important applications include:

### 12.1 Understanding Data Variability

Before applying analytical methods, data scientists examine how observations are distributed.

Measures of dispersion help identify whether a dataset contains consistent or highly variable observations.

### 12.2 Identifying Unusual Observations

The interquartile range can help identify potential outliers.

For example, observations that fall considerably below or above the central portion of a dataset may require further investigation.

### 12.3 Business and Financial Analysis

Businesses use measures of dispersion to examine changes in sales, customer spending, costs, and revenue.

In finance, variability in investment returns is important when studying uncertainty and risk.

### 12.4 Comparing Different Groups

Measures such as standard deviation and coefficient of variation help compare the variability of different groups.

For example, a company may compare the consistency of sales across different branches.

### 12.5 Data Preparation and Machine Learning

Measures of dispersion help data scientists understand the variability of numerical features.

They are also relevant when preparing data for analytical and machine learning models, particularly when examining feature scales and applying standardization methods.

**Example:**

Suppose a bank wants to study the variability of customers' monthly incomes.

The mean describes the average income, while standard deviation describes how widely individual incomes vary around that average.

Both measures provide useful information for understanding the dataset.

---

## 13. Common Mistakes and Important Distinctions

The following distinctions are particularly important when studying measures of dispersion.

| Common Mistake | Correct Understanding |
|---|---|
| Assuming the mean describes the complete dataset. | The mean describes the center, while dispersion describes the spread. |
| Calculating range as minimum minus maximum. | Range = Maximum − Minimum. |
| Assuming range uses all observations. | Range depends only on the minimum and maximum values. |
| Assuming IQR measures the total spread. | IQR measures the spread of the middle 50% of observations. |
| Confusing IQR with quartile deviation. | QD = IQR / 2. |
| Averaging signed deviations from the mean. | Positive and negative deviations cancel; MAD uses absolute deviations. |
| Confusing MAD with variance. | MAD uses absolute deviations, while variance uses squared deviations. |
| Using N for every variance calculation. | Population variance uses N; sample variance uses n − 1. |
| Confusing variance with standard deviation. | Standard deviation is the square root of variance. |
| Assuming standard deviation is the average absolute distance. | Standard deviation is based on squared deviations. |
| Comparing standard deviations without considering different means. | CV can be used to compare relative variability when appropriate. |
| Using CV for measurements with an arbitrary zero. | CV is generally appropriate for ratio-scale data with a meaningful zero. |

---

## 14. Summary of Important Concepts

| Concept | Meaning / Formula |
|---|---|
| Dispersion | The extent to which observations are spread out. |
| Range | Maximum − Minimum |
| First Quartile (Q1) | Value below which approximately 25% of observations lie. |
| Second Quartile (Q2) | Median of the dataset. |
| Third Quartile (Q3) | Value below which approximately 75% of observations lie. |
| Interquartile Range (IQR) | Q3 − Q1 |
| Quartile Deviation (QD) | (Q3 − Q1) / 2 |
| Population MAD | Σ\|x − μ\| / N |
| Sample MAD | Σ\|x − x̄\| / n |
| Population Variance | σ² = Σ(x − μ)² / N |
| Sample Variance | s² = Σ(x − x̄)² / (n − 1) |
| Population Standard Deviation | σ = √σ² |
| Sample Standard Deviation | s = √s² |
| Population CV | (σ / μ) × 100% |
| Sample CV | (s / x̄) × 100% |

---

## 15. Practice Questions with Solutions

These questions are designed to test understanding of the measures of dispersion introduced in this part.

### Question 1: Understanding Dispersion

Two classes have the same average examination score of 70.

Class A has a standard deviation of 5, while Class B has a standard deviation of 20.

a) Which class has greater variability?

b) Which class has more consistent scores?

c) Why is the average alone insufficient to compare the two classes?

**Solution:**

a) Class B has greater variability because its standard deviation is larger.

b) Class A has more consistent scores because its observations are closer to the mean.

c) The average describes the center of a dataset but does not describe how widely observations are spread around that center. Therefore, standard deviation provides additional information.

### Question 2: Range

Consider the following dataset:

12, 15, 18, 22, 25, 30, 35

a) Identify the maximum and minimum values.

b) Calculate the range.

c) Explain one limitation of the range.

**Solution:**

a)

Maximum = 35

Minimum = 12

b)

Range = Maximum − Minimum

Range = 35 − 12

**Range = 23**

c) Range depends only on the maximum and minimum observations. Therefore, an extreme value can significantly affect it.

### Question 3: Interquartile Range

Consider the following ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Using the median-of-halves method:

a) Calculate Q1.

b) Calculate Q3.

c) Calculate the interquartile range.

d) Calculate the quartile deviation.

**Solution:**

a) Lower half:

10, 20, 30, 40

Q1 = (20 + 30) / 2

**Q1 = 25**

b) Upper half:

60, 70, 80, 90

Q3 = (70 + 80) / 2

**Q3 = 75**

c)

IQR = Q3 − Q1

IQR = 75 − 25

**IQR = 50**

d)

QD = IQR / 2

QD = 50 / 2

**QD = 25**

### Question 4: Mean Absolute Deviation

Consider the dataset:

5, 10, 15, 20, 25

a) Calculate the arithmetic mean.

b) Calculate the absolute deviations from the mean.

c) Calculate the mean absolute deviation.

**Solution:**

a)

Mean = (5 + 10 + 15 + 20 + 25) / 5

Mean = 75 / 5

**Mean = 15**

b)

| Observation | Deviation | Absolute Deviation |
|---:|---:|---:|
| 5 | -10 | 10 |
| 10 | -5 | 5 |
| 15 | 0 | 0 |
| 20 | 5 | 5 |
| 25 | 10 | 10 |
| **Total** | **0** | **30** |

c)

MAD = 30 / 5

**MAD = 6**

### Question 5: Population and Sample Variance

Consider the following dataset:

2, 4, 6, 8, 10

a) Calculate the mean.

b) Calculate the population variance.

c) Calculate the sample variance.

d) Explain why the two answers are different.

**Solution:**

a)

Mean = (2 + 4 + 6 + 8 + 10) / 5

**Mean = 6**

b) Calculate squared deviations:

| Observation | Deviation | Squared Deviation |
|---:|---:|---:|
| 2 | -4 | 16 |
| 4 | -2 | 4 |
| 6 | 0 | 0 |
| 8 | 2 | 4 |
| 10 | 4 | 16 |
| **Total** | **0** | **40** |

Population variance:

σ² = 40 / 5

**σ² = 8**

c) Sample variance:

s² = 40 / (5 − 1)

s² = 40 / 4

**s² = 10**

d) The difference comes from the denominator.

Population variance divides by N, while sample variance divides by n − 1 to correct the tendency of sample variance to underestimate population variance.

### Question 6: Standard Deviation

Using the results from Question 5:

a) Calculate the population standard deviation.

b) Calculate the sample standard deviation.

c) Explain why standard deviation is easier to interpret than variance.

**Solution:**

a)

σ = √8

**σ ≈ 2.83**

b)

s = √10

**s ≈ 3.16**

c) Standard deviation is expressed in the same units as the original observations, while variance is expressed in squared units.

Therefore, standard deviation is generally easier to interpret.

### Question 7: Coefficient of Variation

Two companies have the following monthly sales information:

| Company | Mean Monthly Sales | Standard Deviation |
|---|---:|---:|
| A | 100,000 ETB | 10,000 ETB |
| B | 40,000 ETB | 10,000 ETB |

a) Calculate the coefficient of variation for each company.

b) Which company has greater relative variability?

c) Why is comparing only standard deviations insufficient?

**Solution:**

a) Company A:

CV(A) = (10,000 / 100,000) × 100%

**CV(A) = 10%**

Company B:

CV(B) = (10,000 / 40,000) × 100%

**CV(B) = 25%**

b) Company B has greater relative variability because its CV is higher.

c) Both companies have the same standard deviation, but their average sales are different. CV accounts for the difference in their means by expressing variability relative to the average.

### Question 8: Integrated Conceptual Question

A researcher investigates the monthly incomes of employees in two companies.

Both companies have the same average monthly income, but Company B has a much larger standard deviation.

a) What does this tell us about the distribution of employee incomes in the two companies?

b) Which company has more consistent incomes?

c) If the dataset contains a few employees with exceptionally high incomes, which measure would be more resistant to those extreme observations: range or IQR?

d) Explain the difference between absolute and relative dispersion.

**Solution:**

a) Company B has more widely spread employee incomes around its average than Company A.

b) Company A has more consistent incomes because its standard deviation is smaller.

c) IQR is more resistant to extreme observations because it focuses on the middle 50% of the dataset. Range depends directly on the minimum and maximum values.

d) Absolute dispersion describes the amount of spread in the original measurement units, while relative dispersion describes spread in relation to another quantity, commonly the mean. Standard deviation is an absolute measure, whereas coefficient of variation is a relative measure.

---

## 16. Conclusion

Measures of dispersion provide essential information about the variability of a dataset.

While measures of central tendency describe the center of observations, measures of dispersion explain how widely those observations are distributed.

In this part, we studied range, interquartile range, quartile deviation, mean absolute deviation, variance, standard deviation, and coefficient of variation.

Each measure provides a different perspective on variability. Therefore, selecting an appropriate measure depends on the nature of the data and the purpose of the investigation.

These concepts are particularly important in Data Science because understanding the spread of data is necessary before making comparisons, identifying unusual observations, or applying analytical models.

In the next part, we will study **Measures of Position and Distribution**, where we will explore how observations are positioned within a dataset and how the shape of a distribution can be described.

**Remember:** Understanding the average tells us where the center is, but understanding dispersion tells us how the data are spread around it.
