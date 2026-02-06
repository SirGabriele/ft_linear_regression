# ft_linear_regression

## Getting started

### Requirements

- python3.10
- make

### Available commands

- `make train` : Starts the training program.
- `make predict` : Starts the prediction program to test the training.
- `make precision` : Starts the precision program to see the training's coefficient of determination.
- `make clean` : Deletes *training_results.json*.
- `make fclean` : Deletes \__pycache\__ and *venv* directories aswell as _training_results.json_.

## Objective

The aim of this project is to introduce you to the basic concepts behind machine learning.
For this project, you will have to create a program that predicts the price of a car by
using a [linear function](https://en.wikipedia.org/wiki/Linear_function) trained with a [gradient descent algorithm](https://en.wikipedia.org/wiki/Gradient_descent).

## What is machine learning ?

Machine learning is the subset of **artificial intelligence** that focuses on building systems that **learn**, and **improve**, 
as they consume more data. The four most common types of machine learning are supervised, unsupervised, semi-supervised, and reinforced.

In this project, we will use **supervised learning**, a type of learning in which the algorithm is trained by a data set that is 
already labelled.

## Data set

Most of the time, a data set is structured like so :

| $target$ | ${feature}_1$ | ${feature}_2$ | ${feature}_3$ | ... | ${feature}_n$ |
|----------|---------------|---------------|---------------|-----|---------------|
| ${y}^1$  | ${x}^1_1$     | ${x}^1_2$     | ${x}^1_3$     | ... | ${x}^1_n$     |
| ${y}^2$  | ${x}^2_1$     | ${x}^2_2$     | ${x}^2_3$     | ... | ${x}^2_n$     |
| ${y}^3$  | ${x}^3_1$     | ${x}^3_2$     | ${x}^3_3$     | ... | ${x}^3_n$     |
| ...      | ...           | ...           | ...           | ... | ...           |
| ${y}^m$  | ${x}^m_1$     | ${x}^m_2$     | ${x}^m_3$     | ... | ${x}^m_n$     |

It is a double-entry table made of _m_ rows and _n_ features. One feature is selected to become the _target_, which the 
model will try to guess thanks to the _n - 1_ other features. By convention, a particular cell of this table is noted ${x}^m_n$.
In this project, the data set will only contain 2 columns.

## Model

Now that we have a data set, we must decide how to analyse it. Various models are available for this purpose:
- Linear regression
- Polynomial regression
- K-nearest neighbors
- Naive Bayes
- Decision trees

All those models must set **parameters**, also called hyperparameters. They are external guides that inform the decision 
process and direct how the algorithm will learn. Examples of parameters are the number of branches on a regression 
tree, the learning rate, or the number of clusters in a clustering algorithm.

When working with only two features, the linear regression approach is widely used. It consists in finding the best-fitting 
straight line that models the relationship between the input feature and the target variable.
The parameters will be the $θ_1$ and $θ_0$ variables of the linear function $θ_1x + θ_0$.

## Loss function

The model will converge towards the correct parameters through many training iterations. After each iteration,
the model computes a **loss function**, also called cost function or error function. The goal of this function 
is to measure the difference between the model's predictions and the actual target values from the data set.
The smaller the difference is, the better the parameters fit the data set. Therefore, the goal of training is to **minimise**
this loss.

The loss function is the average error over the entire data set. Each element `i` is associated with two values :
- $f(x^i)$ : the model's prediction value
- $x^i$ : the actual data set value

For each element, the difference $f(x^i) - x^i$ is squared to obtain only positive values and to give more importance to 
larger errors. A factor of one half is applied to simplify future calculations. This method is called the 
**mean squared error**. We can represent the mean of all squared errors as follows :

$$
J\bigl(θ_0, θ_1\bigr) = 
\frac{1}{2m}
\sum_{i=0}^{m-1}
\bigl(f(x^i) - x^i\bigr)^2
$$

This function measures how well a given pair $(θ_0, θ_1)$ fits the data.

Each possible value of $θ_0$ and $θ_1$ corresponds to one value of $J(θ_0, θ_1)$.
If we represent this function in three dimensions, with $θ_0$ and $θ_1$ on the horizontal axes and $J$ on the vertical axis, 
we obtain a surface. This surface has a **convex** shape, meaning it has a **single global minimum**.

This means there is exactly one optimal pair $(θ_0, θ_1)$ that minimises the error.

## Error minimising with gradient descent

Thanks to this property, the gradient descent algorithm is guaranteed to converge towards the correct solution.
This algorithm can find the minimum error by iteratively moving in the direction of the negative gradient, which is the multidimensional equivalent of a derivative.

Between each iteration the parameters are updated by a constant value which is called the **learning rate**. It is essential to 
determine how quickly or slowly the algorithm converges towards the minimum of the loss function.

![Gradient descent](resource/gradient_descent.gif)

### Learning rate

If the learning rate is too small, the algorithm will take tiny steps during iteration and converge very slowly. This can significantly increase training 
time and computational cost especially for large data sets.

![Low learning rate](resource/low_learning_rate.png)

If the learning rate is too big, the algorithm may take huge steps leading to overshooting the minimum of cost function without 
settling. It fails to converge causing the algorithm to oscillate.

![Big learning rate](resource/big_learning_rate.png)


## Final formulas

After calculating the derivative of $J\bigl(θ_0, θ_1\bigr)$ and taking into account the learning rate, we obtain these two
formulas that will be used to respectively update $θ_0$ and $θ_1$ :

$$
tmpθ_0 =
learningRate
\times
\frac{1}{m}
\sum_{i=0}^{m-1}
\bigl(f(x^i) - x^i\bigr)
$$

$$
tmpθ_1 =
learningRate
\times
\frac{1}{m}
\sum_{i=0}^{m-1}
\Bigl(\bigl(f(x^i) - x^i\bigr) \times x^i\Bigr)
$$

### Sources

- [Oracle - What Is Machine Learning?](https://www.oracle.com/uk/artificial-intelligence/machine-learning/what-is-machine-learning/)
- [Coursera - What Are Machine Learning Models and How Do You Build Them?](https://www.coursera.org/articles/machine-learning-models?utm_medium=sem&utm_source=gg&utm_campaign=b2c_emea_x_multi_ftcof_career-academy_cx_dr_bau_gg_pmax_gc_s1_en_m_hyb_23-12_desktop&campaignid=20858198824&adgroupid=&device=c&keyword=&matchtype=&network=x&devicemodel=&creativeid=&assetgroupid=6490027433&targetid=&extensionid=&placement=&gad_source=1&gad_campaignid=20854471652&gbraid=0AAAAADdKX6ZU8DB5uwwJg_r06xjSoHsU1&gclid=CjwKCAiAs4HMBhBJEiwACrfNZaoJKGp6dOt8gxTv3eFIEwu4zaNfr_V_J3DpSPrPYuiDxM7NlJtcexoC-o0QAvD_BwE)
- [Google Cloud - What is machine learning (ML)?](https://cloud.google.com/learn/what-is-machine-learning?hl=en)
- [Stanford CS229: Machine Learning - Linear Regression and Gradient Descent](https://www.youtube.com/watch?v=4b4MUYve_U8)
- [GeeksforGeeks - What is Gradient Descent](https://www.geeksforgeeks.org/data-science/what-is-gradient-descent/)
- [Normalized Nerd - Standardization vs Normalization Clearly Explained!](https://www.youtube.com/watch?v=sxEqtjLC0aM)
- [Wikipedia - Coefficient of determination](https://en.wikipedia.org/wiki/Coefficient_of_determination)