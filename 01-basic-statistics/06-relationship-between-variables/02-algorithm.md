# Part VI: Relationship Between Variables — Algorithms and Python Implementation

## 1. Introduction

In this part, we implement Python algorithms to examine the relationship between two variables.

The following topics are covered:

1. Scatter Plot
2. Population and Sample Covariance
3. Pearson's Correlation Coefficient
4. Simple Linear Regression
5. Prediction Using Simple Linear Regression
6. Calculation of Regression Residuals

---

## 2. Scatter Plot

### Description

A scatter plot is a graphical representation of the relationship between two variables. Each point represents a pair of observations from the two variables.

It helps us identify the direction, strength, and general pattern of a relationship.

### Algorithm

**Input:** Two lists of numerical observations, X and Y.

**Output:** A scatter plot.

1. Import the Matplotlib library.
2. Accept two lists of numerical observations.
3. Check whether both lists have equal lengths and are not empty.
4. Create a scatter plot using the corresponding observations.
5. Add a title and labels for both axes.
6. Display the plot.

### Python Implementation

```python
import matplotlib.pyplot as plt

def scatter_plot(x, y):
    # Check whether both datasets have equal lengths and are not empty
    if len(x) != len(y) or len(x) == 0:
        raise ValueError("The variables must have equal lengths and must not be empty.")

    # Create the scatter plot
    plt.scatter(x, y)

    # Add title and axis labels
    plt.title("Scatter Plot of Two Variables")
    plt.xlabel("X")
    plt.ylabel("Y")

    # Display the plot
    plt.show()
```

### Example

```python
study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

examination_score = [45, 55, 70, 73, 75, 75, 71, 66, 59, 56]

scatter_plot(study_hours, examination_score)
```

### Interpretation

The scatter plot shows that examination scores initially increase with study hours but begin to decrease after approximately six hours.

This suggests a curved relationship rather than a clear linear pattern.

**Important:** A scatter plot should be examined before applying correlation or linear regression because it helps us identify the general pattern of the relationship.

---

## 3. Population and Sample Covariance

### Description

Covariance measures how two variables vary together.

- Positive covariance: The variables tend to move in the same direction.
- Negative covariance: The variables tend to move in opposite directions.
- Zero covariance: There is no linear co-variation.

We distinguish between population covariance and sample covariance.

### Mathematical Formulas

**Population covariance:**

Cov(X,Y) = Σ[(xᵢ − μₓ)(yᵢ − μᵧ)] / N

**Sample covariance:**

Sxy = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / (n − 1)

### Algorithm

**Input:** Two lists of numerical observations and the type of data (population or sample).

**Output:** Covariance.

1. Accept two lists of numerical observations.
2. Check whether both lists have equal lengths and are not empty.
3. If sample covariance is requested, ensure that the number of observations is at least two.
4. Calculate the arithmetic mean of each variable.
5. Calculate the deviation of each observation from its corresponding mean.
6. Multiply the corresponding deviations of the two variables.
7. Calculate the sum of the products.
8. Divide the sum by:
   - N for population covariance.
   - n − 1 for sample covariance.
9. Return the covariance.

### Python Implementation

```python
def covariance(x, y, data_type='population'):

    # Check whether both datasets have equal lengths and are not empty
    if len(x) != len(y) or len(x) == 0:
        raise ValueError("The variables must have equal lengths and must not be empty.")

    # Normalize the input to lowercase
    data_type = data_type.lower()

    # Check the validity of the data type
    if data_type not in ['population', 'sample']:
        raise ValueError("Data type must be either 'population' or 'sample'.")

    # Sample covariance requires at least two observations
    if data_type == 'sample' and len(x) < 2:
        raise ValueError("Sample covariance requires at least two observations.")

    # Calculate the means
    mean_x = sum(x) / len(x)
    mean_y = sum(y) / len(y)

    # Calculate deviations from the means
    dev_x = [i - mean_x for i in x]
    dev_y = [i - mean_y for i in y]

    # Multiply corresponding deviations
    products = [dev_x[i] * dev_y[i] for i in range(len(x))]

    # Calculate covariance
    if data_type == 'population':
        cov = sum(products) / len(x)
    else:
        cov = sum(products) / (len(x) - 1)

    return cov
```

### Example

```python
study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

examination_score = [45, 55, 70, 73, 75, 75, 71, 66, 59, 56]

print("Population Covariance:",
      covariance(study_hours, examination_score, 'population'))

print("Sample Covariance:",
      covariance(study_hours, examination_score, 'sample'))
```

### Interpretation

The covariance indicates the direction of the relationship between study hours and examination scores.

However, its magnitude depends on the measurement units of the variables. Therefore, covariance alone is not suitable for measuring the standardized strength of a relationship.

---

## 4. Pearson's Correlation Coefficient

### Description

Pearson's correlation coefficient measures the direction and strength of the linear relationship between two numerical variables.

Unlike covariance, correlation is unit-free and always lies between -1 and +1.

### Mathematical Formula

r = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / √[Σ(xᵢ − x̄)² × Σ(yᵢ − ȳ)²]

### Algorithm

**Input:** Two lists of numerical observations, X and Y.

**Output:** Pearson's correlation coefficient.

1. Accept two lists of numerical observations.
2. Check whether both lists have equal lengths and contain at least two observations.
3. Calculate the mean of each variable.
4. Calculate the deviations of each observation from its corresponding mean.
5. Calculate the squared deviations for both variables.
6. Multiply the corresponding deviations of the two variables.
7. Calculate the sum of the products of deviations.
8. Calculate the sum of squared deviations for each variable.
9. Check whether either variable has zero variance.
10. Calculate Pearson's correlation coefficient using the formula.
11. Return the result.

### Python Implementation

```python
def pearson_correlation(x, y):

    # Check whether both datasets have equal lengths and at least two observations
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("The variables must have equal lengths and at least two observations.")

    # Calculate the means
    mean_x = sum(x) / len(x)
    mean_y = sum(y) / len(y)

    # Calculate deviations from the means
    dev_x = [i - mean_x for i in x]
    dev_y = [i - mean_y for i in y]

    # Calculate squared deviations
    dev_x_square = [i ** 2 for i in dev_x]
    dev_y_square = [i ** 2 for i in dev_y]

    # Multiply corresponding deviations
    products = [dev_x[i] * dev_y[i] for i in range(len(x))]

    # Calculate the required sums
    sum_product = sum(products)
    sum_dev_x_square = sum(dev_x_square)
    sum_dev_y_square = sum(dev_y_square)

    # Correlation is undefined if either variable has zero variance
    if sum_dev_x_square == 0 or sum_dev_y_square == 0:
        raise ValueError("Correlation is undefined when a variable has zero variance.")

    # Calculate Pearson's correlation coefficient
    r = sum_product / (
        (sum_dev_x_square ** 0.5) * (sum_dev_y_square ** 0.5)
    )

    return r
```

### Example

```python
study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

examination_score = [45, 55, 70, 73, 75, 75, 71, 66, 59, 56]

r = pearson_correlation(study_hours, examination_score)

print("Pearson Correlation Coefficient:", r)
```

### Interpretation

The coefficient indicates the direction and strength of the linear relationship.

General interpretation:

- r close to +1: Strong positive linear relationship.
- r close to -1: Strong negative linear relationship.
- r close to 0: Weak or no linear relationship.

For our example, the coefficient is approximately:

r = 0.1813

This indicates a weak positive linear association.

**Important:** A correlation close to zero does not necessarily mean that two variables are unrelated. They may have a nonlinear relationship.

---

## 5. Simple Linear Regression

### Description

Simple linear regression is a statistical method used to estimate the relationship between one independent variable and one dependent variable through a straight-line equation.

The regression equation is:

ŷ = b₀ + b₁x

Where:

- ŷ = Predicted value of the dependent variable.
- b₀ = Intercept.
- b₁ = Slope.
- x = Independent variable.

### Mathematical Formulas

**Slope:**

b₁ = Sxy / Sx²

**Intercept:**

b₀ = ȳ − b₁x̄

Where:

- Sxy = Sample covariance between X and Y.
- Sx² = Sample variance of X.
- x̄ = Mean of X.
- ȳ = Mean of Y.

### Algorithm

**Input:** Two lists of numerical observations, X and Y.

**Output:** Intercept and slope of the regression equation.

1. Accept two lists of numerical observations.
2. Check whether both lists have equal lengths and at least two observations.
3. Calculate the mean of X and Y.
4. Calculate the sample covariance of X and Y.
5. Calculate the sample variance of X.
6. Check whether the variance of X is zero.
7. Calculate the slope (b₁) by dividing the sample covariance by the sample variance of X.
8. Calculate the intercept (b₀).
9. Return the intercept and slope.

### Python Implementation

```python
def simple_linear_regression(x, y):

    # Check whether both datasets have equal lengths and at least two observations
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("The variables must have equal lengths and at least two observations.")

    # Calculate the means
    mean_x = sum(x) / len(x)
    mean_y = sum(y) / len(y)

    # Calculate sample covariance and sample variance of X
    cov = covariance(x, y, 'sample')
    var_x = covariance(x, x, 'sample')

    # Regression slope is undefined when X has zero variance
    if var_x == 0:
        raise ValueError("Regression is undefined when X has zero variance.")

    # Calculate the slope
    slope = cov / var_x

    # Calculate the intercept
    intercept = mean_y - (slope * mean_x)

    return intercept, slope
```

### Example

```python
study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

examination_score = [45, 55, 70, 73, 75, 75, 71, 66, 59, 56]

intercept, slope = simple_linear_regression(study_hours, examination_score)

print("Intercept:", intercept)
print("Slope:", slope)
```

### Interpretation

The regression equation for our example is approximately:

ŷ = 61.1333 + 0.6121x

The slope indicates that the fitted linear model estimates an average increase of approximately 0.6121 examination-score points for each additional study hour.

However, the scatter plot shows a curved pattern. Therefore, this straight-line model does not adequately represent the overall relationship.

---

## 6. Prediction Using Simple Linear Regression

### Description

After developing a simple linear regression model, we can use its equation to estimate the dependent variable corresponding to a given value of the independent variable.

### Mathematical Formula

ŷ = b₀ + b₁x

### Algorithm

**Input:** Intercept, slope, and a value of the independent variable.

**Output:** Predicted value of the dependent variable.

1. Accept the intercept, slope, and independent-variable value.
2. Substitute the values into the regression equation.
3. Calculate the predicted dependent-variable value.
4. Return the result.

### Python Implementation

```python
def predict_values(b0, b1, x):

    # Calculate the predicted value using the regression equation
    y_predicted = b0 + (b1 * x)

    return y_predicted
```

### Example

```python
# Predict the examination score for a student studying 8.3 hours
predicted_score = predict_values(intercept, slope, 8.3)

print("Predicted Examination Score:", predicted_score)
```

### Interpretation

Using our regression equation:

ŷ = 61.1333 + 0.6121(8.3)

The predicted examination score is approximately:

ŷ = 66.21

This is an estimated value produced by the fitted linear model, not necessarily the actual examination score.

---

## 7. Calculation of Regression Residuals

### Description

A regression residual is the difference between an observed dependent-variable value and its corresponding predicted value.

Residuals help us examine how well a regression model predicts the observed data.

### Mathematical Formula

eᵢ = yᵢ − ŷᵢ

Where:

- eᵢ = Residual.
- yᵢ = Observed value.
- ŷᵢ = Predicted value.

### Algorithm

**Input:** Two lists containing observed and predicted values.

**Output:** A list of regression residuals.

1. Accept the observed and predicted values.
2. Check whether both lists have equal lengths and are not empty.
3. Subtract each predicted value from its corresponding observed value.
4. Store the differences in a new list.
5. Return the residuals.

### Python Implementation

```python
def calculate_residuals(y, y_predicted):

    # Check whether both lists have equal lengths and are not empty
    if len(y) != len(y_predicted) or len(y) == 0:
        raise ValueError("The variables must have equal lengths and must not be empty.")

    # Calculate the residuals
    residuals = [y[i] - y_predicted[i] for i in range(len(y))]

    return residuals
```

### Example

```python
# Calculate predicted values for all study hours
y_predicted = [
    predict_values(intercept, slope, i)
    for i in study_hours
]

# Calculate residuals
residuals = calculate_residuals(examination_score, y_predicted)

print("Predicted Values:", y_predicted)
print("Regression Residuals:", residuals)
```

### Interpretation

Residuals indicate the differences between actual and predicted examination scores.

- Positive residual: Actual score is greater than predicted score.
- Negative residual: Actual score is smaller than predicted score.
- Zero residual: Actual score equals predicted score.

Large absolute residuals indicate that the model predicts those observations poorly.

Furthermore, systematic patterns in residuals may suggest that the fitted regression model does not adequately represent the relationship.

---

## 8. Common Mistakes and Important Considerations

1. **Unequal dataset lengths:** Each observation in X must correspond to an observation in Y. Therefore, both datasets must have equal lengths.

2. **Sample covariance with one observation:** Sample covariance requires at least two observations because its denominator is n − 1.

3. **Zero variance:** Pearson's correlation is undefined if either variable has zero variance. Similarly, simple linear regression cannot calculate its slope if the independent variable has zero variance.

4. **Confusing covariance and correlation:** Covariance indicates the direction of joint variation, while Pearson's correlation measures the direction and standardized strength of linear association.

5. **Ignoring scatter plots:** A numerical correlation coefficient alone cannot reveal every possible relationship. Always examine the scatter plot.

6. **Assuming correlation proves causation:** A statistical relationship between two variables does not necessarily mean that one causes the other.

7. **Using linear regression for every relationship:** Simple linear regression models a straight-line relationship. A curved pattern may not be represented adequately by a straight line.

8. **Misinterpreting residuals:** A residual measures prediction error for an observation. A large absolute residual does not, by itself, establish that the entire model is inappropriate.

---

## 9. Summary of Important Formulas

| Concept | Formula |
|---|---|
| Population covariance | Cov(X,Y) = Σ[(xᵢ − μₓ)(yᵢ − μᵧ)] / N |
| Sample covariance | Sxy = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / (n − 1) |
| Pearson correlation | r = Σ[(xᵢ − x̄)(yᵢ − ȳ)] / √[Σ(xᵢ − x̄)² × Σ(yᵢ − ȳ)²] |
| Regression equation | ŷ = b₀ + b₁x |
| Regression slope | b₁ = Sxy / Sx² |
| Regression intercept | b₀ = ȳ − b₁x̄ |
| Regression residual | eᵢ = yᵢ − ŷᵢ |

---

## 10. Conclusion

In this part, we developed Python implementations for examining relationships between two variables.

We started with scatter plots to visualize relationships, followed by covariance and Pearson's correlation coefficient to measure their characteristics. We then developed a simple linear regression model, used it to make predictions, and calculated residuals to examine prediction errors.

These algorithms provide foundational programming skills for statistical analysis and data science.

Understanding how variables relate to one another is particularly important in data science because many analytical tasks involve identifying patterns, measuring associations, and developing models for prediction.
