# Pandas Learning Repository

A comprehensive collection of Python examples and tutorials for learning Pandas, a powerful data manipulation and analysis library.

## 📚 Table of Contents

- [About Pandas](#about-pandas)
- [Why Use Pandas?](#why-use-pandas)
- [What Can Pandas Do?](#what-can-pandas-do)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Examples](#examples)
  - [Getting Started](#getting-started)
  - [Pandas Series](#pandas-series)
  - [Pandas DataFrames](#pandas-dataframes)
  - [Reading CSV Files](#reading-csv-files)
  - [Reading JSON Files](#reading-json-files)
  - [Analyzing DataFrames](#analyzing-dataframes)
  - [Cleaning Data](#cleaning-data)
  - [Data Correlations](#data-correlations)
- [Requirements](#requirements)
- [Usage](#usage)

## About Pandas

**Pandas** is a Python library used for working with data sets. It provides powerful functions for analyzing, cleaning, exploring, and manipulating data.

The name "Pandas" has a reference to both "Panel Data" and "Python Data Analysis" and was created by Wes McKinney in 2008.

### Why Use Pandas?

- **Analyze Big Data**: Pandas allows us to analyze large data sets and make conclusions based on statistical theories
- **Clean Messy Data**: Pandas can clean messy data sets and make them readable and relevant
- **Data Science Essential**: Relevant and clean data is very important in data science

### What Can Pandas Do?

Pandas gives you answers about the data, such as:

- Is there a correlation between two or more columns?
- What is the average value?
- What is the max value?
- What is the min value?

Pandas can also delete rows that are not relevant or contain wrong values (like empty or NULL values). This is called **cleaning the data**.

## Installation

To use the examples in this repository, you need to have Pandas installed:

```bash
pip install pandas
```

Or if you're using conda:

```bash
conda install pandas
```

## Project Structure

```
pandas/
├── README.md                 # This file
├── started.py               # Introduction to Pandas
├── series.py                # Pandas Series examples
├── datafram.py             # Pandas DataFrame examples
├── readcsv.py              # Reading CSV files
├── readjson.py             # Reading JSON files
├── analyzeDataFrame.py     # Analyzing DataFrames
├── cleaningdata.py         # Data cleaning examples
├── data.csv                # Sample CSV data file
└── data.json               # Sample JSON data file
```

## Examples

### Getting Started

**File**: `started.py`

This file demonstrates the basics of Pandas, including:
- Checking Pandas version
- Creating a simple DataFrame from a dictionary

```python
import pandas as pd

print('Pandas Version:', pd.__version__)

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)
print(myvar)
```

### Pandas Series

**File**: `series.py`

A Pandas Series is like a column in a table. It is a one-dimensional array holding data of any type.

#### Key Concepts:

- **Labels**: By default, values are labeled with their index number (0, 1, 2, etc.)
- **Custom Labels**: Use the `index` argument to name your own labels
- **Key/Value Objects**: You can use a dictionary when creating a Series

#### Example:

```python
import pandas as pd

# Basic Series
a = [1, 2, 3, 4, 5]
myvariable = pd.Series(a)
print(myvariable)

# Series with custom labels
myarray = ['BMW', 'Volvo', 'Ford']
mycreateLabel = pd.Series(myarray, index=["car1", "car2", "car3"])
print(mycreateLabel)

# Series from dictionary
calories = {"day1": 420, "day2": 380, "day3": 390}
mykeyvalue = pd.Series(calories)
print(mykeyvalue)
```

### Pandas DataFrames

**File**: `datafram.py`

A Pandas DataFrame is a 2-dimensional data structure, like a 2-dimensional array, or a table with rows and columns.

#### Key Concepts:

- **Locate Rows**: Use the `loc` attribute to return one or more specified row(s)
- **Named Indexes**: Use the `index` argument to name your own indexes
- **Access Data**: Use named indexes in the `loc` attribute to return specified rows

#### Example:

```python
import pandas as pd

data = {
    "cars": ["BMW", "Volvo", "Ford"],
    "passings": [3, 7, 2]
}

# Basic DataFrame
myVar = pd.DataFrame(data)
print(myVar)

# Access row by index
print(myVar.loc[0])

# DataFrame with named indexes
myVar = pd.DataFrame(data, index=["day1", "day2", "day3"])
print(myVar)

# Access row by named index
print(myVar.loc["day1"])
```

### Reading CSV Files

**File**: `readcsv.py`

CSV files (comma separated files) are a simple way to store big data sets. CSV files contain plain text and are a well-known format that can be read by everyone, including Pandas.

#### Tips:

- Use `to_string()` to print the entire DataFrame
- If you have a large DataFrame with many rows, Pandas will only return the first 5 rows and the last 5 rows by default
- Check your system's maximum rows with `pd.options.display.max_rows`

#### Example:

```python
import pandas as pd

df = pd.read_csv('data.csv')
print(df.to_string())  # Print entire DataFrame
```

### Reading JSON Files

**File**: `readjson.py`

Big data sets are often stored or extracted as JSON. JSON is plain text but has the format of an object and is well known in the world of programming.

#### Key Points:

- JSON objects have the same format as Python dictionaries
- If your JSON code is in a Python Dictionary, you can load it into a DataFrame directly
- Use `to_string()` to print the entire DataFrame

#### Example:

```python
import pandas as pd

# Read JSON from file
df = pd.read_json('data.json')
print(df.to_string())

# Load from Python dictionary
data = {
    "Duration": {"0": 60, "1": 60, "2": 60},
    "Pulse": {"0": 110, "1": 117, "2": 103}
}
df = pd.DataFrame(data)
print(df)
```

### Analyzing DataFrames

**File**: `analyzeDataFrame.py`

#### Viewing the Data

- **`head()`**: Returns the headers and a specified number of rows, starting from the top (default: 5 rows)
- **`tail()`**: Returns the headers and a specified number of rows, starting from the bottom

#### Info About the Data

The `info()` method gives you more information about the data set:

```python
import pandas as pd

df = pd.read_csv('data.csv')
print(df.info())
```

The `info()` method tells us:
- How many Non-Null values are present in each column
- The data type of each column
- Memory usage

**Note**: If there are fewer Non-Null values than total rows, it means there are NULL/empty values in that column.

### Cleaning Data

**File**: `cleaningdata.py`

Data cleaning means fixing bad data in your data set. Bad data could be:

- Empty cells
- Data in wrong format
- Wrong data
- Duplicates

#### Removing Empty Cells

**Remove Rows**: One way to deal with empty cells is to remove rows that contain empty cells.

```python
import pandas as pd

df = pd.read_csv('data.csv')
new_df = df.dropna()  # Returns new DataFrame
print(new_df)

# Or modify original DataFrame
df.dropna(inplace=True)
```

**Note**: By default, `dropna()` returns a new DataFrame and will not change the original. Use `inplace=True` to modify the original DataFrame.

#### Replace Empty Values

Another way of dealing with empty cells is to insert a new value instead.

```python
import pandas as pd

df = pd.read_csv('data.csv')

# Replace all empty cells
df.fillna(130, inplace=True)

# Replace only for specified columns
df.fillna({"Calories": 130}, inplace=True)
```

### Data Correlations

A great aspect of the Pandas module is the `corr()` method. The `corr()` method calculates the relationship between each column in your data set.

#### Example:

```python
import pandas as pd

df = pd.read_csv('data.csv')
print(df.corr())
```

The correlation coefficient ranges from -1 to 1:
- **1**: Perfect positive correlation
- **0**: No correlation
- **-1**: Perfect negative correlation

## Requirements

- Python 3.6 or higher
- Pandas library

## Usage

To run any of the example files:

```bash
python started.py
python series.py
python datafram.py
python readcsv.py
python readjson.py
python analyzeDataFrame.py
python cleaningdata.py
```

Make sure you have the required data files (`data.csv` and `data.json`) in the same directory when running the respective scripts.

---

**Happy Learning! 🐼**

For more information about Pandas, visit the [official Pandas documentation](https://pandas.pydata.org/).
