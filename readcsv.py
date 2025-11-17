import pandas as pd

print('Pandas Version:',pd.__version__)


# Load a CSV file into a DataFrame

df = pd.read_csv('data.csv')    

print(df.to_string())

print('--------------------------------')

print("Maximum rows:",pd.options.display.max_rows) 

# Set the maximum number of rows to display
pd.options.display.max_rows = 9999

print("Maximum rows:",pd.options.display.max_rows) 

print('--------------------------------')


print(df)

print(df.corr())

print('--------------------------------')









































