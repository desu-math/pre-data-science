# Part V: Measures of Position and Distribution

## 1. Introduction

Have you ever wondered how a student can determine their position among all students who took the same examination? Or how a researcher can identify whether an observation is unusually high or low compared with the rest of a dataset?

The answer lies in **Measures of Position and Distribution**.

Measures of central tendency describe the center of a dataset, while measures of dispersion describe how widely observations are spread. However, these measures do not fully explain the relative position of a particular observation or the overall shape of a distribution.

Measures of position help us understand where an observation lies relative to other observations. Measures of distribution help us understand how data are distributed and whether a dataset is symmetric or skewed.

In Data Science, these concepts are important for interpreting examination results, comparing observations, identifying potential outliers, understanding distributions, and preparing numerical data for analytical models.

This part introduces quartiles, deciles, percentiles, percentile ranks, Z-scores, five-number summaries, boxplots, and the shape of distributions.

## 2. Table of Contents

1. [Learning Objectives](#3-learning-objectives)
2. [Introduction to Measures of Position](#4-introduction-to-measures-of-position)
3. [Quartiles](#5-quartiles)
4. [Deciles](#6-deciles)
5. [Percentiles](#7-percentiles)
6. [Percentile Rank](#8-percentile-rank)
7. [Z-Scores](#9-z-scores)
8. [Five-Number Summary](#10-five-number-summary)
9. [Boxplots](#11-boxplots)
10. [Identifying Potential Outliers Using IQR](#12-identifying-potential-outliers-using-iqr)
11. [Understanding the Shape of a Distribution](#13-understanding-the-shape-of-a-distribution)
12. [Importance of Measures of Position and Distribution in Data Science](#14-importance-of-measures-of-position-and-distribution-in-data-science)
13. [Common Mistakes and Important Distinctions](#15-common-mistakes-and-important-distinctions)
14. [Summary of Important Concepts](#16-summary-of-important-concepts)
15. [Practice Questions with Solutions](#17-practice-questions-with-solutions)
16. [Conclusion](#18-conclusion)

---

## 3. Learning Objectives

After studying this part, you should be able to:

- Explain the meaning and importance of measures of position.
- Calculate and interpret quartiles.
- Understand and calculate deciles.
- Calculate and interpret percentiles.
- Distinguish between percentiles and percentile ranks.
- Calculate and interpret Z-scores.
- Explain the five-number summary.
- Understand and interpret boxplots.
- Identify potential outliers using the IQR method.
- Distinguish between symmetric, positively skewed, and negatively skewed distributions.
- Understand the importance of measures of position and distribution in Data Science.

---

## 4. Introduction to Measures of Position

### 4.1 What Are Measures of Position?

**Measures of position** are statistical measures used to describe the relative location of an observation within an ordered dataset.

They help us understand how a particular observation compares with the other observations.

For example, suppose a student obtains a score of 85 in a university examination.

Knowing that the student's score is 85 does not necessarily tell us whether the student performed better than most other students.

However, if we know that the student is at the 90th percentile, we have additional information about their relative position.

Therefore, measures of position provide information about the location of observations within a distribution.

### 4.2 Importance of Measures of Position

Measures of position help us:

1. **Compare Relative Performance:** Determine how an observation compares with other observations.
2. **Understand Data Distribution:** Examine how observations are positioned across a dataset.
3. **Identify Unusual Observations:** Recognize observations that are unusually high or low.
4. **Interpret Examination Results:** Understand students' relative positions in examination distributions.
5. **Support Statistical Analysis:** Provide useful information for comparing and interpreting datasets.

### 4.3 Major Measures of Position

The major measures of position covered in this part include:

| Measure | Main Idea |
|---|---|
| Quartiles | Divide an ordered dataset into four approximately equal parts. |
| Deciles | Divide an ordered dataset into ten approximately equal parts. |
| Percentiles | Divide an ordered dataset into one hundred approximately equal parts. |
| Percentile Rank | Describes the relative position of a particular observation as a percentage. |
| Z-Score | Measures the distance of an observation from the mean in standard deviation units. |

These measures provide different ways of understanding the relative positions of observations.

---

## 5. Quartiles

### 5.1 What Are Quartiles?

**Quartiles** are values that divide an ordered dataset into four approximately equal parts.

They help us understand how observations are distributed across a dataset.

There are three main quartiles:

- **First Quartile (Q1):** The value below which approximately 25% of observations lie.
- **Second Quartile (Q2):** The median, below which approximately 50% of observations lie.
- **Third Quartile (Q3):** The value below which approximately 75% of observations lie.

The three quartiles divide the dataset into four sections, each containing approximately 25% of the observations.

### 5.2 Position Formula for Quartiles

For an ungrouped dataset, one commonly used method determines the position of the kth quartile using:

Position of Qk = k(n + 1) / 4

Where:

- k = Quartile number (1, 2, or 3).
- n = Number of observations.

If the calculated position is not an integer, interpolation can be used to estimate the quartile value between the surrounding observations.

**Important:** Different textbooks and statistical software may use different quartile calculation conventions. The method should be stated or followed consistently.

### 5.3 Worked Example

Consider the following ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Step 1: Determine the number of observations.

n = 9

Step 2: Calculate the position of Q1.

Position of Q1 = 1(9 + 1) / 4

Position of Q1 = 10 / 4

Position of Q1 = 2.5

Therefore, Q1 lies halfway between the second and third observations.

Q1 = (20 + 30) / 2

**Q1 = 25**

Step 3: Calculate the position of Q2.

Position of Q2 = 2(9 + 1) / 4

Position of Q2 = 20 / 4

Position of Q2 = 5

Therefore:

**Q2 = 50**

Step 4: Calculate the position of Q3.

Position of Q3 = 3(9 + 1) / 4

Position of Q3 = 30 / 4

Position of Q3 = 7.5

Therefore, Q3 lies halfway between the seventh and eighth observations.

Q3 = (70 + 80) / 2

**Q3 = 75**

The results are:

| Quartile | Position | Value |
|---|---:|---:|
| Q1 | 2.5 | 25 |
| Q2 | 5 | 50 |
| Q3 | 7.5 | 75 |

### 5.4 Quartiles for Grouped Data

When observations are organized into a grouped frequency distribution, we estimate quartiles using the following formula:

Qk = L + [(kN/4 − CF) / f] × h

Where:

- Qk = kth quartile.
- L = Lower class boundary of the quartile class.
- k = Quartile number (1, 2, or 3).
- N = Total frequency.
- CF = Cumulative frequency before the quartile class.
- f = Frequency of the quartile class.
- h = Class width.

The quartile class is identified by locating the class containing the required quartile position.

**Example:**

Suppose the following grouped frequency distribution represents examination scores:

| Class Interval | Frequency | Cumulative Frequency |
|---|---:|---:|
| 0–10 | 2 | 2 |
| 10–20 | 4 | 6 |
| 20–30 | 8 | 14 |
| 30–40 | 4 | 18 |
| 40–50 | 2 | 20 |
| **Total** | **20** | |

Calculate Q1.

Step 1: Determine the quartile position.

N/4 = 20/4 = 5

Step 2: Identify the quartile class.

The fifth observation lies in the class 10–20 because its cumulative frequency is 6.

Step 3: Identify the required values.

- L = 10
- CF = 2
- f = 4
- h = 10
- N = 20

Step 4: Substitute into the formula.

Q1 = 10 + [(5 − 2) / 4] × 10

Q1 = 10 + (3/4) × 10

Q1 = 10 + 7.5

**Q1 = 17.5**

Therefore, the estimated first quartile is 17.5.

**Note:** Grouped-data quartiles are estimates because the original individual observations are not available.

### 5.5 Applications of Quartiles

Quartiles are useful when:

- Comparing the performance of students.
- Studying income distributions.
- Examining the distribution of business sales.
- Understanding the middle portion of a dataset.
- Identifying potential outliers using the interquartile range.

---

## 6. Deciles

### 6.1 What Are Deciles?

**Deciles** are values that divide an ordered dataset into ten approximately equal parts.

There are nine main deciles:

D1, D2, D3, D4, D5, D6, D7, D8, and D9.

Each decile represents a position in the distribution.

- D1 represents approximately the 10th percentile.
- D2 represents approximately the 20th percentile.
- D5 represents approximately the 50th percentile.
- D9 represents approximately the 90th percentile.

Therefore, D5 is equivalent to the median.

### 6.2 Position Formula for Deciles

For ungrouped data, one commonly used position formula is:

Position of Dk = k(n + 1) / 10

Where:

- k = Decile number (1 to 9).
- n = Number of observations.

If the position is fractional, interpolation can be used to estimate the decile value.

### 6.3 Worked Example

Consider the ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Calculate D3.

Step 1: Identify the number of observations.

n = 9

Step 2: Calculate the position.

Position of D3 = 3(9 + 1) / 10

Position of D3 = 30 / 10

Position of D3 = 3

Step 3: Identify the value at the third position.

**D3 = 30**

Therefore, approximately 30% of observations lie at or below this position under the selected convention.

### 6.4 Deciles for Grouped Data

For grouped data, the decile formula is:

Dk = L + [(kN/10 − CF) / f] × h

Where:

- Dk = kth decile.
- L = Lower class boundary of the decile class.
- k = Decile number.
- N = Total frequency.
- CF = Cumulative frequency before the decile class.
- f = Frequency of the decile class.
- h = Class width.

### 6.5 Applications of Deciles

Deciles are useful in:

- Comparing income groups.
- Examining the distribution of examination results.
- Studying customer spending patterns.
- Analyzing economic and financial distributions.
- Dividing observations into ten relative-position groups.

---

## 7. Percentiles

### 7.1 What Are Percentiles?

**Percentiles** are values that divide an ordered dataset into one hundred approximately equal parts.

They help us understand the relative position of observations using percentages.

There are 99 main percentiles:

P1, P2, P3, ..., P99.

For example:

- P10 represents the 10th percentile.
- P25 represents the 25th percentile.
- P50 represents the 50th percentile.
- P90 represents the 90th percentile.

The 50th percentile is the median.

The quartiles are also related to percentiles:

- Q1 = P25
- Q2 = P50
- Q3 = P75

### 7.2 Position Formula for Percentiles

For ungrouped data, one commonly used position formula is:

Position of Pk = k(n + 1) / 100

Where:

- k = Required percentile number.
- n = Number of observations.

When the position is fractional, interpolation can be used to estimate the percentile value.

### 7.3 Worked Example

Consider the ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Calculate P60.

Step 1: Determine the number of observations.

n = 9

Step 2: Calculate the position.

Position of P60 = 60(9 + 1) / 100

Position of P60 = 600 / 100

Position of P60 = 6

Step 3: Identify the value at the sixth position.

**P60 = 60**

Therefore, the 60th percentile is 60 under the selected convention.

Approximately 60% of observations lie at or below this value.

### 7.4 Percentiles for Grouped Data

For grouped data, the percentile formula is:

Pk = L + [(kN/100 − CF) / f] × h

Where:

- Pk = kth percentile.
- L = Lower class boundary of the percentile class.
- k = Percentile number.
- N = Total frequency.
- CF = Cumulative frequency before the percentile class.
- f = Frequency of the percentile class.
- h = Class width.

### 7.5 Applications of Percentiles

Percentiles are commonly used in:

- Educational performance comparisons.
- Standardized examination results.
- Income distribution analysis.
- Health and growth measurements.
- Business performance analysis.
- Customer behavior analysis.

---

## 8. Percentile Rank

### 8.1 What Is Percentile Rank?

A **percentile rank** describes the percentage of observations in a dataset that are at or below a particular value.

It helps us understand the relative position of a specific observation.

A simple empirical percentile-rank formula is:

Percentile Rank = (Number of observations at or below x / Total number of observations) × 100

Where:

- x = The observation whose percentile rank is required.
- n = Total number of observations.

This is a simple convention. Other percentile-rank methods may handle ties differently.

### 8.2 Worked Example

Consider the following ordered examination scores:

40, 50, 60, 70, 80, 90, 100

Find the percentile rank of 80.

Step 1: Count the observations at or below 80.

40, 50, 60, 70, 80

Number of observations = 5

Step 2: Identify the total number of observations.

n = 7

Step 3: Apply the formula.

Percentile Rank = (5/7) × 100

**Percentile Rank ≈ 71.43%**

Therefore, approximately 71.43% of the observations are at or below 80.

### 8.3 Difference Between Percentile and Percentile Rank

These two concepts are closely related but answer different questions.

| Percentile | Percentile Rank |
|---|---|
| Starts with a percentage and identifies a value. | Starts with a value and identifies a percentage. |
| Answers: What score corresponds to the 80th percentile? | Answers: What is the percentile rank of a score of 80? |
| Example: P80 = 85. | Example: The percentile rank of 85 is 80%. |

**Important:** A percentile is not the percentage of marks obtained. It describes the relative position of an observation within a distribution.

### 8.4 Applications of Percentile Rank

Percentile ranks are useful for:

- Comparing students' examination performance.
- Understanding the relative position of individuals.
- Comparing customer spending levels.
- Evaluating business performance.
- Interpreting standardized assessment results.

---

## 9. Z-Scores

### 9.1 What Is a Z-Score?

A **Z-score**, also called a standard score, measures how many standard deviations an observation is above or below the mean.

It helps us understand the relative position of an observation in terms of the distribution's standard deviation.

Unlike percentiles, which describe relative position using percentages, Z-scores describe position using standard deviation units.

### 9.2 Formula for Z-Score

For a population:

Z = (x − μ) / σ

For a sample-based standardized score:

Z = (x − x̄) / s

Where:

- Z = Z-score.
- x = Individual observation.
- μ = Population mean.
- x̄ = Sample mean.
- σ = Population standard deviation.
- s = Sample standard deviation.

### 9.3 Interpretation of Z-Scores

The sign and magnitude of a Z-score provide important information.

| Z-Score | Interpretation |
|---|---|
| Z = 0 | The observation is equal to the mean. |
| Z > 0 | The observation is above the mean. |
| Z < 0 | The observation is below the mean. |
| Z = 1 | The observation is one standard deviation above the mean. |
| Z = -2 | The observation is two standard deviations below the mean. |

A larger positive Z-score indicates a greater distance above the mean, while a more negative Z-score indicates a greater distance below the mean.

### 9.4 Worked Example

Suppose a student scores 85 in an examination.

The class information is:

- Mean = 70
- Standard deviation = 10
- Student's score = 85

Calculate the student's Z-score.

Step 1: Write the formula.

Z = (x − μ) / σ

Step 2: Substitute the values.

Z = (85 − 70) / 10

Z = 15 / 10

**Z = 1.5**

Therefore, the student's score is 1.5 standard deviations above the class average.

### 9.5 Comparing Observations Using Z-Scores

Z-scores are particularly useful when comparing observations from different distributions.

Consider two students who take different examinations.

**Student A:**

- Examination score = 90
- Class mean = 70
- Standard deviation = 10

Z(A) = (90 − 70) / 10

Z(A) = 2

**Student B:**

- Examination score = 70
- Class mean = 60
- Standard deviation = 5

Z(B) = (70 − 60) / 5

Z(B) = 2

Both students have a Z-score of 2.

Therefore, both students performed two standard deviations above the average of their respective classes.

Although their raw scores are different, their relative positions are the same according to their Z-scores.

### 9.6 Applications of Z-Scores

Z-scores are useful for:

- Comparing examination results from different classes.
- Identifying observations that are far from the mean.
- Standardizing numerical variables.
- Understanding unusual observations.
- Preparing numerical features for statistical and machine learning models.

**Important:** A Z-score does not directly represent a percentile. Converting a Z-score into a percentile requires information about the distribution. The standard normal distribution is commonly used when the normality assumption is appropriate.

---

## 10. Five-Number Summary

### 10.1 What Is the Five-Number Summary?

The **five-number summary** is a collection of five statistical values used to describe the distribution of a dataset.

It consists of:

1. Minimum
2. First Quartile (Q1)
3. Median (Q2)
4. Third Quartile (Q3)
5. Maximum

These five values provide information about the center, spread, and overall distribution of observations.

### 10.2 Worked Example

Consider the ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Using the median-of-halves method:

Minimum = 10

Q1 = 25

Median = 50

Q3 = 75

Maximum = 90

Therefore, the five-number summary is:

| Measure | Value |
|---|---:|
| Minimum | 10 |
| Q1 | 25 |
| Median | 50 |
| Q3 | 75 |
| Maximum | 90 |

### 10.3 Importance of the Five-Number Summary

The five-number summary helps us:

- Understand the overall spread of a dataset.
- Identify the central position of observations.
- Describe the middle 50% of observations.
- Compare different datasets.
- Construct and interpret boxplots.

It provides a compact description of a dataset without requiring us to examine every individual observation.

---

## 11. Boxplots

### 11.1 What Is a Boxplot?

A **boxplot**, also called a box-and-whisker plot, is a graphical representation of a dataset based on its five-number summary.

It helps us visualize the center, spread, and possible outliers of a distribution.

A boxplot contains the following components:

- The left or lower end of the box represents Q1.
- The line inside the box represents the median.
- The right or upper end of the box represents Q3.
- The whiskers extend toward the lowest and highest non-outlying observations in a modified boxplot.
- Individual points beyond the whiskers may represent potential outliers.

### 11.2 Understanding the Boxplot

The box represents the middle 50% of observations.

Its length is determined by the interquartile range:

IQR = Q3 − Q1

The median line indicates the central position of the observations.

The whiskers provide information about the spread outside the middle 50%.

### 11.3 Interpreting Boxplots

Boxplots help us identify important characteristics of a distribution.

**1. Central Position**

The median line indicates the center of the distribution.

**2. Spread**

A wider box indicates a larger IQR, meaning the middle 50% of observations are more spread out.

**3. Potential Outliers**

Individual points beyond the whiskers may indicate unusual observations.

**4. Distribution Shape**

The relative positions of the median and whiskers can provide clues about whether a distribution is symmetric or skewed.

### 11.4 Comparing Two Boxplots

Suppose two companies have the following employee salary summaries:

| Measure | Company A | Company B |
|---|---:|---:|
| Minimum | 5,000 | 4,000 |
| Q1 | 8,000 | 6,000 |
| Median | 12,000 | 10,000 |
| Q3 | 16,000 | 18,000 |
| Maximum | 20,000 | 30,000 |

IQR of Company A:

IQR(A) = 16,000 − 8,000

IQR(A) = 8,000

IQR of Company B:

IQR(B) = 18,000 − 6,000

IQR(B) = 12,000

Company B has a larger IQR.

Therefore, the middle 50% of employee salaries in Company B are more widely spread than those in Company A.

### 11.5 Applications of Boxplots

Boxplots are useful for:

- Comparing examination scores between classes.
- Comparing salaries across organizations.
- Identifying potential outliers.
- Understanding the spread of numerical variables.
- Exploring distributions before applying statistical models.

---

## 12. Identifying Potential Outliers Using IQR

### 12.1 What Is an Outlier?

An **outlier** is an observation that differs considerably from the general pattern of the remaining observations.

Outliers may occur because of:

- Measurement errors.
- Data entry mistakes.
- Unusual events.
- Natural variation in the population.
- Exceptional observations.

However, an unusual observation is not necessarily an error.

Therefore, outliers should be investigated before being removed from a dataset.

### 12.2 The 1.5 × IQR Rule

The interquartile range can be used to identify potential outliers.

First, calculate:

IQR = Q3 − Q1

Then calculate the lower and upper fences.

Lower Fence = Q1 − 1.5 × IQR

Upper Fence = Q3 + 1.5 × IQR

An observation is flagged as a potential outlier if:

- Observation < Lower Fence
- Observation > Upper Fence

Observations within these fences are not flagged by this rule.

### 12.3 Worked Example

Suppose a dataset has the following quartiles:

Q1 = 20

Q3 = 60

Step 1: Calculate the interquartile range.

IQR = Q3 − Q1

IQR = 60 − 20

IQR = 40

Step 2: Calculate the lower fence.

Lower Fence = Q1 − 1.5 × IQR

Lower Fence = 20 − 1.5 × 40

Lower Fence = 20 − 60

**Lower Fence = -40**

Step 3: Calculate the upper fence.

Upper Fence = Q3 + 1.5 × IQR

Upper Fence = 60 + 1.5 × 40

Upper Fence = 60 + 60

**Upper Fence = 120**

Step 4: Interpret the results.

- Values below -40 are potential lower outliers.
- Values above 120 are potential upper outliers.
- Values between -40 and 120 are not flagged by this rule.

Therefore, an observation of 130 is classified as a potential upper outlier.

### 12.4 Important Distinction

The 1.5 × IQR rule identifies potential outliers, not automatically incorrect observations.

An observation outside the fences may be a genuine value from the population.

Therefore, data scientists should investigate the observation and its context before deciding whether to retain or remove it.

### 12.5 Applications of Outlier Detection

Outlier detection is important in:

- Identifying unusual financial transactions.
- Investigating unexpected business sales.
- Detecting unusual examination scores.
- Finding possible errors in collected data.
- Understanding unusual customer behavior.

---

## 13. Understanding the Shape of a Distribution

### 13.1 What Is Distribution Shape?

The **shape of a distribution** describes how observations are arranged across the possible values of a variable.

Understanding distribution shape helps us identify patterns, asymmetry, and unusual characteristics in a dataset.

Three important distribution patterns are:

1. Symmetric distribution.
2. Positively skewed distribution.
3. Negatively skewed distribution.

### 13.2 Symmetric Distribution

A **symmetric distribution** is a distribution in which the left and right sides are approximately mirror images of each other around the center.

For a symmetric, unimodal distribution:

Mean ≈ Median ≈ Mode

This means the three measures of central tendency are approximately equal.

**Example:**

Consider a dataset of examination scores where most students score around the middle and relatively few students obtain extremely high or low scores.

The distribution may be approximately symmetric.

**Important:** A symmetric distribution does not necessarily have to be unimodal. The equality of mean, median, and mode is a common characteristic of symmetric unimodal distributions, not every symmetric distribution.

### 13.3 Positively Skewed Distribution

A **positively skewed distribution**, also called a right-skewed distribution, has a longer tail extending toward the higher values.

In a typical positively skewed unimodal distribution:

Mode < Median < Mean

This happens because a few unusually high observations pull the mean toward the right tail.

**Example:**

Consider the monthly incomes of employees in a company.

Most employees may earn moderate salaries, while a few executives earn exceptionally high salaries.

These unusually high salaries extend the right tail and increase the arithmetic mean.

Therefore, the distribution is positively skewed.

**Important:** In positively skewed data, the mean may not represent the typical observation well because it is influenced by unusually high values.

### 13.4 Negatively Skewed Distribution

A **negatively skewed distribution**, also called a left-skewed distribution, has a longer tail extending toward the lower values.

In a typical negatively skewed unimodal distribution:

Mean < Median < Mode

This happens because a few unusually low observations pull the mean toward the left tail.

**Example:**

Suppose most students perform very well in an easy examination, but a few students obtain exceptionally low scores.

These low scores extend the left tail and reduce the arithmetic mean.

Therefore, the distribution is negatively skewed.

### 13.5 Comparing Distribution Shapes

| Distribution | Tail Direction | Typical Relationship |
|---|---|---|
| Symmetric unimodal | Approximately equal on both sides | Mean ≈ Median ≈ Mode |
| Positively skewed | Longer right tail | Mode < Median < Mean |
| Negatively skewed | Longer left tail | Mean < Median < Mode |

### 13.6 Pearson's Measure of Skewness

One commonly used measure of skewness is Pearson's second coefficient of skewness.

Formula:

Skewness = 3(Mean − Median) / Standard Deviation

Interpretation:

- Positive value: Indicates positive skewness.
- Negative value: Indicates negative skewness.
- Zero value: Indicates that the mean and median are equal.

However, a zero value does not necessarily prove that a distribution is perfectly symmetric.

This coefficient is most useful as a simple indicator of the direction and approximate degree of skewness.

### 13.7 Applications of Distribution Shape

Understanding distribution shape is important in:

- Examining household income distributions.
- Studying examination results.
- Analyzing business sales.
- Understanding customer spending patterns.
- Selecting appropriate statistical methods.
- Exploring numerical variables before applying machine learning models.

---

## 14. Importance of Measures of Position and Distribution in Data Science

Measures of position and distribution are important foundations for understanding datasets in Data Science.

They provide information about the relative positions of observations and the overall behavior of distributions.

Some important applications include:

### 14.1 Educational Data Analysis

Universities can use percentiles and Z-scores to understand students' relative examination performance.

For example, a student's percentile rank can show how their score compares with the scores of other students.

### 14.2 Financial and Business Analysis

Businesses can use percentiles and quartiles to examine customer spending, employee salaries, revenue, and income distributions.

These measures help organizations understand how their customers or employees are distributed across different groups.

### 14.3 Outlier Detection

The IQR method helps identify potential outliers.

This is important because unusual observations may influence statistical summaries and analytical models.

### 14.4 Data Exploration

Before building statistical or machine learning models, data scientists explore the distribution of numerical variables.

Measures of position and distribution help them understand the location, spread, and shape of the data.

### 14.5 Feature Standardization

Z-scores are used in standardization methods that transform numerical variables into a common scale.

This can be important for machine learning algorithms that are sensitive to differences in feature scales.

**Example:**

Suppose a bank analyzes customer information containing:

- Monthly income.
- Monthly expenditure.
- Age.
- Loan amount.

These variables have different measurement scales.

Z-score standardization can help transform numerical features into standardized values for suitable analytical methods.

---

## 15. Common Mistakes and Important Distinctions

The following distinctions are particularly important when studying measures of position and distribution.

| Common Mistake | Correct Understanding |
|---|---|
| Assuming quartiles are the same as percentiles. | Quartiles divide data into four parts, while percentiles divide data into one hundred parts. |
| Confusing Q1 with Q3. | Q1 represents the 25th percentile, while Q3 represents the 75th percentile. |
| Assuming the median is the first quartile. | The median is the second quartile (Q2). |
| Treating the percentile as the percentage of marks obtained. | A percentile describes relative position within a distribution. |
| Confusing percentile with percentile rank. | A percentile identifies a value from a percentage; percentile rank identifies the percentage associated with a value. |
| Assuming a Z-score is a percentage. | A Z-score measures distance from the mean in standard deviation units. |
| Assuming a positive Z-score always means an unusually high observation. | It only means the observation is above the mean; its unusualness depends on its magnitude and distribution. |
| Assuming the five-number summary includes the mean. | It consists of minimum, Q1, median, Q3, and maximum. |
| Assuming every point outside a boxplot whisker is an error. | Such a point is a potential outlier and requires investigation. |
| Assuming every distribution is symmetric. | Distributions can be symmetric, positively skewed, or negatively skewed. |
| Assuming positive skewness means most observations are high. | Positive skewness means the distribution has a longer right tail. |
| Assuming a zero Pearson skewness coefficient proves perfect symmetry. | It indicates that the mean and median are equal, but does not guarantee symmetry. |

---

## 16. Summary of Important Concepts

| Concept | Meaning / Formula |
|---|---|
| First Quartile (Q1) | Approximately 25% of observations lie at or below it. |
| Second Quartile (Q2) | Median; approximately 50% of observations lie at or below it. |
| Third Quartile (Q3) | Approximately 75% of observations lie at or below it. |
| Quartile Position | k(n + 1) / 4 |
| Grouped Quartile | Qk = L + [(kN/4 − CF) / f] × h |
| Decile Position | k(n + 1) / 10 |
| Grouped Decile | Dk = L + [(kN/10 − CF) / f] × h |
| Percentile Position | k(n + 1) / 100 |
| Grouped Percentile | Pk = L + [(kN/100 − CF) / f] × h |
| Percentile Rank | (Number of observations at or below x / n) × 100 |
| Population Z-Score | Z = (x − μ) / σ |
| Sample-Based Z-Score | Z = (x − x̄) / s |
| Five-Number Summary | Minimum, Q1, Median, Q3, Maximum |
| Interquartile Range | IQR = Q3 − Q1 |
| Lower Outlier Fence | Q1 − 1.5 × IQR |
| Upper Outlier Fence | Q3 + 1.5 × IQR |
| Pearson's Second Skewness Coefficient | 3(Mean − Median) / Standard Deviation |
| Symmetric Unimodal Distribution | Mean ≈ Median ≈ Mode |
| Positive Skewness | Mode < Median < Mean |
| Negative Skewness | Mean < Median < Mode |

**Important Note:** The ungrouped position formulas presented in this part use the n + 1 convention. Other statistical methods may calculate positions differently. Always follow the specified convention when solving a statistical problem.

---

## 17. Practice Questions with Solutions

These questions are designed to test understanding of the measures of position and distribution introduced in this part.

### Question 1: Quartiles

Consider the following ordered dataset:

10, 20, 30, 40, 50, 60, 70, 80, 90

Using the position formula presented in this part:

a) Calculate the position of Q1.

b) Calculate the position of Q2.

c) Calculate the position of Q3.

d) Determine the values of the three quartiles.

**Solution:**

Number of observations:

n = 9

a) First quartile position:

Position of Q1 = 1(9 + 1) / 4

Position of Q1 = 2.5

Therefore:

Q1 = (20 + 30) / 2

**Q1 = 25**

b) Second quartile position:

Position of Q2 = 2(9 + 1) / 4

Position of Q2 = 5

**Q2 = 50**

c) Third quartile position:

Position of Q3 = 3(9 + 1) / 4

Position of Q3 = 7.5

Therefore:

Q3 = (70 + 80) / 2

**Q3 = 75**

d) The quartiles are:

Q1 = 25

Q2 = 50

Q3 = 75

### Question 2: Percentile Interpretation

A university reports the following percentile positions for three students:

- Student A: 90th percentile.
- Student B: 75th percentile.
- Student C: 40th percentile.

a) Interpret the percentile position of each student.

b) Does the 90th percentile mean that Student A obtained 90% of the examination marks?

c) Can we conclude that the difference in actual marks between Students A and B is equal to the difference between Students B and C?

**Solution:**

a)

- Student A: Approximately 90% of students scored at or below A's score.
- Student B: Approximately 75% of students scored at or below B's score.
- Student C: Approximately 40% of students scored at or below C's score.

b) No.

The 90th percentile describes the student's relative position among other students. It does not mean that the student obtained 90% of the available marks.

c) No.

Percentile positions do not provide the actual differences between examination scores.

The difference between the marks of students at the 90th and 75th percentiles may be different from the difference between the marks of students at the 75th and 40th percentiles.

### Question 3: Percentile Rank

Consider the following ordered examination scores:

40, 50, 60, 70, 80, 90, 100

Calculate the percentile rank of a student who scored 80.

**Solution:**

Step 1: Count the observations at or below 80.

Number of observations = 5

Step 2: Identify the total number of observations.

n = 7

Step 3: Apply the formula.

Percentile Rank = (5/7) × 100

**Percentile Rank ≈ 71.43%**

Therefore, approximately 71.43% of students scored at or below 80 using the stated empirical method.

### Question 4: Z-Scores

A student obtains 85 in an examination.

The class mean is 70, and the standard deviation is 10.

a) Calculate the student's Z-score.

b) Interpret the result.

c) What does a negative Z-score indicate?

**Solution:**

a)

Z = (x − μ) / σ

Z = (85 − 70) / 10

Z = 15 / 10

**Z = 1.5**

b) The student scored 1.5 standard deviations above the class average.

c) A negative Z-score indicates that an observation is below the mean.

### Question 5: Comparing Students Using Z-Scores

Two students take different examinations.

**Student A:**

- Score = 90
- Mean = 70
- Standard deviation = 10

**Student B:**

- Score = 70
- Mean = 60
- Standard deviation = 5

a) Calculate the Z-score of each student.

b) Who performed better relative to their respective class?

c) Explain why comparing their raw scores alone may be misleading.

**Solution:**

a) Student A:

Z(A) = (90 − 70) / 10

**Z(A) = 2**

Student B:

Z(B) = (70 − 60) / 5

**Z(B) = 2**

b) Both students performed equally relative to their respective class distributions according to their Z-scores.

Both scored two standard deviations above their class averages.

c) Their examinations have different averages and standard deviations.

Therefore, their raw scores alone do not provide a fair comparison of their relative performance.

### Question 6: Five-Number Summary and Outliers

A dataset has the following values:

Minimum = 10

Q1 = 20

Median = 40

Q3 = 60

Maximum = 130

a) Calculate the interquartile range.

b) Calculate the lower fence.

c) Calculate the upper fence.

d) Is the maximum value a potential outlier?

**Solution:**

a)

IQR = Q3 − Q1

IQR = 60 − 20

**IQR = 40**

b)

Lower Fence = Q1 − 1.5 × IQR

Lower Fence = 20 − 1.5 × 40

**Lower Fence = -40**

c)

Upper Fence = Q3 + 1.5 × IQR

Upper Fence = 60 + 1.5 × 40

**Upper Fence = 120**

d)

Maximum = 130

Since 130 is greater than the upper fence of 120, it is classified as a potential upper outlier.

### Question 7: Understanding Distribution Shape

A company investigates the monthly salaries of its employees.

The following information is obtained:

- Mean salary = 18,000 ETB.
- Median salary = 12,000 ETB.
- Mode salary = 10,000 ETB.

a) Identify the likely shape of the distribution.

b) Explain why the mean is greater than the median.

c) Which measure of central tendency may better represent the typical employee's salary?

**Solution:**

a) The distribution is likely positively skewed because:

Mode < Median < Mean

b) A few employees may receive exceptionally high salaries, pulling the arithmetic mean toward the right tail.

c) The median may better represent the typical employee's salary because it is less affected by extreme observations.

### Question 8: Integrated Conceptual Question

Two students take different examinations.

Student A obtains a higher raw score than Student B. However, Student B has a higher Z-score.

a) Is it possible for Student B to have a higher Z-score despite having a lower raw score?

b) What does a higher Z-score indicate?

c) Why are Z-scores useful when comparing observations from different distributions?

d) Does a Z-score directly tell us the percentile rank of an observation?

**Solution:**

a) Yes.

The examinations may have different averages and standard deviations. Therefore, a lower raw score can represent a better relative position in a distribution.

b) A higher Z-score indicates that an observation is farther above its distribution's mean in standard deviation units.

c) Z-scores standardize observations relative to their respective means and standard deviations. This allows us to compare their relative positions more meaningfully.

d) No.

A Z-score measures distance from the mean in standard deviation units. Converting it into a percentile requires additional distributional information, commonly the standard normal distribution when appropriate.

---

## 18. Conclusion

Measures of position and distribution provide important information about the relative location of observations and the overall behavior of a dataset.

While measures of central tendency describe the center and measures of dispersion describe the spread, measures of position explain where individual observations stand relative to the rest of the dataset.

In this part, we studied quartiles, deciles, percentiles, percentile ranks, Z-scores, five-number summaries, boxplots, outlier detection, and distribution shapes.

Each concept provides a different perspective on understanding statistical data. Therefore, selecting and interpreting appropriate measures depends on the nature of the data and the purpose of the investigation.

These concepts are particularly important in Data Science because understanding the relative positions and distribution patterns of observations helps data scientists explore datasets, identify unusual values, compare variables, and prepare data for analytical models.

In the next part, we will study **Relationship Between Variables**, where we will explore how two or more variables are related and how their relationships can be measured and interpreted.

**Remember:** Measures of position tell us where an observation stands, while distribution analysis helps us understand how the entire dataset behaves.
