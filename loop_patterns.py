# Samantha Vasquez 
# CMP 131: Week 8, Lab 1
# Program 2: Increasing and Decreasing Loop Patterns
# December 6, 2026

# Part 1: Display a Program Title
print(f'~~~ Increasing and Decreasing Loop Patterns ~~~')

# Part 2: Display Pattern A 
print(f'Pattern A') # part 5
print(f'-----------')
base= 10 
for r in range(base):
    for c in range(r + 1):
        print('+', end='')
    print()


# Part 3: Display Pattern B
print(f'\nPattern B') # part 5
print(f'-----------')
base= 10
for r in range(base,0,-1):
    for c in range(0, r):
        print('+', end='')
    print()