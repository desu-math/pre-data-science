# Part VI: Relationship Between Variables

## 1. Introduction

Have you ever wondered whether students who study for longer hours tend to achieve higher examination scores? Or whether an increase in advertising expenditure is associated with an increase in company sales?

These questions involve investigating relationships between variables.

In statistics, we often need to understand how two or more variables behave in relation to one another. For example, businesses investigate relationships between income and expenditure, advertising and sales, and product prices and customer demand.

Understanding these relationships helps us identify patterns, make predictions, and support data-driven decisions.

In this part, we will study the fundamental statistical methods used to identify, measure, and interpret relationships between two variables.

## 2. Table of Contents

1. [Learning Objectives](#3-learning-objectives)
2. [Bivariate Data](#4-bivariate-data)
3. [Scatter Plots](#5-scatter-plots)
4. [Covariance](#6-covariance)
5. [Correlation](#7-correlation)
6. [Pearson's Correlation Coefficient](#8-pearsons-correlation-coefficient)
7. [Introduction to Simple Linear Regression](#9-introduction-to-simple-linear-regression)
8. [Correlation vs. Regression](#10-correlation-vs-regression)
9. [Applications in Data Science](#11-applications-in-data-science)
10. [Common Mistakes and Important Distinctions](#12-common-mistakes-and-important-distinctions)
11. [Summary of Important Concepts](#13-summary-of-important-concepts)
12. [Practice Questions with Solutions](#14-practice-questions-with-solutions)
13. [Conclusion](#15-conclusion)

---

## 3. Learning Objectives

After studying this part, you should be able to:

- Explain the meaning of bivariate data.
- Distinguish between univariate and bivariate data.
- Understand how scatter plots represent relationships between variables.
- Interpret the direction of relationships using scatter plots.
- Define covariance and explain its interpretation.
- Distinguish between covariance and correlation.
- Calculate and interpret Pearson's correlation coefficient.
- Explain the meaning of simple linear regression.
- Identify the slope, intercept, and residual of a regression line.
- Understand how correlation and regression are used in Data Science.

---

## 4. Bivariate Data

### 4.1 What Is Bivariate Data?

**Bivariate data** consists of paired observations involving two variables measured on the same statistical units.

In other words, each observation contains two values, one for each variable.

For example, suppose a researcher wants to investigate the relationship between students' study hours and examination scores.

The researcher collects the following information:

| Student | Study Hours (X) | Examination Score (Y) |
|---|---:|---:|
| A | 1 | 40 |
| B | 2 | 50 |
| C | 3 | 60 |
| D | 4 | 70 |
| E | 5 | 80 |

In this example:

- X represents study hours.
- Y represents examination scores.
- Each student provides one pair of observations.

Therefore, the dataset is bivariate because it contains two variables measured for the same students.

### 4.2 Univariate vs. Bivariate Data

**Univariate Data:**

Univariate data involves observations on a single variable.

Example:

The examination scores of five students:

40, 50, 60, 70, 80.

Here, we investigate only one variable: examination score.

**Bivariate Data:**

Bivariate data involves paired observations on two variables.

Example:

The study hours and examination scores of the same five students.

Here, we investigate two variables: study hours and examination score.

| Univariate Data | Bivariate Data |
|---|---|
| Involves one variable. | Involves two variables. |
| Examines the distribution of one variable. | Examines the relationship between two variables. |
| Example: Students' examination scores. | Example: Study hours and examination scores. |

### 4.3 Types of Relationships Between Variables

When investigating two variables, we may observe different patterns.

**A. Positive Relationship**

A positive relationship occurs when two variables tend to move in the same direction.

As one variable increases, the other variable also tends to increase.

Example:

As study hours increase, examination scores may also increase.

**B. Negative Relationship**

A negative relationship occurs when two variables tend to move in opposite directions.

As one variable increases, the other variable tends to decrease.

Example:

As the price of a product increases, the quantity demanded may decrease.

**C. No Apparent Relationship**

This occurs when there is no clear systematic pattern between two variables.

Example:

There may be no apparent relationship between students' shoe sizes and their examination scores.

**Important:** These descriptions refer to patterns of association. Observing that two variables move together does not automatically mean that one variable causes the other.

---

## 5. Scatter Plots

### 5.1 What Is a Scatter Plot?

A **scatter plot** is a graphical method used to display the relationship between two quantitative variables.

Each observation is represented by a point on a two-dimensional coordinate system.

One variable is placed on the horizontal axis (X-axis), while the other variable is placed on the vertical axis (Y-axis).

**Example:**

Consider the following observations:

| Study Hours (X) | Examination Score (Y) |
|---:|---:|
| 1 | 40 |
| 2 | 50 |
| 3 | 60 |
| 4 | 70 |
| 5 | 80 |

The corresponding points are:

(1, 40), (2, 50), (3, 60), (4, 70), and (5, 80).

Plotting these points helps us understand how examination scores change as study hours increase.

### 5.2 Interpreting Scatter Plots

A scatter plot helps us examine three important characteristics of a relationship:

1. Direction.
2. Strength.
3. Form.

#### A. Direction

Direction describes whether the variables tend to move in the same or opposite directions.

- **Positive direction:** Points generally move upward from left to right.
- **Negative direction:** Points generally move downward from left to right.
- **No apparent direction:** Points do not show a clear upward or downward pattern.

#### B. Strength

Strength describes how closely the observations follow a particular pattern.

- **Strong relationship:** Points lie relatively close to a recognizable pattern.
- **Weak relationship:** Points are more widely scattered around the pattern.
- **No apparent relationship:** No clear systematic pattern is visible.

#### C. Form

Form describes the general shape of the relationship.

Common forms include:

- **Linear relationship:** Points follow an approximately straight-line pattern.
- **Nonlinear relationship:** Points follow a curved or other non-straight pattern.

A scatter plot is particularly useful because it helps us identify relationships that may not be adequately described by a single numerical measure.

### 5.3 Importance of Scatter Plots

Scatter plots are useful because they help us:

- Identify positive and negative relationships.
- Observe the strength and form of relationships.
- Detect unusual observations or possible outliers.
- Identify patterns before performing statistical calculations.
- Determine whether a linear relationship may be appropriate for further analysis.

**Important:** A scatter plot should generally be examined before calculating Pearson's correlation coefficient because Pearson's correlation measures linear association, not every possible type of relationship.

---

## 6. Covariance

### 6.1 What Is Covariance?

**Covariance** is a statistical measure that describes how two variables vary together.

It indicates whether two variables tend to move in the same direction or in opposite directions.

To understand covariance, consider how individual observations differ from their respective means.

Suppose we have two variables, X and Y.

For each observation:

- If X is above its mean and Y is also above its mean, their deviations have the same positive sign.
- If X is below its mean and Y is also below its mean, their deviations also have the same sign.
- If one variable is above its mean while the other is below its mean, their deviations have opposite signs.

Covariance combines these paired deviations to describe how the variables vary together.

### 6.2 Formulas for Covariance

There are two commonly used formulas depending on whether we are working with a population or a sample.

**A. Population Covariance**

For a population containing N paired observations:

Cov(X,Y) = Σ[(xᵢ − μₓ)(yᵢ − μᵧ)] / N

Where:

- xᵢ = Individual observation of variable X.
- yᵢ = Corresponding observation of variable Y.
- μₓ = Population mean of X.
- μᵧ = Population mean of Y.
- N = Number of population observations.

**B. Sample Covariance**

For a sample containing n paired observations:

Sₓᵧ = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / (n − 1)

Where:

- x̄ = Sample mean of X.
- ȳ = Sample mean of Y.
- n = Number of paired observations.
- n − 1 = Degrees of freedom.

The sample covariance formula uses n − 1 rather than n, following the usual sample covariance calculation.

### 6.3 Worked Example: Calculating Covariance

Suppose we collect the following observations:

| X | Y |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |

Calculate the population and sample covariance.

**Step 1: Calculate the means.**

Mean of X:

x̄ = (1 + 2 + 3) / 3 = 2

Mean of Y:

ȳ = (2 + 4 + 6) / 3 = 4

**Step 2: Calculate the deviations and their products.**

| X | Y | X − x̄ | Y − ȳ | (X − x̄)(Y − ȳ) |
|---:|---:|---:|---:|---:|
| 1 | 2 | -1 | -2 | 2 |
| 2 | 4 | 0 | 0 | 0 |
| 3 | 6 | 1 | 2 | 2 |
| **Total** | | | | **4** |

Therefore:

Σ[(xᵢ − x̄)(yᵢ − ȳ)] = 4

**Step 3: Calculate population covariance.**

Cov(X,Y) = 4 / 3

Cov(X,Y) ≈ 1.33

**Step 4: Calculate sample covariance.**

Sₓᵧ = 4 / (3 − 1)

Sₓᵧ = 2

Therefore:

- Population covariance ≈ 1.33.
- Sample covariance = 2.

### 6.4 Interpretation of Covariance

The sign of covariance provides information about the direction of the relationship.

| Covariance | Interpretation |
|---|---|
| Positive | The variables tend to move in the same direction. |
| Negative | The variables tend to move in opposite directions. |
| Zero | There is no linear co-variation according to the covariance measure. |

**Positive covariance:**

When X increases above its mean, Y tends to increase above its mean as well.

**Negative covariance:**

When X increases above its mean, Y tends to fall below its mean, and vice versa.

**Zero covariance:**

The positive and negative products of paired deviations balance out.

However, zero covariance does not necessarily mean that the variables are completely unrelated. They may have a nonlinear relationship.

### 6.5 Limitations of Covariance

Although covariance describes the direction of a relationship, it has an important limitation.

Its numerical magnitude depends on the measurement units of the variables.

For example, measuring income in Birr rather than thousands of Birr changes the numerical value of covariance.

Therefore, covariance is not suitable for comparing the strength of relationships measured using different units.

To overcome this limitation, we use correlation.

---

## 7. Correlation

### 7.1 What Is Correlation?

**Correlation** is a statistical measure that describes the direction and strength of the relationship between two variables.

Unlike covariance, correlation is standardized and does not depend on the measurement units of the variables.

Correlation helps us understand:

- Whether two variables tend to move in the same or opposite directions.
- How strongly they are associated.
- Whether their relationship is positive, negative, or has no linear association.

### 7.2 Difference Between Covariance and Correlation

Covariance and correlation are related, but they provide different information.

| Covariance | Correlation |
|---|---|
| Measures how two variables vary together. | Measures the direction and strength of linear association. |
| Indicates the direction through its sign. | Indicates both direction and standardized strength. |
| Depends on measurement units. | Is unit-free. |
| Its magnitude is not restricted to a fixed interval. | Pearson's correlation lies between -1 and +1. |
| Difficult to compare across different measurement scales. | Easier to compare across different measurement scales. |

### 7.3 Understanding the Correlation Coefficient

The correlation coefficient describes the direction and strength of a linear relationship.

Its value ranges from -1 to +1.

- **+1:** Perfect positive linear relationship.
- **-1:** Perfect negative linear relationship.
- **0:** No linear correlation.

Values between these limits indicate different degrees of linear association.

For example:

| Correlation Coefficient | General Interpretation |
|---:|---|
| +1.00 | Perfect positive linear correlation |
| +0.90 | Strong positive linear correlation |
| +0.50 | Positive linear correlation |
| 0.00 | No linear correlation |
| -0.50 | Negative linear correlation |
| -0.90 | Strong negative linear correlation |
| -1.00 | Perfect negative linear correlation |

**Note:** The descriptions of weak, moderate, and strong correlation are general guidelines. There are no universal numerical boundaries that apply to every research field.

### 7.4 Important Characteristics of Correlation

1. **Direction:** The sign indicates whether the relationship is positive or negative.
2. **Strength:** The absolute value indicates the strength of linear association.
3. **Unit-free:** Correlation does not depend on the measurement units.
4. **Symmetry:** The correlation between X and Y is the same as the correlation between Y and X.
5. **Bounded:** Its value always lies between -1 and +1 for Pearson's correlation.
6. **Sensitivity to outliers:** Unusual observations can substantially affect the correlation coefficient.

**Important:** A correlation of zero indicates no linear association, but a nonlinear relationship may still exist.

---

## 8. Pearson's Correlation Coefficient

### 8.1 What Is Pearson's Correlation Coefficient?

**Pearson's correlation coefficient** is a statistical measure used to quantify the direction and strength of the linear relationship between two quantitative variables.

It is commonly represented by the symbol r when calculated from sample data.

Pearson's correlation coefficient is obtained by standardizing covariance using the standard deviations of the two variables.

### 8.2 Formula for Pearson's Correlation Coefficient

The sample Pearson correlation coefficient is:

r = Sₓᵧ / (Sₓ × Sᵧ)

Where:

- Sₓᵧ = Sample covariance between X and Y.
- Sₓ = Sample standard deviation of X.
- Sᵧ = Sample standard deviation of Y.

An equivalent computational formula is:

r = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / √{Σ(xᵢ − x̄)² × Σ(yᵢ − ȳ)²}

Both formulas produce the same correlation coefficient.

### 8.3 Worked Example: Calculating Pearson's Correlation

Consider the following paired observations:

| X | Y |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |

Calculate Pearson's correlation coefficient.

**Step 1: Calculate the means.**

x̄ = (1 + 2 + 3) / 3 = 2

ȳ = (2 + 4 + 6) / 3 = 4

**Step 2: Calculate the deviations and required products.**

| X | Y | X − x̄ | Y − ȳ | Product of Deviations | (X − x̄)² | (Y − ȳ)² |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | -1 | -2 | 2 | 1 | 4 |
| 2 | 4 | 0 | 0 | 0 | 0 | 0 |
| 3 | 6 | 1 | 2 | 2 | 1 | 4 |
| **Total** | | | | **4** | **2** | **8** |

**Step 3: Substitute into the formula.**

r = 4 / √(2 × 8)

r = 4 / √16

r = 4 / 4

**r = +1**

### 8.4 Interpretation of the Result

The calculated correlation coefficient is +1.

This indicates a perfect positive linear relationship between X and Y.

In this example, every increase in X is associated with a proportional increase in Y, and all observations lie exactly on a straight line.

### 8.5 Limitations of Pearson's Correlation

Although Pearson's correlation is useful, it has several limitations:

1. **Measures linear association:** It may fail to describe a strong nonlinear relationship.
2. **Sensitive to outliers:** A single unusual observation can change the coefficient considerably.
3. **Does not establish causation:** A high correlation does not prove that one variable causes changes in another.
4. **Requires variation in both variables:** If either variable has zero variance, Pearson's correlation is undefined.

### 8.6 Correlation Does Not Mean Causation

One of the most important principles in statistical analysis is that correlation does not necessarily imply causation.

Suppose a researcher observes a positive correlation between advertising expenditure and company sales.

This means that higher advertising expenditure tends to be associated with higher sales in the observed data.

However, it does not automatically prove that advertising expenditure caused the increase in sales.

Other factors, such as product quality, market demand, seasonal changes, or economic conditions, may also influence sales.

Therefore, correlation identifies an association, but additional evidence and an appropriate research design are needed to establish a causal relationship.

---

## 9. Introduction to Simple Linear Regression

### 9.1 What Is Regression?

**Regression analysis** is a statistical method used to describe the relationship between a dependent variable and one or more independent variables.

It helps us understand how a dependent variable changes in relation to an independent variable and can be used to make predictions.

In this part, we focus on **simple linear regression**, which involves only two variables:

- One independent variable (X).
- One dependent variable (Y).

**Example:**

A company wants to investigate how advertising expenditure is related to sales revenue.

- Advertising expenditure is the independent variable.
- Sales revenue is the dependent variable.

The company can use regression analysis to estimate sales revenue for different advertising expenditure levels.

### 9.2 Simple Linear Regression Equation

The equation of a simple linear regression line is:

ŷ = b₀ + b₁x

Where:

- ŷ = Predicted value of the dependent variable.
- x = Value of the independent variable.
- b₀ = Estimated intercept.
- b₁ = Estimated slope.

The regression equation represents a straight line used to describe the estimated relationship between X and Y.

### 9.3 Understanding the Slope and Intercept

**A. Slope (b₁)**

The slope represents the estimated change in the predicted value of Y when X increases by one unit.

A positive slope indicates an upward relationship, while a negative slope indicates a downward relationship.

**B. Intercept (b₀)**

The intercept represents the predicted value of Y when X equals zero.

However, the intercept may not always have a meaningful practical interpretation, particularly when X = 0 is outside the observed data range or is not relevant to the situation.

### 9.4 Estimating the Regression Line Using Least Squares

A common method for estimating a simple linear regression line is called the **least squares method**.

The method selects the line that minimizes the sum of squared residuals.

A residual is the difference between an observed value and its corresponding predicted value.

Residual = Observed value − Predicted value

eᵢ = yᵢ − ŷᵢ

The least squares method minimizes:

SSE = Σ(yᵢ − ŷᵢ)²

Where SSE represents the sum of squared errors or residuals.

The estimated slope is:

b₁ = Sₓᵧ / Sₓ²

Where:

- Sₓᵧ = Sample covariance between X and Y.
- Sₓ² = Sample variance of X.

The estimated intercept is:

b₀ = ȳ − b₁x̄

These formulas provide the coefficients of the fitted regression line.

### 9.5 Worked Example: Simple Linear Regression

Consider the following observations:

| X | Y |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |

Find the simple linear regression equation.

**Step 1: Calculate the means.**

x̄ = (1 + 2 + 3) / 3 = 2

ȳ = (2 + 4 + 6) / 3 = 4

**Step 2: Calculate the sample covariance and sample variance of X.**

From the previous covariance example:

Sₓᵧ = 2

For the sample variance of X:

Sₓ² = [(1 − 2)² + (2 − 2)² + (3 − 2)²] / (3 − 1)

Sₓ² = (1 + 0 + 1) / 2

Sₓ² = 1

**Step 3: Calculate the slope.**

b₁ = Sₓᵧ / Sₓ²

b₁ = 2 / 1

b₁ = 2

**Step 4: Calculate the intercept.**

b₀ = ȳ − b₁x̄

b₀ = 4 − (2 × 2)

b₀ = 0

**Step 5: Write the regression equation.**

ŷ = b₀ + b₁x

Therefore:

**ŷ = 2x**

### 9.6 Making Predictions Using the Regression Equation

Suppose we want to predict the value of Y when X = 4.

Using:

ŷ = 2x

Substitute x = 4:

ŷ = 2 × 4

**ŷ = 8**

Therefore, the predicted value of Y is 8.

This demonstrates how regression can be used to estimate an unknown value based on the relationship observed in existing data.

**Important:** A prediction should be interpreted carefully. Predictions far outside the observed range of X are called extrapolations and may be unreliable.

### 9.7 Important Properties of the Least Squares Regression Line

For simple linear regression with an intercept:

1. The fitted line minimizes the sum of squared residuals.
2. The fitted line passes through the point (x̄, ȳ).
3. The slope describes the estimated change in Y for a one-unit increase in X.
4. The intercept gives the predicted value of Y when X = 0.
5. The residual represents the difference between an observed value and its predicted value.

**Important:** Regression describes an estimated relationship and supports prediction. It does not automatically establish a cause-and-effect relationship.

---

## 10. Correlation vs. Regression

Correlation and regression are related statistical methods, but they have different purposes.

| Correlation | Regression |
|---|---|
| Measures the direction and strength of linear association. | Describes the relationship between dependent and independent variables. |
| Does not distinguish between dependent and independent variables. | Distinguishes between dependent and independent variables. |
| Treats X and Y symmetrically. | Treats X and Y differently. |
| Produces a correlation coefficient. | Produces a regression equation. |
| Pearson's coefficient ranges from -1 to +1. | The slope and intercept are not restricted to this interval. |
| Mainly used to measure linear association. | Commonly used to estimate and predict values. |

**Example:**

Suppose a researcher investigates the relationship between study hours and examination scores.

- Correlation measures the direction and strength of the linear association between study hours and examination scores.
- Regression provides an equation that can be used to predict examination scores from study hours.

Both methods help us understand relationships, but they answer different questions.

---

## 11. Applications in Data Science

Understanding relationships between variables is essential in Data Science because many analytical tasks involve identifying patterns and making predictions.

### 11.1 Business and Finance

Businesses use statistical relationships to investigate:

- Income and expenditure.
- Advertising expenditure and sales.
- Product prices and customer demand.
- Interest rates and investment decisions.

For example, a company may investigate whether advertising expenditure is associated with higher sales revenue.

### 11.2 Education

Educational institutions may investigate relationships between:

- Study hours and examination scores.
- Class attendance and academic performance.
- Learning resources and student achievement.

These relationships can help institutions understand factors associated with academic performance.

### 11.3 Healthcare

Healthcare researchers may investigate relationships between:

- Age and blood pressure.
- Exercise frequency and body weight.
- Medication dosage and treatment response.

Statistical analysis can help identify patterns that support further medical research.

### 11.4 Predictive Modeling

Regression analysis provides a foundation for predictive modeling.

For example, a business may use historical information about advertising expenditure and sales to estimate future sales.

More advanced predictive models build on statistical concepts such as relationships between variables.

---

## 12. Common Mistakes and Important Distinctions

The following distinctions are important when studying relationships between variables.

| Common Mistake | Correct Understanding |
|---|---|
| Treating bivariate data as two unrelated datasets. | Bivariate data contains paired observations from the same statistical units. |
| Assuming a positive relationship means one variable causes the other. | Positive association does not establish causation. |
| Assuming every relationship is linear. | Relationships can be linear or nonlinear. |
| Interpreting positive covariance as strong correlation. | Covariance indicates direction, while correlation measures standardized linear association. |
| Comparing covariance values without considering measurement units. | Covariance depends on the units of both variables. |
| Assuming correlation measures every possible relationship. | Pearson's correlation measures linear association. |
| Assuming zero correlation means no relationship exists. | A nonlinear relationship may exist even when Pearson's correlation is zero. |
| Assuming correlation must be positive. | Correlation can be positive, negative, or zero. |
| Assuming a correlation of +0.90 proves causation. | It indicates strong positive linear association, not causation. |
| Confusing correlation with regression. | Correlation measures association; regression estimates a relationship and supports prediction. |
| Interpreting the regression intercept as always meaningful. | Its practical meaning depends on whether X = 0 is relevant. |
| Assuming a regression prediction is always accurate. | Predictions involve uncertainty and may be unreliable outside the observed data range. |

---

## 13. Summary of Important Concepts

| Concept | Meaning |
|---|---|
| Univariate Data | Data involving one variable. |
| Bivariate Data | Data involving paired observations on two variables. |
| Positive Relationship | Two variables tend to move in the same direction. |
| Negative Relationship | Two variables tend to move in opposite directions. |
| Scatter Plot | A graph used to display the relationship between two quantitative variables. |
| Linear Relationship | A relationship that follows an approximately straight-line pattern. |
| Nonlinear Relationship | A relationship that follows a non-straight pattern. |
| Covariance | A measure describing how two variables vary together. |
| Population Covariance | Covariance calculated using population means and divided by N. |
| Sample Covariance | Covariance calculated using sample means and divided by n − 1. |
| Correlation | A standardized measure of the direction and strength of linear association. |
| Pearson's Correlation Coefficient | A measure of the direction and strength of the linear relationship between two quantitative variables. |
| Positive Correlation | Indicates positive linear association. |
| Negative Correlation | Indicates negative linear association. |
| Zero Correlation | Indicates no linear association according to the correlation coefficient. |
| Regression Analysis | A method used to describe relationships and estimate or predict a dependent variable. |
| Simple Linear Regression | Regression involving one independent variable and one dependent variable. |
| Independent Variable | The variable used to explain or predict another variable. |
| Dependent Variable | The variable being explained or predicted. |
| Regression Line | The fitted straight line representing the estimated relationship. |
| Slope | Estimated change in predicted Y for a one-unit increase in X. |
| Intercept | Predicted value of Y when X equals zero. |
| Residual | Difference between an observed value and its predicted value. |
| Least Squares Method | A method that estimates a regression line by minimizing the sum of squared residuals. |

### Important Formulas

**1. Population Covariance**

Cov(X,Y) = Σ[(xᵢ − μₓ)(yᵢ − μᵧ)] / N

**2. Sample Covariance**

Sₓᵧ = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / (n − 1)

**3. Pearson's Correlation Coefficient**

r = Sₓᵧ / (Sₓ × Sᵧ)

**4. Equivalent Pearson Correlation Formula**

r = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / √{Σ(xᵢ − x̄)² × Σ(yᵢ − ȳ)²}

**5. Simple Linear Regression Equation**

ŷ = b₀ + b₁x

**6. Regression Slope**

b₁ = Sₓᵧ / Sₓ²

**7. Regression Intercept**

b₀ = ȳ − b₁x̄

**8. Residual**

eᵢ = yᵢ − ŷᵢ

**9. Sum of Squared Residuals**

SSE = Σ(yᵢ − ŷᵢ)²

---

## 14. Practice Questions with Solutions

These questions are designed to test your understanding of the fundamental concepts introduced in this part.

### Question 1: Bivariate Data and Relationships

A researcher collects the following information from five students:

| Student | Study Hours | Examination Score |
|---|---:|---:|
| A | 1 | 45 |
| B | 2 | 55 |
| C | 3 | 65 |
| D | 4 | 75 |
| E | 5 | 85 |

Answer the following questions:

a) Is the dataset univariate or bivariate?

b) Identify the two variables.

c) What type of relationship appears to exist between the variables?

d) Which graphical method would be appropriate for displaying the relationship?

**Solution:**

a) The dataset is bivariate because it contains two variables measured for the same students.

b) The two variables are study hours and examination scores.

c) A positive linear relationship appears to exist because examination scores increase as study hours increase.

d) A scatter plot is appropriate because it displays paired observations and helps us examine the relationship between two quantitative variables.

### Question 2: Understanding Covariance

Suppose the covariance between household income and household expenditure is positive.

a) What does this indicate about the direction of the relationship?

b) Does positive covariance necessarily indicate a strong relationship?

c) Why is covariance not suitable for directly comparing the strength of relationships measured in different units?

**Solution:**

a) Positive covariance indicates that household income and expenditure tend to move in the same direction.

b) No. Covariance indicates the direction of co-variation, but its magnitude depends on the measurement units. Correlation is used to measure standardized linear association.

c) Because changing the measurement units of either variable changes the numerical value of covariance.

### Question 3: Interpreting Correlation

A researcher calculates a Pearson correlation coefficient of r = -0.85 between product price and quantity demanded.

a) Interpret the result.

b) Does this prove that increasing the price causes a decrease in quantity demanded?

c) What is the range of possible values of Pearson's correlation coefficient?

**Solution:**

a) The value -0.85 indicates a strong negative linear relationship between product price and quantity demanded.

b) No. Correlation does not establish causation. Other factors may influence the relationship, and additional evidence is required to establish a causal effect.

c) Pearson's correlation coefficient ranges from -1 to +1.

### Question 4: Covariance Calculation

Consider the following paired observations:

| X | Y |
|---:|---:|
| 1 | 3 |
| 2 | 5 |
| 3 | 7 |

Calculate:

a) The mean of X and Y.

b) The sum of the products of deviations.

c) The population covariance.

d) The sample covariance.

**Solution:**

a) Calculate the means:

x̄ = (1 + 2 + 3) / 3 = 2

ȳ = (3 + 5 + 7) / 3 = 5

b) Calculate the products of deviations:

| X | Y | X − x̄ | Y − ȳ | Product |
|---:|---:|---:|---:|---:|
| 1 | 3 | -1 | -2 | 2 |
| 2 | 5 | 0 | 0 | 0 |
| 3 | 7 | 1 | 2 | 2 |
| **Total** | | | | **4** |

c) Population covariance:

Cov(X,Y) = 4 / 3

Cov(X,Y) ≈ 1.33

d) Sample covariance:

Sₓᵧ = 4 / (3 − 1)

Sₓᵧ = 2

### Question 5: Pearson's Correlation

Using the observations in Question 4, calculate Pearson's correlation coefficient.

**Solution:**

From Question 4:

Σ[(xᵢ − x̄)(yᵢ − ȳ)] = 4

Σ(xᵢ − x̄)² = 2

Σ(yᵢ − ȳ)² = 8

Using:

r = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / √{Σ(xᵢ − x̄)² × Σ(yᵢ − ȳ)²}

r = 4 / √(2 × 8)

r = 4 / 4

**r = +1**

Therefore, the variables have a perfect positive linear relationship.

### Question 6: Simple Linear Regression

A researcher obtains the following regression equation relating study hours (X) to examination scores (Y):

ŷ = 35 + 8x

Answer the following questions:

a) Identify the slope and intercept.

b) Interpret the slope.

c) Interpret the intercept.

d) Predict the examination score for a student who studies for 5 hours.

**Solution:**

a)

- Slope (b₁) = 8.
- Intercept (b₀) = 35.

b) The slope indicates that each additional study hour is associated with an estimated increase of 8 points in the predicted examination score.

c) The intercept indicates that the predicted examination score is 35 when study hours equal zero. Its practical meaning depends on whether zero study hours is relevant to the situation.

d) Substitute x = 5:

ŷ = 35 + 8(5)

ŷ = 35 + 40

**ŷ = 75**

The predicted examination score is 75.

### Question 7: Correlation and Regression

Explain the difference between correlation and regression using an example.

**Solution:**

Correlation measures the direction and strength of the linear association between two variables.

Regression describes the relationship between a dependent variable and an independent variable and provides an equation that can be used for estimation or prediction.

For example, when investigating study hours and examination scores:

- Correlation tells us how strongly and in what direction the variables are linearly associated.
- Regression provides an equation for predicting examination scores based on study hours.

### Question 8: Integrated Statistical Interpretation

A company investigates the relationship between advertising expenditure and sales revenue. After collecting data, it obtains a Pearson correlation coefficient of r = +0.90.

The company then estimates the regression equation:

ŷ = 20 + 3x

Answer the following questions:

a) Interpret the correlation coefficient.

b) Identify the dependent and independent variables.

c) Interpret the slope.

d) Predict sales revenue when advertising expenditure is 10 units.

e) Does the correlation prove that advertising expenditure causes sales revenue to increase? Explain.

**Solution:**

a) The correlation coefficient of +0.90 indicates a strong positive linear association between advertising expenditure and sales revenue.

b)

- Independent variable: Advertising expenditure.
- Dependent variable: Sales revenue.

c) The slope of 3 indicates that a one-unit increase in advertising expenditure is associated with an estimated increase of 3 units in predicted sales revenue.

d) Substitute x = 10:

ŷ = 20 + 3(10)

ŷ = 20 + 30

**ŷ = 50**

The predicted sales revenue is 50 units.

e) No. A strong positive correlation does not prove causation. Other factors, such as market demand, product quality, and seasonal changes, may also influence sales revenue.

---

## 15. Conclusion

Understanding relationships between variables is an important part of statistical analysis.

In this part, we studied how bivariate data can be used to investigate relationships between two variables. We learned how scatter plots help us visualize these relationships, how covariance describes the direction of co-variation, and how Pearson's correlation coefficient measures the direction and strength of linear association.

We also introduced simple linear regression, which provides a mathematical equation for describing relationships and making predictions.

These concepts establish an important foundation for Data Science because identifying relationships and making predictions are central activities in data analysis.

In the next part, we will study **Introduction to Statistical Inference**, where we will learn how information obtained from a sample can be used to estimate population characteristics and make statistical conclusions.

**Remember:** Identifying a relationship between variables is an important step in statistical analysis, but interpreting that relationship correctly is just as important as calculating it.
