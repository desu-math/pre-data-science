# Part VII: Introduction to Statistical Inference

## 1. Introduction

**Can we use information from a sample to make conclusions about an entire population?**

In statistics, we are often interested in understanding a large population. However, collecting information from every member of that population may be expensive, time-consuming, or practically impossible.

For example, a bank may want to determine the average monthly savings of all its customers. Instead of collecting information from every customer, it can select a sample and use the collected information to estimate the population average.

This process is called **statistical inference**.

Statistical inference provides methods for using sample information to estimate unknown population characteristics and make decisions about population claims while accounting for uncertainty.

### Table of Contents

1. [Introduction](#1-introduction)
2. [Recall from Part I](#2-recall-from-part-i)
3. [Sampling Variability](#3-sampling-variability)
4. [Point Estimation](#4-point-estimation)
5. [Introduction to Confidence Intervals](#5-introduction-to-confidence-intervals)
6. [Introduction to Hypothesis Testing](#6-introduction-to-hypothesis-testing)
7. [Statistical Significance](#7-statistical-significance)
8. [Applications of Statistical Inference](#8-applications-of-statistical-inference)
9. [Common Mistakes and Misunderstandings](#9-common-mistakes-and-misunderstandings)
10. [Formula and Concept Summary](#10-formula-and-concept-summary)
11. [Practice Questions](#11-practice-questions)
12. [Conclusion](#12-conclusion)

### Learning Objectives

After completing this part, you should be able to:

- Explain why sample statistics vary between different samples.
- Distinguish data variability from sampling variability.
- Understand the meaning of standard error.
- Explain point estimation and distinguish an estimator from an estimate.
- Understand the purpose and interpretation of confidence intervals.
- Explain the basic procedure of hypothesis testing.
- Interpret p-values and significance levels.
- Distinguish statistical significance from practical significance.

---

## 2. Recall from Part I

Before introducing new concepts, let's briefly recall some ideas from Part I.

### 2.1 Descriptive and Inferential Statistics

- **Descriptive statistics:** Methods used to organize, summarize, and present available data.
- **Inferential statistics:** Methods used to draw conclusions about a population using sample information.

Part VII develops the second branch in greater detail.

### 2.2 Population Parameters and Sample Statistics

Recall that:

- A **population parameter** is a numerical value describing a characteristic of an entire population.
- A **sample statistic** is a numerical value calculated from sample observations.

Examples:

| Population Parameter | Sample Statistic |
|---|---|
| Population mean (μ) | Sample mean (x̄) |
| Population variance (σ²) | Sample variance (s²) |
| Population standard deviation (σ) | Sample standard deviation (s) |
| Population proportion (P) | Sample proportion (p̂) |

**Important connection:** Statistical inference uses sample statistics to estimate unknown population parameters.

For further explanations of these concepts, refer to Part I.

---

## 3. Sampling Variability

### 3.1 What Is Sampling Variability?

**Why can two researchers obtain different results even when they study the same population?**

The answer is that they may select different samples.

Sampling variability refers to the natural variation in a sample statistic when different samples are selected from the same population using the same sampling procedure.

Consider a university with 10,000 students. Suppose we want to estimate their average monthly expenditure.

Two researchers independently select random samples of 50 students.

- Researcher A obtains an average expenditure of 2,800 ETB.
- Researcher B obtains an average expenditure of 3,100 ETB.

Why are their results different?

Although both researchers selected samples from the same population, they selected different students. Since individual students may have different monthly expenditures, their sample averages may also differ.

This difference is an example of sampling variability.

### 3.2 What Happens When Sample Size Increases?

Generally, increasing the sample size reduces the sampling variability of a sample mean, provided that the sampling procedure is appropriate.

To understand why, consider two situations:

- A sample of 10 students may be strongly influenced by a few students with unusually high or low expenditure.
- A sample of 500 students is generally less affected by the expenditure of a few individuals because it contains more observations.

Therefore, larger samples generally produce more stable estimates of the population mean.

However, a large sample does not automatically guarantee representativeness. A biased sampling procedure can produce misleading results even with a very large sample.

### 3.3 Data Variability vs. Sampling Variability

These two concepts are related but different.

| Data Variability | Sampling Variability |
|---|---|
| Measures how individual observations differ from one another. | Measures how a sample statistic changes across different samples. |
| Concerns the spread of individual data values. | Concerns the spread of calculated statistics. |
| Commonly described using variance and standard deviation. | Commonly described using standard error. |

For example, the standard deviation of students' monthly expenditures describes how much individual expenditures differ from the mean.

However, the standard error of the sample mean describes how much the sample mean would vary across repeated samples.

### 3.4 Standard Error

**How can we measure the sampling variability of a statistic?**

One important measure is the **standard error (SE)**.

The standard error measures the variability of a sample statistic across repeated samples.

For the sample mean, the standard error is:

When the population standard deviation is known:

SE(x̄) = σ / √n

When the population standard deviation is unknown, we commonly estimate it using the sample standard deviation:

Estimated SE(x̄) = s / √n

Where:

- σ = Population standard deviation.
- s = Sample standard deviation.
- n = Sample size.

#### Worked Example

Suppose a researcher collects a sample of 100 employees and obtains a sample standard deviation of 20 ETB for a particular measurement.

Calculate the estimated standard error of the sample mean.

**Given:**

- s = 20
- n = 100

**Solution:**

Estimated SE(x̄) = s / √n

= 20 / √100

= 20 / 10

= 2 ETB

**Interpretation:**

The estimated standard error of the sample mean is 2 ETB. It describes the estimated sampling variability of the sample mean, not the variability of individual observations.

### 3.5 Important Relationship

From the formula:

SE(x̄) = s / √n

We can observe that:

- Increasing sample size generally decreases the standard error.
- Decreasing sample size generally increases the standard error.
- Greater individual data variability generally produces a greater standard error.

Therefore, standard error helps us understand the precision of a sample estimate.

---

## 4. Point Estimation

### 4.1 What Is Point Estimation?

**How can we estimate an unknown population parameter using sample information?**

Point estimation is a statistical method that uses a sample statistic to estimate an unknown population parameter with a single numerical value.

For example, suppose a company wants to determine the average monthly salary of all its employees.

Instead of collecting salary information from every employee, the company selects a sample of employees and calculates their average salary.

Suppose the sample mean is 12,000 ETB.

We can use this value as a point estimate of the population mean salary.

Thus:

Population mean (μ) ≈ Sample mean (x̄)

The sample mean is used to estimate the unknown population mean.

### 4.2 Common Point Estimators

Some commonly used sample statistics for estimating population parameters are:

| Population Parameter | Point Estimator |
|---|---|
| Population mean (μ) | Sample mean (x̄) |
| Population variance (σ²) | Sample variance (s²) |
| Population standard deviation (σ) | Sample standard deviation (s) |
| Population proportion (P) | Sample proportion (p̂) |

#### Worked Example: Estimating a Population Proportion

Suppose a researcher selects 200 customers from a bank and finds that 120 of them use mobile banking.

Estimate the proportion of all bank customers who use mobile banking.

**Solution:**

Sample proportion:

p̂ = Number of customers using mobile banking / Total sample size

p̂ = 120 / 200

p̂ = 0.60 = 60%

**Interpretation:**

The estimated proportion of all bank customers who use mobile banking is 60%.

Notice that 60% is an estimate based on the sample. The actual population proportion may be different.

### 4.3 Estimator vs. Estimate

These terms are related but have different meanings.

- **Estimator:** The statistical rule or method used to estimate an unknown population parameter.
- **Estimate:** The numerical value obtained after applying the estimator to a particular sample.

For example:

x̄ = Σx / n

The sample mean formula is an estimator of the population mean.

If a particular sample produces x̄ = 12,000 ETB, then 12,000 ETB is the estimate.

### 4.4 Important Properties of Estimators

A good estimator should have desirable statistical properties.

Two important properties are:

#### A. Unbiasedness

An estimator is unbiased if its expected value is equal to the true population parameter.

Mathematically:

E(θ̂) = θ

Where:

- θ represents the unknown population parameter.
- θ̂ represents its estimator.
- E(θ̂) represents the expected value of the estimator.

**Intuition:**

Imagine repeatedly selecting samples from the same population and calculating an estimate each time.

If the estimator is unbiased, the average of those estimates equals the true population parameter in the long run.

An unbiased estimator does not necessarily produce the exact population value in every sample.

#### B. Consistency

An estimator is consistent if it tends to get closer to the true population parameter as the sample size increases.

**Intuition:**

Suppose we repeatedly increase the sample size while maintaining an appropriate sampling procedure.

A consistent estimator becomes increasingly concentrated around the true population parameter.

For example, the sample mean is a consistent estimator of the population mean under standard sampling conditions.

---

## 5. Introduction to Confidence Intervals

### 5.1 What Is a Confidence Interval?

**Is a single estimated value enough to describe an unknown population parameter?**

Not always.

A point estimate provides one numerical value, but it does not directly show how uncertain that estimate may be.

For example, suppose a company estimates that its employees earn an average monthly salary of 12,000 ETB.

However, the actual population mean may be slightly lower or higher than this estimate.

A confidence interval provides a range of plausible values for an unknown population parameter based on sample information.

A confidence interval is generally expressed as:

Confidence Interval = Point Estimate ± Margin of Error

The margin of error represents the amount added to and subtracted from the point estimate to construct the interval.

### 5.2 Worked Example

Suppose a researcher estimates the average monthly income of employees and obtains:

Point estimate = 13,000 ETB

Margin of error = 1,000 ETB

The confidence interval is:

Lower limit = 13,000 − 1,000 = 12,000 ETB

Upper limit = 13,000 + 1,000 = 14,000 ETB

Therefore:

Confidence Interval = [12,000, 14,000] ETB

This interval provides a range of plausible values for the population mean monthly income.

### 5.3 Confidence Level

The confidence level describes the long-run success rate of the procedure used to construct confidence intervals.

Common confidence levels include:

- 90%
- 95%
- 99%

For example, a 95% confidence level means:

**If we repeatedly select random samples from the same population using the same appropriate sampling procedure and construct a confidence interval from each sample, approximately 95% of those intervals will contain the true population parameter.**

This is the correct frequentist interpretation of a 95% confidence interval.

### 5.4 Understanding the 95% Confidence Level

Suppose a researcher calculates a 95% confidence interval for the average monthly income of employees:

[12,000 ETB, 14,000 ETB]

The interpretation is not that there is a 95% probability that the population mean lies between 12,000 and 14,000 ETB.

Why?

Because after calculating the interval:

- The lower and upper limits are fixed.
- The population mean is also fixed.
- The population mean either lies inside that particular interval or it does not.

The 95% refers to the long-run success rate of the interval-generating procedure, not the probability that the fixed population mean lies inside an already calculated interval.

### 5.5 Factors Affecting Confidence Intervals

Two important factors affect the width of a confidence interval.

#### A. Confidence Level

Generally, increasing the confidence level produces a wider confidence interval.

For example, under the same sampling conditions, a 99% confidence interval is generally wider than a 95% confidence interval.

Why?

A higher confidence level requires a procedure that captures the true population parameter more frequently over repeated sampling. This generally requires a wider range of plausible values.

#### B. Sample Size

Generally, increasing sample size decreases the width of a confidence interval, provided other conditions remain the same.

Why?

Recall:

SE(x̄) = σ / √n

As sample size increases, standard error decreases. This generally reduces the margin of error and produces a narrower confidence interval.

### 5.6 Important Note

A narrow confidence interval does not automatically guarantee an accurate estimate.

For example, if a researcher selects a biased sample, the resulting confidence interval may be narrow but still fail to represent the true population parameter reliably.

Therefore, appropriate sampling is essential when making statistical inferences.

---

## 6. Introduction to Hypothesis Testing

### 6.1 What Is Hypothesis Testing?

**How can we use sample information to evaluate a claim about a population?**

Hypothesis testing is a statistical procedure used to evaluate a claim about a population parameter using sample data.

For example, suppose a company claims that its customers spend an average of 5,000 ETB per month.

A researcher may want to investigate whether the actual population mean monthly expenditure differs from the company's claim.

Instead of collecting information from every customer, the researcher selects a sample and uses the collected data to evaluate the claim.

This process is called hypothesis testing.

### 6.2 Null and Alternative Hypotheses

Hypothesis testing begins by establishing two competing statements.

#### A. Null Hypothesis (H₀)

The null hypothesis represents the initial claim or assumption being tested.

For example:

H₀: μ = 5,000 ETB

This means the population mean monthly customer expenditure is 5,000 ETB.

#### B. Alternative Hypothesis (H₁ or Hₐ)

The alternative hypothesis represents the competing claim against the null hypothesis.

Depending on the research question, the alternative hypothesis may take three forms.

**Two-sided alternative:**

H₁: μ ≠ 5,000 ETB

The population mean is different from 5,000 ETB.

**Right-sided alternative:**

H₁: μ > 5,000 ETB

The population mean is greater than 5,000 ETB.

**Left-sided alternative:**

H₁: μ < 5,000 ETB

The population mean is less than 5,000 ETB.

The choice of alternative hypothesis depends on the research question and should be established before examining the test results.

### 6.3 Basic Steps of Hypothesis Testing

Hypothesis testing generally follows these steps:

**Step 1: Formulate the hypotheses.**

Establish the null hypothesis and the alternative hypothesis.

**Step 2: Choose the significance level.**

Select a significance level (α), such as 0.05 or 0.01.

**Step 3: Collect sample data.**

Select an appropriate sample and calculate the necessary sample statistics.

**Step 4: Calculate the test statistic.**

Use the appropriate statistical method to measure how far the sample evidence is from what would be expected under the null hypothesis.

**Step 5: Determine the p-value.**

Calculate the probability of obtaining a test statistic at least as extreme as the observed one, assuming the null hypothesis is true and following the specified alternative.

**Step 6: Make a statistical decision.**

Compare the p-value with the significance level.

- If p-value ≤ α, reject H₀.
- If p-value > α, fail to reject H₀.

**Step 7: Interpret the result.**

Explain the statistical decision in the context of the research problem.

Detailed mathematical procedures for calculating test statistics and p-values depend on probability distributions and are covered in Basic Probability.

### 6.4 Rejecting vs. Failing to Reject the Null Hypothesis

These two decisions must be understood carefully.

**Reject H₀:**

There is sufficient statistical evidence against the null hypothesis at the selected significance level.

**Fail to reject H₀:**

There is insufficient statistical evidence to reject the null hypothesis.

Failing to reject H₀ does not prove that the null hypothesis is true.

It only means that the available sample evidence is not strong enough to reject it.

---

## 7. Statistical Significance

### 7.1 What Is a P-Value?

The p-value is one of the most important concepts in hypothesis testing.

The p-value is the probability, assuming the null hypothesis is true, of obtaining a test statistic at least as extreme as the observed test statistic, in the direction or directions specified by the alternative hypothesis.

In simpler terms, it helps us evaluate how unusual the observed sample evidence would be if the null hypothesis were true.

**Important:** The p-value is not the probability that the null hypothesis is true.

### 7.2 Understanding the Significance Level

The significance level (α) is a threshold selected before conducting a hypothesis test.

It determines the decision boundary for rejecting the null hypothesis.

Common significance levels include:

- α = 0.10 (10%)
- α = 0.05 (5%)
- α = 0.01 (1%)

For example, when α = 0.05, we use a 5% significance level.

The decision rule is:

- If p-value ≤ 0.05, reject H₀.
- If p-value > 0.05, fail to reject H₀.

### 7.3 Worked Example

Suppose a company claims that the average monthly customer expenditure is 5,000 ETB.

A researcher conducts a hypothesis test using a 5% significance level and obtains a p-value of 0.03.

**Given:**

- Significance level: α = 0.05
- p-value = 0.03

**Decision:**

Since:

0.03 < 0.05

We reject the null hypothesis.

**Interpretation:**

There is statistically significant evidence against the claim that the population mean monthly customer expenditure is 5,000 ETB.

Remember that this conclusion assumes the hypotheses, sampling procedure, and test conditions are appropriate.

### 7.4 Statistical Significance vs. Practical Significance

An important distinction in statistical inference is the difference between statistical significance and practical significance.

**Statistical significance** concerns whether the sample provides sufficient statistical evidence against a null hypothesis at a chosen significance level.

**Practical significance** concerns whether the size of the observed difference or effect is important in a real-world context.

#### Example

Suppose a company claims that its customers spend an average of 5,000 ETB monthly.

A researcher obtains a statistically significant result and estimates that the actual average is 5,010 ETB.

Although the difference is statistically significant, the difference of 10 ETB may have little practical importance to the company.

Therefore:

- Statistical significance tells us about the strength of statistical evidence.
- Practical significance tells us whether the observed difference matters in practice.

A result can be statistically significant without being practically important.

---

### 7.5 Errors in Hypothesis Testing

When making decisions about population hypotheses using sample data, two types of errors can occur.

#### A. Type I Error

A Type I error occurs when we reject a null hypothesis that is actually true.

In simple terms, we conclude that there is sufficient evidence against H₀ when H₀ is actually true.

The probability of a Type I error is represented by α under the assumptions of the test procedure.

#### B. Type II Error

A Type II error occurs when we fail to reject a null hypothesis that is actually false.

In simple terms, we fail to identify a real difference or effect.

The probability of a Type II error is represented by β.

#### Summary of Hypothesis Testing Decisions

| Actual Situation | Decision: Reject H₀ | Decision: Fail to Reject H₀ |
|---|---|---|
| H₀ is true | Type I Error | Correct Decision |
| H₀ is false | Correct Decision | Type II Error |

**Important:** We cannot know with certainty whether a particular decision is an error because the true population condition is generally unknown. These error types describe possible outcomes of the testing procedure.

---

## 8. Applications of Statistical Inference

Statistical inference is widely used in different fields to make decisions using sample information.

### 8.1 Business and Finance

Businesses use statistical inference to:

- Estimate average customer expenditure.
- Evaluate changes in sales.
- Investigate customer satisfaction.
- Estimate investment-related population characteristics.
- Evaluate financial and business claims.

### 8.2 Healthcare

Healthcare researchers use statistical inference to:

- Estimate the prevalence of diseases.
- Evaluate the effectiveness of medical treatments.
- Compare health outcomes between groups.
- Investigate potential relationships between risk factors and diseases.

### 8.3 Education

Educational institutions use statistical inference to:

- Estimate average student performance.
- Evaluate teaching methods.
- Compare examination outcomes.
- Investigate whether a new learning approach improves student performance.

### 8.4 Data Science

Statistical inference is important in Data Science because it helps data scientists move beyond describing collected data.

It provides a foundation for:

- Estimating population characteristics from datasets.
- Evaluating patterns and differences.
- Measuring uncertainty in estimates.
- Testing claims about data.
- Supporting evidence-based decisions.

---

## 9. Common Mistakes and Misunderstandings

| Incorrect Understanding | Correct Understanding |
|---|---|
| Different samples from the same population must produce identical statistics. | Different samples generally produce different statistics because of sampling variability. |
| A larger sample always guarantees an accurate estimate. | A larger appropriate sample generally improves precision, but sampling bias can still produce misleading results. |
| Standard deviation and standard error measure the same thing. | Standard deviation measures individual data variability, while standard error measures sampling variability of a statistic. |
| An estimate is always equal to the true population parameter. | An estimate is calculated from a sample and may differ from the true population parameter. |
| An estimator and an estimate are identical. | An estimator is a method or rule; an estimate is the numerical result. |
| A 95% confidence interval means there is a 95% probability that the fixed population parameter lies in the calculated interval. | It means approximately 95% of intervals produced by the same procedure over repeated sampling contain the true parameter. |
| A 99% confidence interval is generally narrower than a 95% confidence interval. | A higher confidence level generally produces a wider interval under the same conditions. |
| Failing to reject H₀ means accepting or proving H₀. | Failing to reject H₀ means there is insufficient evidence to reject it. |
| A p-value of 0.03 means there is a 3% probability that H₀ is true. | It means that, assuming H₀ is true, the probability of obtaining a test statistic at least as extreme as the observed one is 3%, in the specified direction or directions. |
| A statistically significant result is always practically important. | Statistical significance does not automatically imply practical importance. |

---

## 10. Formula and Concept Summary

### 10.1 Standard Error of the Sample Mean

When population standard deviation is known:

SE(x̄) = σ / √n

When population standard deviation is unknown:

Estimated SE(x̄) = s / √n

### 10.2 Point Estimation

Population mean:

μ ≈ x̄

Population variance:

σ² ≈ s²

Population standard deviation:

σ ≈ s

Population proportion:

P ≈ p̂

### 10.3 Confidence Interval

General form:

Confidence Interval = Point Estimate ± Margin of Error

Lower Limit = Point Estimate − Margin of Error

Upper Limit = Point Estimate + Margin of Error

### 10.4 Hypothesis Testing Decision Rule

If p-value ≤ α:

Reject H₀.

If p-value > α:

Fail to reject H₀.

### 10.5 Important Symbols

| Symbol | Meaning |
|---|---|
| μ | Population mean |
| σ | Population standard deviation |
| σ² | Population variance |
| x̄ | Sample mean |
| s | Sample standard deviation |
| s² | Sample variance |
| p̂ | Sample proportion |
| n | Sample size |
| SE | Standard error |
| α | Significance level |
| β | Probability of Type II error |
| H₀ | Null hypothesis |
| H₁ or Hₐ | Alternative hypothesis |

---

## 11. Practice Questions

### Part A: Conceptual Questions

**1. Sampling Variability**

Two researchers select different random samples from the same population and calculate different sample means.

a) Why might their results differ?

b) How would increasing the sample size generally affect the variability of their estimates?

**2. Standard Error**

A researcher calculates the standard error of a sample mean.

a) What does the standard error measure?

b) What happens to the standard error when the sample size increases, assuming other conditions remain the same?

**3. Point Estimation**

Explain the difference between an estimator and an estimate using a practical example.

**4. Confidence Intervals**

A researcher calculates a 95% confidence interval for the average monthly income of employees as [12,000 ETB, 14,000 ETB].

Explain what the 95% confidence level means.

**5. Hypothesis Testing**

A researcher tests:

H₀: μ = 5,000 ETB

H₁: μ ≠ 5,000 ETB

The significance level is 0.05, and the p-value is 0.03.

a) What is the statistical decision?

b) What does the p-value mean?

c) Does the result necessarily indicate practical importance? Explain.

### Part B: Numerical Questions

**6. Standard Error**

A researcher selects 100 observations and obtains a sample standard deviation of 30.

Calculate the estimated standard error of the sample mean.

**7. Point Estimation**

A bank selects 250 customers. Among them, 175 use mobile banking.

Calculate the point estimate of the population proportion of customers who use mobile banking.

**8. Confidence Interval**

A researcher obtains a point estimate of 20,000 ETB and a margin of error of 1,500 ETB.

Calculate the confidence interval.

### Solutions

**1. Sampling Variability**

a) The researchers selected different individuals, whose observations may differ. Consequently, their sample means may also differ.

b) Increasing sample size generally reduces the sampling variability of the sample mean and produces more stable estimates.

**2. Standard Error**

a) Standard error measures the sampling variability of a sample statistic.

b) It generally decreases as sample size increases.

**3. Point Estimation**

An estimator is the method used to estimate an unknown parameter, while an estimate is the numerical result obtained from a particular sample.

For example, the sample mean formula is an estimator of the population mean. If it produces 15,000 ETB, that value is the estimate.

**4. Confidence Intervals**

If the researcher repeatedly selects appropriate random samples and constructs confidence intervals using the same procedure, approximately 95% of those intervals will contain the true population mean.

**5. Hypothesis Testing**

a) Since 0.03 < 0.05, reject H₀.

b) Assuming H₀ is true, the probability of obtaining a test statistic at least as extreme as the observed one is 0.03, in the direction or directions specified by H₁.

c) No. Statistical significance does not automatically imply practical importance. The actual size and real-world consequences of the difference must also be considered.

**6. Standard Error**

Given:

s = 30, n = 100

Estimated SE(x̄) = s / √n

= 30 / √100

= 30 / 10

= 3

**Answer: 3**

**7. Point Estimation**

Given:

Number using mobile banking = 175

Sample size = 250

p̂ = 175 / 250

p̂ = 0.70 = 70%

**Answer: 70%**

**8. Confidence Interval**

Given:

Point estimate = 20,000 ETB

Margin of error = 1,500 ETB

Lower limit = 20,000 − 1,500 = 18,500 ETB

Upper limit = 20,000 + 1,500 = 21,500 ETB

**Answer: [18,500, 21,500] ETB**

---

## 12. Conclusion

Statistical inference provides a foundation for making conclusions about populations using sample information.

In this part, we explored how different samples can produce different estimates, how standard error measures sampling variability, and how point estimation provides numerical estimates of unknown population parameters.

We also introduced confidence intervals as a way of expressing uncertainty around estimates and hypothesis testing as a procedure for evaluating claims about populations.

Finally, we distinguished statistical significance from practical significance and examined the possible errors that can occur when making statistical decisions.

The central idea of this part is:

**We do not need to observe an entire population to learn about it. By selecting appropriate samples and applying statistical inference, we can estimate population characteristics and make evidence-based decisions while accounting for uncertainty.**

This knowledge provides an important foundation for Basic Probability and future Data Science studies.
