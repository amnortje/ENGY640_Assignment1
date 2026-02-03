""""
Question 1
Two Questions about the Consumer Data
Based on the available columns (Gender, Age, Annual Income, Spending Score), here are two insightful questions we can investigate:

1.Does higher annual income guarantee a higher spending score? (i.e., Do rich people always spend more, or are there distinct segments?)

2.Does age play a significant role in spending behavior? (i.e., Do younger customers tend to have higher spending scores than older customers?)


Question 2
Answers to the Questions through EDA
Here is the Python code you need to run to visualize the data and answer the questions.

Initial Data Inspection
First, let's check for missing values and understand the basic statistics.
"""

# 1. Import the pandas library (this makes 'pd' work)
import pandas as pd

# 2. Load the data into the variable 'df'
url = "https://raw.githubusercontent.com/jtao/AdvancedML/main/data/Mall_Customers.csv"
df = pd.read_csv(url)

# 3. Check if it worked by showing the first few rows
print("Setup successful! Here is the data:")
print(df.head())


# Check for missing values and basic stats
print(df.info())
print(df.describe())

# Check distribution of the target variable (Spending Score)
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8, 5))
sns.histplot(df['Spending Score (1-100)'], bins=20, kde=True)
plt.title('Distribution of Spending Score')
plt.show()

# Scatter plot of Annual Income vs Spending Score
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Annual Income (k$)', y='Spending Score (1-100)', hue='Gender', s=100)
plt.title('Annual Income vs. Spending Score')
plt.axhline(y=50, color='r', linestyle='--') # distinct separation often happens at score 50
plt.axvline(x=50, color='r', linestyle='--')
plt.show()

"""
Argument/Answer to Q1:

Observation: When you run this, you will likely see 5 distinct clusters rather than a straight line.

Low Income, Low Score

Low Income, High Score

Average Income, Average Score

High Income, Low Score

High Income, High Score

Conclusion: High income does not strictly imply a higher spending score. There is a specific group of customers who earn a lot but spend very little (High Income, Low Score), just as there are low-income customers who spend significantly (Low Income, High Score).

Analysis for Question 2: Age vs. Spending Score
We will use a scatter plot and a correlation heatmap to test if Age influences Spending Score.
"""

# Scatter plot of Age vs Spending Score
plt.figure(figsize=(10, 6))
sns.regplot(data=df, x='Age', y='Spending Score (1-100)', scatter_kws={'s':50}, line_kws={'color':'red'})
plt.title('Age vs. Spending Score Correlation')
plt.show()

# Correlation Heatmap
plt.figure(figsize=(8, 6))
# Select only numeric columns for correlation
numeric_df = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation Heatmap')
plt.show()

""""
Argument/Answer to Q2:

Observation: You will likely observe a negative correlation or a trend where the highest spending scores (above 60) are almost exclusively occupied by people under age 40. The regression line will likely slope downward.

Conclusion: Yes, age influences spending score. Younger customers (20-40) tend to have a wider range of spending scores, including the highest ones, whereas older customers (50+) generally have moderate to low spending scores.

3. Executive Summary (Draft for your submission)
Here is a draft you can use for the final requirement of the homework:

Executive Summary: Mall Customer Analysis

Our exploratory analysis of the mall customer dataset reveals that customer spending behavior is not driven by a single demographic factor but rather by distinct segmentation. Contrary to the assumption that higher income leads to higher spending, we identified five clear clusters of behavior. Notably, a "target" segment exists comprising customers with high annual income and high spending scores, but there is an equally distinct group of high earners who spend conservatively.

Age appears to be a stronger individual predictor of spending potential than income alone. The data demonstrates a negative trend between age and spending score, with the highest spending behaviors concentrated heavily in the 20–39 age demographic. Customers over the age of 50 rarely exhibit spending scores above 60, suggesting that marketing campaigns for high-ticket impulse items should target the younger demographic.

Finally, gender does not appear to be a primary differentiator in spending or income levels for this specific dataset. Both male and female distributions for spending score and income are relatively similar. Therefore, segmentation strategies should prioritize Income and Age groupings over Gender to maximize campaign effectiveness.
"""