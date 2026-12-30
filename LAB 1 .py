# Knowledge Representation using Python

knowledge_base = {
    "Socrates": "Human",
    "Ravi": "Human",
    "Tom": "Animal"
}

def is_mortal(name):
    if knowledge_base.get(name) == "Human":
        return True
    return False

name = input("Enter a name: ")

if is_mortal(name):
    print(name, "is mortal.")
else:
    print("Mortality cannot be inferred from the rule.")

print("Knowledge Base:", knowledge_base)
