# Part I: Introduction to Probability, Sample Spaces, and Events

## 1. Introduction

### How can we mathematically describe and measure uncertainty?

Many real-world situations involve uncertainty. For example, we cannot know with certainty whether a customer will repay a loan, whether a particular investment will generate a profit, or which outcome will occur when rolling a die.

Probability provides a mathematical framework for describing and measuring such uncertainty.

It is an essential foundation for statistics, data science, machine learning, finance, and many other fields that involve uncertain outcomes.

Before studying probability calculations and advanced probability models, we need to understand random experiments, outcomes, sample spaces, and events.

## 2. Table of Contents

1. [Learning Objectives](#3-learning-objectives)
2. [Introduction to Probability](#4-introduction-to-probability)
3. [Random Experiments, Outcomes, and Sample Spaces](#5-random-experiments-outcomes-and-sample-spaces)
4. [Events](#6-events)
5. [Operations on Events](#7-operations-on-events)
6. [Relationships Between Events](#8-relationships-between-events)
7. [Introduction to Classical Probability](#9-introduction-to-classical-probability)
8. [Practical Applications](#10-practical-applications)
9. [Common Mistakes](#11-common-mistakes)
10. [Formula and Concept Summary](#12-formula-and-concept-summary)
11. [Practice Questions and Solutions](#13-practice-questions-and-solutions)
12. [Conclusion](#14-conclusion)

## 3. Learning Objectives

After completing this part, you should be able to:

- Explain the meaning and importance of probability.
- Identify random experiments and their possible outcomes.
- Construct sample spaces for simple random experiments.
- Distinguish between outcomes, sample spaces, and events.
- Identify different types of events.
- Perform mathematical operations on events.
- Describe relationships between events.
- Calculate simple probabilities using the classical probability formula.

## 4. Introduction to Probability

### 4.1 Definition of Probability

Probability is a numerical measure of how likely an event is to occur.

It provides a mathematical way of describing uncertainty associated with the outcomes of random experiments.

The probability of an event A is represented by P(A).

Every probability satisfies:

**0 ≤ P(A) ≤ 1**

Interpretation:

| Probability | Meaning |
|---|---|
| P(A) = 0 | The event is impossible. |
| P(A) close to 0 | The event is unlikely. |
| P(A) = 0.5 | The event has probability one-half. |
| P(A) close to 1 | The event is highly likely. |
| P(A) = 1 | The event is certain. |

For example, the probability of obtaining heads when tossing a fair coin is:

P(Heads) = 1/2 = 0.5

This indicates that heads has a probability of 0.5.

Importantly, probability measures uncertainty; it does not guarantee the outcome of an individual experiment.

## 5. Random Experiments, Outcomes, and Sample Spaces

### 5.1 Random Experiment

A random experiment is a process or activity whose outcome cannot be predicted with certainty before it is performed, even though its possible outcomes are known.

Examples:

- Tossing a coin.
- Rolling a six-sided die.
- Selecting a card randomly.
- Selecting a customer randomly from a database.

### 5.2 Outcome

An outcome is a single possible result of a random experiment.

For example, when rolling a six-sided die, the possible outcomes are:

1, 2, 3, 4, 5, and 6.

An individual outcome can be represented using the symbol ω (omega).

For example, ω = 3 represents obtaining 3 when rolling the die.

### 5.3 Sample Space

A sample space is the set of all possible outcomes of a random experiment.

It is commonly represented by Ω (capital omega).

Examples:

**Example 1: Tossing a coin once**

Ω = {H, T}

**Example 2: Rolling a six-sided die**

Ω = {1, 2, 3, 4, 5, 6}

**Example 3: Tossing a coin twice**

Ω = {HH, HT, TH, TT}

Here:

- HH: Heads on both tosses.
- HT: Heads first, tails second.
- TH: Tails first, heads second.
- TT: Tails on both tosses.

Notice that HT and TH are different outcomes because the order of the results matters.

### 5.4 Types of Sample Spaces

Sample spaces can be classified into two major types.

**A. Finite Sample Space**

A finite sample space contains a limited number of possible outcomes.

Example:

Ω = {1, 2, 3, 4, 5, 6}

**B. Infinite Sample Space**

An infinite sample space contains infinitely many possible outcomes.

Example:

Suppose we measure the waiting time of a customer at a bank in minutes.

If any nonnegative real value is possible, the sample space can be represented as:

Ω = [0, ∞)

This sample space contains infinitely many possible waiting times.

## 6. Events

### 6.1 Definition of an Event

An event is any subset of a sample space.

In other words, an event consists of one or more outcomes of a random experiment.

Mathematically:

A ⊆ Ω

Example:

When rolling a six-sided die:

Ω = {1, 2, 3, 4, 5, 6}

Let A represent obtaining an even number.

A = {2, 4, 6}

Therefore, A is a subset of Ω.

The event occurs if the experiment produces an outcome belonging to A.

### 6.2 Types of Events

**A. Simple Event**

A simple event contains exactly one outcome.

Example:

A = {3}

This represents obtaining exactly 3 when rolling a die.

**B. Compound Event**

A compound event contains more than one outcome.

Example:

B = {2, 4, 6}

This represents obtaining an even number.

**C. Certain Event**

A certain event is an event that must occur. It contains every possible outcome in the sample space.

A = Ω

Therefore:

P(Ω) = 1

**D. Impossible Event**

An impossible event is an event that cannot occur. It contains no outcomes and is represented by the empty set.

A = ∅

Therefore:

P(∅) = 0

Example: Obtaining 8 when rolling a standard six-sided die.

**E. Complementary Events**

The complement of an event A consists of all outcomes in the sample space that do not belong to A.

It is represented by Aᶜ or A'.

Aᶜ = Ω − A

Example:

Ω = {1, 2, 3, 4, 5, 6}

A = {2, 4, 6}

Then:

Aᶜ = {1, 3, 5}

If A represents obtaining an even number, its complement represents obtaining an odd number.

**F. Mutually Exclusive Events**

Two events are mutually exclusive if they cannot occur simultaneously in the same experiment.

Mathematically:

A ∩ B = ∅

Example:

When rolling a die, let:

A = {2}

B = {5}

Since the two events have no common outcomes:

A ∩ B = ∅

Therefore, they are mutually exclusive.

## 7. Operations on Events

Since events are sets, mathematical set operations can be used to describe relationships between them.

Consider the following events:

A = {2, 4, 6}

B = {4, 5, 6}

### 7.1 Union of Events

The union of two events A and B contains all outcomes that belong to A, B, or both.

It is represented by:

A ∪ B

Example:

A ∪ B = {2, 4, 5, 6}

The word "or" is commonly associated with union.

### 7.2 Intersection of Events

The intersection of two events A and B contains only outcomes that belong to both events.

It is represented by:

A ∩ B

Example:

A ∩ B = {4, 6}

The word "and" is commonly associated with intersection.

### 7.3 Difference of Events

The difference of two events A and B contains outcomes that belong to A but do not belong to B.

It is represented by:

A − B

Example:

A − B = {2}

Similarly:

B − A = {5}

Notice that:

A − B ≠ B − A

in general. The order matters.

## 8. Relationships Between Events

### 8.1 Subset Relationship

If every outcome of A also belongs to B, then A is a subset of B.

A ⊆ B

Example:

A = {2, 4}

B = {2, 4, 6}

Therefore:

A ⊆ B

### 8.2 Disjoint Events

Two events are disjoint if they have no common outcomes.

A ∩ B = ∅

Disjoint events are mutually exclusive.

### 8.3 Exhaustive Events

A collection of events is exhaustive if their union covers the entire sample space.

For two events:

A ∪ B = Ω

Example:

Ω = {1, 2, 3, 4, 5, 6}

A = {1, 2, 3}

B = {4, 5, 6}

Then:

A ∪ B = Ω

Therefore, A and B are exhaustive.

### 8.4 Partition of a Sample Space

A collection of events forms a partition of a sample space if:

1. The events are mutually exclusive.
2. Their union equals the entire sample space.

For two events:

A ∩ B = ∅

A ∪ B = Ω

Example:

A = {1, 2, 3}

B = {4, 5, 6}

These events form a partition of:

Ω = {1, 2, 3, 4, 5, 6}

Partitions are important in probability calculations, particularly when studying the Law of Total Probability and Bayes' Theorem.

## 9. Introduction to Classical Probability

When all outcomes of a finite sample space are equally likely, the probability of an event A is calculated using:

**P(A) = Number of favorable outcomes / Total number of possible outcomes**

Example:

A fair six-sided die is rolled once. Find the probability of obtaining an even number.

**Step 1: Identify the sample space.**

Ω = {1, 2, 3, 4, 5, 6}

**Step 2: Identify the event.**

A = {2, 4, 6}

**Step 3: Count the outcomes.**

Total possible outcomes = 6.

Favorable outcomes = 3.

**Step 4: Calculate the probability.**

P(A) = 3/6 = 1/2 = 0.5

Therefore, the probability of obtaining an even number is 0.5.

**Important limitation:**

The classical probability formula requires equally likely outcomes.

It cannot automatically be applied when the possible outcomes have different probabilities.

## 10. Practical Applications

Probability provides the mathematical foundation for analyzing uncertainty in many fields.

| Field | Application |
|---|---|
| Banking | Estimating the probability of loan default. |
| Insurance | Estimating the probability of accidents or claims. |
| Business | Analyzing the probability of customer purchases. |
| Healthcare | Studying the probability of disease occurrence. |
| Machine Learning | Modeling uncertainty in predictions. |
| Finance | Analyzing the probability of investment outcomes. |

For example, a bank may classify customers into two events:

- A: Customers who repay their loans.
- B: Customers who default on their loans.

Understanding events and their relationships is an initial step toward developing mathematical models for these situations.

## 11. Common Mistakes

1. **Confusing an outcome with an event:** An outcome is a single result, while an event may contain one or more outcomes.
2. **Confusing a sample space with an event:** The sample space contains all possible outcomes; an event is a subset of the sample space.
3. **Confusing union with intersection:** Union means A or B (including both), while intersection means A and B.
4. **Assuming all events are mutually exclusive:** Events can have common outcomes.
5. **Applying classical probability without checking equally likely outcomes:** The classical formula requires equally likely outcomes.

## 12. Formula and Concept Summary

| Concept | Mathematical Representation |
|---|---|
| Sample space | Ω |
| Event | A ⊆ Ω |
| Certain event | A = Ω |
| Impossible event | A = ∅ |
| Complement | Aᶜ = Ω − A |
| Union | A ∪ B |
| Intersection | A ∩ B |
| Difference | A − B |
| Mutually exclusive events | A ∩ B = ∅ |
| Exhaustive events | A ∪ B = Ω |
| Classical probability | P(A) = Favorable outcomes / Total equally likely outcomes |

## 13. Practice Questions and Solutions

### Question 1

Explain the difference between a random experiment, an outcome, a sample space, and an event.

**Solution:**

- A random experiment is a process whose outcome cannot be predicted with certainty.
- An outcome is a single possible result.
- A sample space is the collection of all possible outcomes.
- An event is a subset of the sample space.

### Question 2

A fair six-sided die is rolled once. Let:

A = obtaining an even number.

B = obtaining a number greater than 3.

Find:

a) The sample space.

b) A and B.

c) A ∪ B.

d) A ∩ B.

e) A − B.

f) Aᶜ.

**Solution:**

Sample space:

Ω = {1, 2, 3, 4, 5, 6}

Events:

A = {2, 4, 6}

B = {4, 5, 6}

Therefore:

a) Ω = {1, 2, 3, 4, 5, 6}

b) A = {2, 4, 6}, B = {4, 5, 6}

c) A ∪ B = {2, 4, 5, 6}

d) A ∩ B = {4, 6}

e) A − B = {2}

f) Aᶜ = {1, 3, 5}

### Question 3

A coin is tossed twice.

a) Construct the sample space.

b) Define A as obtaining exactly one head.

c) Define B as obtaining at least one head.

d) Are A and B mutually exclusive?

**Solution:**

Sample space:

Ω = {HH, HT, TH, TT}

Events:

A = {HT, TH}

B = {HH, HT, TH}

Intersection:

A ∩ B = {HT, TH}

Since the intersection is not empty, A and B are not mutually exclusive.

### Question 4

The probability that a randomly selected student is male is 0.6. Assuming the group consists only of male and female students, find the probability that the selected student is female.

**Solution:**

Let A represent selecting a male student.

Then:

P(A) = 0.6

The event of selecting a female student is the complement of A.

Therefore:

P(Aᶜ) = 1 − P(A)

P(Aᶜ) = 1 − 0.6

**P(Aᶜ) = 0.4**

## 14. Conclusion

In this part, we established the fundamental language of probability.

We learned that random experiments produce uncertain outcomes, sample spaces describe all possible outcomes, and events represent collections of outcomes.

We also studied how set operations describe relationships between events and introduced the classical probability formula for equally likely outcomes.

These concepts provide the foundation for understanding probability spaces, probability rules, conditional probability, independence, and more advanced probability models.

**Next Part:** Part II — Probability Spaces, Counting Principles, and Basic Probability Rules.
