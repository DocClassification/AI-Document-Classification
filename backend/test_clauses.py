#random file for testing the model

from clause_identifier import identify_clauses
#testing text
text = """
This Services Agreement is entered into
between ABC Corporation and XYZ Limited.

This Agreement shall be governed by
the laws of Ontario.

Either party may terminate this Agreement
upon thirty days written notice.

The receiving party shall keep all
confidential information secret.
"""

result = identify_clauses(text)
print("raw results:", result)
for clause in result["clauses"]:
    print("Category:", clause["category"])
    print("Text:", clause["text"])
    print("Score:", clause["score"])
    print()