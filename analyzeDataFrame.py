import pandas as pd

print('Pandas Version:',pd.__version__)


print('--------------------------------')

df = pd.read_csv('data.csv')

print(df.head())

print('--------------------------------')

print(df.head(30))

print('--------------------------------')
# tail() method

print(df.tail())

print('--------------------------------')

print(df.tail(10))

print('--------------------------------')
# info() method

print(df.info())

print('--------------------------------')










































