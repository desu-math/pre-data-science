# 🎲 Basic Probability

### Understanding Uncertainty Through Mathematical Reasoning

## 1. Introduction

How can we measure uncertainty? How can we determine the likelihood of an event occurring when its outcome is not known in advance?

**Probability provides the mathematical framework for understanding and measuring uncertainty.**

Probability is a branch of mathematics concerned with studying random phenomena and quantifying the likelihood of events. It provides methods for describing uncertainty, analyzing random outcomes, and making predictions about uncertain situations.

In Data Science, probability plays a fundamental role in statistical modeling, machine learning, predictive analysis, and decision-making under uncertainty.

For example, probability helps us understand the likelihood of a customer purchasing a product, the possibility of a financial investment producing a particular return, or the chance of an observation belonging to a specific category.

This section develops the fundamental concepts of probability, starting with random experiments and events and progressively introducing the mathematical tools used to analyze uncertainty.

Our focus is not simply to memorize probability formulas. Instead, we aim to understand the mathematical ideas behind them, why they work, how they are derived, and when they should be applied.

---

## 2. Learning Objectives

By completing this section, learners should be able to:

1. Understand the fundamental concepts and terminology of probability.
2. Identify random experiments, sample spaces, and events.
3. Understand event operations and their relationships.
4. Define probability spaces and apply the basic axioms of probability.
5. Solve probability problems using counting principles and probability rules.
6. Understand conditional probability and independence.
7. Apply the law of total probability and Bayes' theorem.
8. Understand random variables and their mathematical properties.
9. Identify and work with fundamental discrete and continuous probability distributions.
10. Calculate and interpret mathematical expectation and variance.
11. Apply selected probability concepts and algorithms using Python.
12. Connect probability theory with practical problems in Data Science.

---

## 3. Learning Roadmap

The subject is organized into seven major parts.

### Part I: Introduction to Probability, Sample Spaces, and Events

**How can we describe all possible outcomes of a random experiment and identify events of interest?**

This part introduces the fundamental language and concepts of probability.

Topics include:

- Meaning and Importance of Probability.
- Random Experiments.
- Outcomes.
- Sample Spaces.
- Events and Types of Events.
- Event Operations.
- Set Representation of Events.
- Basic Relationships Between Events.
- Introduction to Probability.

**Learning outcome:** Understand random experiments, represent their possible outcomes using sample spaces, and describe events using mathematical notation and set operations.

### Part II: Probability Spaces, Counting Principles, and Basic Probability Rules

**How can we assign probabilities to events and calculate the likelihood of different outcomes?**

This part introduces the mathematical structure of probability and the fundamental methods used to calculate probabilities.

Topics include:

- Probability Spaces.
- Probability Axioms.
- Equally Likely Outcomes.
- Classical and Empirical Probability.
- Addition Rules of Probability.
- Complement Rule.
- Mutually Exclusive Events.
- Basic Counting Principles.
- Permutations.
- Combinations.
- Applications of Counting in Probability.

**Learning outcome:** Understand the mathematical foundation of probability, apply its basic rules, and calculate probabilities using appropriate counting techniques.

### Part III: Conditional Probability and Independence

**How does knowing that one event has occurred affect the probability of another event?**

This part introduces conditional probability and the concept of independence.

Topics include:

- Meaning of Conditional Probability.
- Conditional Probability Formula.
- Multiplication Rule of Probability.
- Independent and Dependent Events.
- Testing Independence.
- Independence of Multiple Events.
- Applications of Conditional Probability.

**Learning outcome:** Calculate conditional probabilities, distinguish independent and dependent events, and understand how information about one event can affect the probability of another.

### Part IV: Law of Total Probability and Bayes' Theorem

**How can we calculate the probability of an event using several possible underlying situations, and how can we update our beliefs when new information becomes available?**

This part introduces two important probability principles used to analyze events involving multiple possible cases.

Topics include:

- Mutually Exclusive and Exhaustive Events.
- Partitions of a Sample Space.
- Law of Total Probability.
- Introduction to Bayes' Theorem.
- Derivation of Bayes' Theorem.
- Applications of Bayes' Theorem.
- Interpretation of Prior and Posterior Probabilities.

**Learning outcome:** Apply the law of total probability and Bayes' theorem to calculate probabilities and update information using observed evidence.

### Part V: Random Variables

**How can we represent the numerical outcomes of random experiments mathematically?**

This part introduces random variables and the functions used to describe their possible values and probabilities.

Topics include:

- Meaning of Random Variables.
- Random Variables as Functions.
- Discrete Random Variables.
- Continuous Random Variables.
- Probability Mass Functions (PMF).
- Probability Density Functions (PDF).
- Cumulative Distribution Functions (CDF).
- Properties of Probability Functions.
- Relationships Between Random Variables and Events.

**Learning outcome:** Understand random variables, distinguish discrete and continuous cases, and describe their probability behavior using appropriate mathematical functions.

### Part VI: Discrete and Continuous Probability Distributions

**How can we describe the probability behavior of different types of random variables using mathematical distributions?**

This part introduces fundamental probability distributions and their applications.

Topics include:

**Discrete Probability Distributions:**
- Discrete Uniform Distribution.
- Bernoulli Distribution.
- Binomial Distribution.
- Geometric Distribution.
- Poisson Distribution.

**Continuous Probability Distributions:**
- Continuous Uniform Distribution.
- Normal Distribution.
- Standard Normal Distribution.
- Exponential Distribution.

Additional topics include:

- Properties of Probability Distributions.
- Parameters of Probability Distributions.
- Recognizing Appropriate Probability Distributions.
- Applications of Probability Distributions.

**Learning outcome:** Understand important discrete and continuous probability distributions, identify their properties, and select appropriate distributions for basic random phenomena.

### Part VII: Expectation and Variance

**How can we describe the average behavior and variability of a random variable before observing its actual outcome?**

This part introduces mathematical expectation and variance as fundamental numerical characteristics of random variables.

Topics include:

- Expected Value of a Random Variable.
- Expectation of Discrete Random Variables.
- Expectation of Continuous Random Variables.
- Properties of Mathematical Expectation.
- Variance of a Random Variable.
- Standard Deviation of a Random Variable.
- Properties of Variance.
- Expectation and Variance of Common Probability Distributions.
- Applications of Expectation and Variance.

**Learning outcome:** Calculate and interpret the expected value, variance, and standard deviation of random variables and understand their importance in probability and Data Science.

---

## 4. Organization of Learning Materials

Each major topic is organized into three complementary components.

### 📖 Theory

This section develops the mathematical and conceptual foundations of each topic.

Materials include:

- Definitions and explanations.
- Mathematical properties and theorems.
- Step-by-step formula derivations.
- Worked examples.
- Practical interpretations.
- Important applications.

The objective is to understand the mathematical meaning of probability concepts rather than simply memorize formulas.

### ⚙️ Algorithms

This section develops step-by-step procedures for solving selected probability problems.

Materials include:

- Problem descriptions.
- Mathematical ideas behind the methods.
- Step-by-step algorithms.
- Explanation of computational procedures.
- Relevant worked examples.

The objective is to understand how probability concepts and mathematical methods can be translated into systematic computational procedures.

### 💻 Python Implementations

This section implements selected probability concepts and algorithms using Python.

Tools and libraries may include:

- Python.
- NumPy.
- Matplotlib.
- SciPy.

Implementations will prioritize clarity, readability, and mathematical understanding.

Where appropriate, we will implement mathematical procedures ourselves before introducing existing library functions. This helps learners understand what happens behind the scenes.

Google Colab is also used to provide interactive notebooks and executable examples.

---

## 5. Learning Methodology

We follow a concept-oriented and problem-solving approach.

Our learning process generally follows these stages:

1. **Question:** Introduce a meaningful question that motivates the topic.
2. **Intuition:** Develop an intuitive understanding of the underlying idea.
3. **Definition:** Establish precise mathematical definitions.
4. **Mathematical Development:** Explain important properties and derive relevant formulas.
5. **Worked Examples:** Apply the concepts to carefully selected problems.
6. **Interpretation:** Explain what the mathematical results mean.
7. **Implementation:** Translate selected methods into algorithms and Python programs.
8. **Application:** Connect probability concepts with practical problems and Data Science.

We prioritize clarity and mathematical understanding over unnecessary complexity.

Not every probability concept requires a Python implementation, and not every advanced probability theorem needs to be introduced at this foundational level. We select materials according to their educational importance and relevance to Data Science.

---

## 6. References and Learning Resources

The materials in this section are developed independently using our own organization, explanations, mathematical reasoning, examples, and learning approach.

However, established textbooks and university learning resources are consulted when necessary to verify mathematical definitions, properties, formulas, and probability results.

The following resources serve as supporting academic references.

| Reference | Authors / Institution | How It Is Used |
|---|---|---|
| Introduction to Probability | Joseph K. Blitzstein and Jessica Hwang | Supporting explanations of fundamental probability concepts and mathematical reasoning. |
| Introductory Statistics 2e | Barbara Illowsky and Susan Dean (OpenStax) | Introductory probability concepts, distributions, and worked examples. |
| Introduction to Modern Statistics (2e) | Mine Çetinkaya-Rundel and Johanna Hardin (OpenIntro) | Supporting explanations of probability and its relationship with statistical reasoning. |
| STAT 414: Introduction to Probability Theory | Pennsylvania State University | Supporting mathematical explanations and probability methods. |

### How We Use These References

These resources are not intended to dictate the structure, sequence, or depth of our materials.

Instead:

- We consult references when additional clarification or mathematical verification is necessary.
- We compare explanations when a concept requires deeper understanding.
- We independently develop our own explanations and examples.
- We select topics according to our learning objectives.
- We avoid introducing unnecessary advanced concepts merely because they appear in a reference textbook.
- We provide appropriate acknowledgment whenever specific external ideas, results, or materials are used.

**Our objective is to create an independent, coherent, and accessible learning resource rather than reproduce an existing textbook.**

---

## 7. Connection to Data Science

Probability is essential to understanding uncertainty and developing many methods used in Data Science.

For example:

| Probability Concept | Application in Data Science |
|---|---|
| Sample Spaces and Events | Describing possible outcomes of uncertain processes. |
| Conditional Probability | Analyzing events using available information. |
| Bayes' Theorem | Updating probabilities using new evidence. |
| Random Variables | Representing numerical outcomes of random phenomena. |
| Probability Distributions | Modeling uncertainty and understanding data-generating processes. |
| Expected Value | Understanding average outcomes and supporting decision-making under uncertainty. |
| Variance | Measuring uncertainty and variability in random outcomes. |
| Normal Distribution | Modeling many approximately normal phenomena and supporting statistical methods. |

Understanding these concepts provides the foundation for more advanced subjects, including statistical inference, machine learning, Bayesian methods, predictive modeling, and probabilistic decision-making.

---

## 8. Conclusion

Probability provides a mathematical framework for understanding uncertainty and analyzing random phenomena.

Through this section, we aim to develop the mathematical knowledge, probability reasoning, and computational skills necessary to work with uncertain situations.

We will progress from fundamental probability concepts to random variables and probability distributions, ensuring that every topic builds logically upon previously established knowledge.

**Understand Uncertainty. Model Randomness. Reason with Probability.** 🎲
