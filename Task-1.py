import pandas as pd

df = pd.read_csv('https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv')

print("ALREADY HAVING ROWS:", df.shape)
print(df.head())
print(df.isnull().sum())

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Cabin'] = df['Cabin'].fillna('Unknown')
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

df = df.drop_duplicates()

print("Ipo irukura rows:", df.shape)
print(df.isnull().sum())

df.to_csv('cleaned_titanic.csv', index=False)
print("FINISHED")
