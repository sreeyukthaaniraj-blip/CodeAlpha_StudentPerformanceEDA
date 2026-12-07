

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

# Calculate average scores by test preparation
prep_analysis = df.groupby("test preparation course")[
    ["math score", "reading score", "writing score"]
].mean()

# Create bar chart
prep_analysis.plot(kind="bar", figsize=(8, 5))

# Add chart details
plt.title("Student Performance by Test Preparation")
plt.xlabel("Test Preparation Course")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.legend(title="Subjects")
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Display chart
plt.tight_layout()
plt.show()

# Average scores by gender
gender_scores = df.groupby('gender')[['math score', 'reading score', 'writing score']].mean()

gender_scores.plot(kind='bar', figsize=(8, 5))

plt.title('Student Performance by Gender')
plt.xlabel('Gender')
plt.ylabel('Average Score')
plt.xticks(rotation=0)
plt.legend(title='Subjects')
plt.tight_layout()

plt.show()


# Average scores by parental level of education
parent_scores = df.groupby('parental level of education')[
    ['math score', 'reading score', 'writing score']
].mean()

parent_scores.plot(kind='bar', figsize=(10, 6))

plt.title('Student Performance by Parental Education')
plt.xlabel('Parental Level of Education')
plt.ylabel('Average Score')
plt.xticks(rotation=45, ha='right')
plt.legend(title='Subjects')
plt.tight_layout()

plt.show()


# Average scores by lunch type
lunch_scores = df.groupby('lunch')[
    ['math score', 'reading score', 'writing score']
].mean()

lunch_scores.plot(kind='bar', figsize=(8, 5))

plt.title('Student Performance by Lunch Type')
plt.xlabel('Lunch Type')
plt.ylabel('Average Score')
plt.xticks(rotation=0)
plt.legend(title='Subjects')
plt.tight_layout()

plt.show()


# Average scores by race/ethnicity
race_scores = df.groupby('race/ethnicity')[
    ['math score', 'reading score', 'writing score']
].mean()

race_scores.plot(kind='bar', figsize=(10, 6))

plt.title('Student Performance by Race/Ethnicity')
plt.xlabel('Race/Ethnicity')
plt.ylabel('Average Score')
plt.xticks(rotation=0)
plt.legend(title='Subjects')
plt.tight_layout()

plt.show()

# Distribution of Math Scores
plt.figure(figsize=(8, 5))

plt.hist(df['math score'], bins=10)

plt.title('Distribution of Math Scores')
plt.xlabel('Math Score')
plt.ylabel('Number of Students')

plt.tight_layout()
plt.show()



# Distribution of Reading Scores
plt.figure(figsize=(8, 5))

plt.hist(df['reading score'], bins=10)

plt.title('Distribution of Reading Scores')
plt.xlabel('Reading Score')
plt.ylabel('Number of Students')

plt.tight_layout()
plt.show()


# Distribution of Writing Scores
plt.figure(figsize=(8, 5))

plt.hist(df['writing score'], bins=10)

plt.title('Distribution of Writing Scores')
plt.xlabel('Writing Score')
plt.ylabel('Number of Students')

plt.tight_layout()
plt.show()


# Correlation between scores
correlation = df[['math score', 'reading score', 'writing score']].corr()

plt.figure(figsize=(8, 6))

plt.imshow(correlation, cmap='coolwarm', interpolation='nearest')

plt.colorbar()

plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=45)
plt.yticks(range(len(correlation.columns)), correlation.columns)

plt.title('Correlation Between Student Scores')

plt.tight_layout()
plt.show()


# Boxplot of Student Scores
plt.figure(figsize=(8, 5))

plt.boxplot(
    [df['math score'], df['reading score'], df['writing score']],
    tick_labels=['Math', 'Reading', 'Writing']
)

plt.title('Score Distribution by Subject')
plt.xlabel('Subjects')
plt.ylabel('Scores')

plt.tight_layout()
plt.show()


# Total Score Distribution
df['total score'] = (
    df['math score'] +
    df['reading score'] +
    df['writing score']
)

plt.figure(figsize=(8, 5))

plt.hist(df['total score'], bins=10)

plt.title('Distribution of Total Student Scores')
plt.xlabel('Total Score')
plt.ylabel('Number of Students')

plt.tight_layout()
plt.show()


# Average Score by Subject
average_scores = df[['math score', 'reading score', 'writing score']].mean()

plt.figure(figsize=(8, 5))

plt.bar(average_scores.index, average_scores.values)

plt.title('Average Score by Subject')
plt.xlabel('Subjects')
plt.ylabel('Average Score')

plt.tight_layout()
plt.show()


















