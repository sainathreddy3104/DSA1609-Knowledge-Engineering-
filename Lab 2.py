# Knowledge Acquisition using Python

knowledge_base = {}

def acquire_knowledge():
    n = int(input("Enter number of facts: "))

    for i in range(n):
        key = input("Enter topic: ")
        value = input("Enter information: ")
        knowledge_base[key] = value

def display_knowledge():
    print("\nKnowledge Base:")

    for key, value in knowledge_base.items():
        print(key, ":", value)

acquire_knowledge()
display_knowledge()
