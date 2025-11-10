# What data type is the variable `mystery` at the end of the script?
# What data types does it hold at certain points earlier in the script?

mystery = None
mystery = "Sommerfeld"
mystery = 137
mystery = mystery + 0.0

print(type(mystery))
"""At the end of the script, the variable mystery is of type float because the last operation is mystery = mystery + 0.0, which converts it to a float.

Earlier in the script, mystery holds different types:

First, it is None (type: NoneType)
Then, it is "Sommerfeld" (type: str)
Next, it is 137 (type: int)
Finally, it becomes 137.0 (type: float)"""