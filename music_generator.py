import random

notes = ["C", "D", "E", "F", "G", "A", "B"]

print("===== AI Music Generator =====")

melody = []

for i in range(10):
    melody.append(random.choice(notes))

print("Generated Melody:")
print(" - ".join(melody))