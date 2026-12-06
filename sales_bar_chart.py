# Samantha Vasquez 
# CMP 131: Week 8, Lab 1
# Program 1: Sales Bar Chart
# November 5, 2026

# Part 1: Display a Program Title
print(f'~~~ Sales Chart Program ~~~')

# Part 2: Enter the store sales
stores= 5
for store_num in range(stores): 
    print(f"Enter today's sales for Store {store_num + 1}", end='')
    sales= float(input(': '))

# Part 3: Covert and validate input 
    if sales >= 0: 
        continue
    else:
        print(f'ERROR: Value not accepted. Please enter new value.')
        print(f"Enter today's sales for Store {store_num + 1}", end='')
        sales= float(input(': '))

# Part 4: Determine the number of astericks

# Part 5: Display the Chart Heading 
print(f'Sales Bar Chart')
print(f'Each * represents $100')

# Part 6: Display the Sales Bar 
for r in range(stores):
    print(f'Store {r + 1}:')
    for i in range(ast):
        print('*', end='')
    print()
