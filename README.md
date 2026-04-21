🧠 What I Learned From This Challenge

📌 1. Understanding Git Warnings (LF vs CRLF)
LF (Line Feed) → used by Mac/Linux
CRLF (Carriage Return + Line Feed) → used by Windows

Git warning:
LF will be replaced by CRLF

👉🏾 This is NOT an error
👉🏾 It just means Git may convert line endings

📌 2. Exploring Data with Pandas

data.columns

👉🏾 Shows all column names in a dataset

Example:
Index(['X', 'Y', 'Primary Fur Color', ...], dtype='object')

👉🏾 Helps to:

Identify correct column
Avoid spelling mistakes
Understand structure
📌 3. Filtering Data

data[data["Primary Fur Color"] == "Gray"]

👉🏾 Returns only rows where the condition is true

📌 4. Counting Data

len(data[data["Primary Fur Color"] == "Gray"])

👉🏾 Counts how many rows match the condition

📌 5. Case Sensitivity Matters

"Black" ✅
"black" ❌

👉🏾 Values must match EXACTLY

📌 6. Creating a New DataFrame

import pandas

squirrel_count = pandas.DataFrame({
"Fur Color": ["Gray", "Black", "Cinnamon"],
"Count": [gray_count, black_count, cinnamon_count]
})

👉🏾 Used to organise results clearly

📌 7. Exporting Data

squirrel_count.to_csv("squirrel_count.csv")

👉🏾 Saves results to a file

💬 Reflection
* This project helped me move from just learning Python to actually working with real data.

I learned how to:
* break problems into steps
* debug errors
* use pandas for data analysis
* track progress using Git

📁 Output Example
Fur, Color,    Count
0,   Gray,     2473
1,   Black,    103
2,   Cinnamon, 392

🚀 Tools Used
* Python
* Pandas
* Git
* GitHub
