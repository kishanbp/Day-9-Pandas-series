import pandas as pd
print('Topic 1 Introduction to Pandas Series')
s1 = pd.Series([10, 20, 30, 40])
s2 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])

print(s1)
print(s2)

print('\nTopic 2 Indexing and Selection in Series')
marks = pd.Series([85, 90, 78], index=['Math', 'Physics', 'Chemistry'])

print(marks['Math'])
print(marks[['Math', 'Chemistry']])

print('\nTopic 3 Boolean Masking in Series')
scores = pd.Series([45, 67, 89, 34, 90])

passed = scores[scores > 60]
print(passed)

print('\nTopic 4 Handling Missing Data in Series')
data = pd.Series([10, None, 30, None])

print(data.isnull())
print(data.fillna(0))

print('\nTopic 5 Vectorized String Operations' )
names = pd.Series(['Alice', 'bob', 'CHARLIE'])

print(names.str.lower())
print(names.str.contains('a'))