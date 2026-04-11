# Understanding Notebook Cells: Code vs. Markdown

When you open a Jupyter Notebook, you aren't greeted with a giant blank text file (like you would be in a standard python `.py` script). Instead, you are presented with a **Cell**. 

A Notebook is essentially a vertical stack of these independent cells. The genius of Jupyter is that these cells do not all have to serve the same purpose. They are primarily split into two powerful types: **Code Cells** and **Markdown Cells**.

---

## 1. Code Cells
This is where the actual computational work happens. 

- **Purpose:** To write executable Python instructions.
- **Appearance:** By default, every new cell is a Code cell. They usually have an `In [ ]:` prefix on the left-hand side.
- **Execution:** When you click inside a Code cell and press `Shift + Enter` (or click the "Run" button), the Notebook engine reads the Python syntax, executes it against your computer's memory, and prints the result immediately below the cell in an `Out [ ]:` block.
- **Example Usage:** 
  Writing `df = pd.read_csv('student_project_data.csv')` to load data, or writing plotting code to instantly display a Seaborn correlation heatmap inline.

---

## 2. Markdown Cells
A notebook filled *only* with code is very difficult for a non-technical stakeholder to read. That's where Markdown steps in.

- **Purpose:** To render rich text, explanations, titles, and even math equations seamlessly alongside the code.
- **Appearance:** To change a cell into a Markdown cell, click the cell, look at the top toolbar dropdown menu (which defaults to "Code"), and change it to "Markdown."
- **Execution:** When you press `Shift + Enter` on a Markdown cell, it doesn't try to run Python. Instead, it instantly renders your formatting syntax into beautiful HTML text.
- **Example Usage:**
  Writing `# Student Grade Analysis` to render a giant Header 1, or writing `**Conclusion:** Students with more commits pass more often` to render bold text directly above a code snippet.

---

## 3. The Power of "Literate Programming"
By interweaving **Code** and **Markdown** cells, Data Scientists achieve what is known as *Literate Programming*. 

You can write a paragraph explaining *why* you are filtering out certain student anomalies (Markdown), immediately followed by the script that actually filters them (Code), and finally capped with a chart showing the result. We utilized this exact concept if you review the original interactive `.ipynb` drafts before we compiled them into `analysis.py`!

### Pro Tip Shortcuts:
- Tap `Esc` then `M`: Instantly converts the current cell to Markdown.
- Tap `Esc` then `Y`: Instantly converts the current cell back to Code.
- `Shift + Enter`: Runs the current cell and selects the one below it.
