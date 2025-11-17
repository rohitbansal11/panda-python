import pandas as pd

print('Pandas Version:',pd.__version__)

print('--------------------------------')


# Pandas - Cleaning Empty Cells

df = pd.read_csv('data.csv')

new_df = df.dropna()

print(new_df)

print('--------------------------------')   
df.dropna(inplace = True)

 
print(df)

print('--------------------------------')  

# Replace Empty Values

df1 = pd.read_csv('data.csv')

df1.fillna(130, inplace = True)

print(df1)

print('--------------------------------')


df1.fillna({"Pulse": 130}, inplace=True)

print(df1)

print('--------------------------------')








































