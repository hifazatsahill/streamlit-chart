import streamlit as st


# st.title("Text Display")
# st.write("Write content")
# st.text("Text content...")
# st.markdown("# Markdown content")
# st.latex(r''' e^{i\pi} + 1 = 0 ''')
# st.title("Title content")
# st.header("Header content")
# st.subheader("Sub header content")
# st.code("[i for i in range(1,10)]")

# st.title("Data Display")

# import panda as pd

# df : pd.DataFrame = pd.DataFrame({"Col1":[1,2,3],
#                                 "Col2":['a','b','c']})

# Title = st.title("Mobile")
# st.write('Cotext')
# st.latex(r''' e^{i\pi} + 1 = 0 ''')
# st.text('loerm*100')
# st.header('Calculation')
# st.subheader("Sub header content")
# st.code("[i for i in range(1,10)]")


# import pandas as pd

# df :pd.DataFrame = pd.DataFrame({"Col1":[1,2,3],"Col2":['a','b','c']})

# Draw a title and some text to the app:
'''
# IT IS MOSTLY USE IN FINANCIAL PURPOSE

This is some _markdown_.
'''
import streamlit as st

import pandas as pd
df : pd.DataFrame = pd.DataFrame({'col1': [1,2,3],'col2':list('abc')})
df  # 👈 Draw the dataframe


x : int = 100

'x', x  # 👈 Draw the string 'x' and then the value of x

# Also works with most supported chart types
import matplotlib.pyplot as plt

import numpy as np

arr = np.random.normal(1, 1, size=100)
fig, ax = plt.subplots()
ax.hist(arr, bins=30)

fig  # 👈 Draw a Matplotlib chart

'# This is the just chart'

# hello world
'''
# It is Randomly created

.
'''
"""
 1. import matplotlib.pyplot as plt
This imports the pyplot module from the matplotlib library.

matplotlib.pyplot is used for creating graphs and plots (like line charts, bar graphs, pie charts, etc.).

as plt gives it a short nickname, so instead of typing matplotlib.pyplot, you can just write plt.
"""
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [4, 5, 6])
plt.show()

""" 
2. import numpy as np
This imports the NumPy library, which is used for numerical operations in Python.

as np is an alias that makes it quicker to access NumPy functions.

🔍 NumPy is commonly used for:
Creating arrays

Performing mathematical operations (like mean, standard deviation)

Working with matrices
"""

import numpy as np

arr = np.random.normal (1, 2, size=200)
fig,ax = plt.subplots()
ax.hist(arr,bins=30)
fig  # 👈 Draw a Matplotlib chart

"""
🔗 Together:
        These two libraries are often used together for data analysis and visualization.

You know if you want to create a simple project using both NumPy and Matplotlib (like plotting a sine wave)!
"""