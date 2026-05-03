pycounter.py

reviews.csv

localAl.py

orders.csv

find duplicate.py

non-repeating.py

1

import ollama

80

2

3

4

while True:

question input("Ask something (or type 'exit' to quit): ")

5

6

if question.lower() in ('exit', 'quit']:

7

B

print("Goodbye!")

break

10

response ollama.generate(model='mistral, prompt=question)

11

12

print("Answer:", response['response'])