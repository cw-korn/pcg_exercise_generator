import random
from typing import Dict, List, Any
import io
import sys

# Generates Python loop-based exercises with three core patterns 
class LoopGenerator:
    
    # Generate a loop exercise with the specified pattern, returning only the exercise.
    def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
        if pattern == "random":
            pattern = random.choice(["basic_for", "accumulation", "nested_loops"])
        
        if pattern == "basic_for":
            return self._generate_basic_for()
        elif pattern == "accumulation":
            return self._generate_accumulation()
        elif pattern == "nested_loops":
            return self._generate_nested_loops()
        else:
            raise ValueError(f"Unknown pattern: {pattern}")
    
    # Generate a basic for loop exercise 
    def _generate_basic_for(self) -> Dict[str, Any]:
        blank_style = random.choice(["syntax", "range_params", "body"])
        
        if blank_style == "syntax":
            code_template = """# Print numbers in a range
def print_numbers():
    # TODO: Complete the loop syntax
    _____ i _____ range(1, 10):
        print(i)

# Call the function
print_numbers()"""
            blanks = ["for", "in"]
        
        elif blank_style == "range_params":
            start = random.randint(1, 5)
            end = start + random.randint(5, 10)
            
            code_template = f"""# Print numbers from {start} to {end-1}
def print_range():
    # TODO: Complete the range parameters
    for i in range(_____, _____):
        print(i)

# Call the function
print_range()"""
            blanks = [str(start), str(end)]
        
        else:  # body
            code_template = """# Print each number in the range
def print_numbers():
    for i in range(1, 10):
        # TODO: Complete the loop body
        _____

# Call the function
print_numbers()"""
            blanks = ["print(i)"]
        
        return {
            "title": "Basic For Loop Exercise",
            "pattern": "basic_for",
            "blank_style": blank_style,
            "code_template": code_template,
            "blanks": blanks
        }
    
    # Generate a loop accumulation exercise (no solution or hints)
    def _generate_accumulation(self) -> Dict[str, Any]:
        acc_type = random.choice(["sum", "product", "concatenation"])
        
        if acc_type == "sum":
            numbers = [random.randint(1, 20) for _ in range(random.randint(5, 8))]
            blank_style = random.choice(["initialization", "accumulation", "combined", "numeric_values"])
            
            if blank_style == "initialization":
                code_template = f"""# Calculate the sum of numbers
def calculate_sum():
    numbers = {numbers}
    # TODO: Initialize the accumulator variable
    total = _____
    for num in numbers:
        total += num
    return total

# Call and print the result
result = calculate_sum()
print(f"Sum of numbers: {{result}}")"""
                blanks = ["0"]
            
            elif blank_style == "accumulation":
                code_template = f"""# Calculate the sum of numbers
def calculate_sum():
    numbers = {numbers}
    total = 0
    for num in numbers:
        # TODO: Add the current number to the total
        total _____ num
    return total

# Call and print the result
result = calculate_sum()
print(f"Sum of numbers: {{result}}")"""
                blanks = ["+="]
            
            elif blank_style == "combined":
                code_template = f"""# Calculate the sum of numbers
def calculate_sum():
    numbers = {numbers}
    # TODO: Complete the summation code
    _____ = 0
    for _____ in numbers:
        total += num
    return total

# Call and print the result
result = calculate_sum()
print(f"Sum of numbers: {{result}}")"""
                blanks = ["total", "num"]
            
            else:  # numeric_values
                num_index1 = random.randint(0, len(numbers) - 1)
                num_index2 = random.randint(0, len(numbers) - 1)
                while num_index2 == num_index1:
                    num_index2 = random.randint(0, len(numbers) - 1)
                
                num_value1 = numbers[num_index1]
                num_value2 = numbers[num_index2]
                
                modified_numbers = numbers.copy()
                modified_numbers[num_index1] = "_____"
                modified_numbers[num_index2] = "_____"
                
                code_template = f"""# Calculate the sum of numbers
def calculate_sum():
    numbers = {modified_numbers}
    total = 0
    for num in numbers:
        if num != "_____":  # Skip placeholders
            total += num
    return total

# Call and print the result
result = calculate_sum()
print(f"Sum of numbers: {{result}}")"""
                blanks = [str(num_value1), str(num_value2)]
        
        elif acc_type == "product":
            numbers = [random.randint(1, 5) for _ in range(random.randint(3, 5))]
            blank_style = random.choice(["operator", "initialization", "numeric_values"])
            
            if blank_style == "operator":
                code_template = f"""# Calculate the product of numbers
def calculate_product():
    numbers = {numbers}
    # TODO: Complete the product calculation
    product = 1
    for num in numbers:
        product _____ num
    return product

# Call and print the result
result = calculate_product()
print(f"Product of numbers: {{result}}")"""
                blanks = ["*="]
            
            elif blank_style == "initialization":
                code_template = f"""# Calculate the product of numbers
def calculate_product():
    numbers = {numbers}
    # TODO: Complete the product calculation
    product = _____
    for num in numbers:
        product *= num
    return product

# Call and print the result
result = calculate_product()
print(f"Product of numbers: {{result}}")"""
                blanks = ["1"]
            
            else:  # numeric_values
                num_index = random.randint(0, len(numbers) - 1)
                num_value = numbers[num_index]
                
                modified_numbers = numbers.copy()
                modified_numbers[num_index] = "_____"
                
                code_template = f"""# Calculate the product of numbers
def calculate_product():
    numbers = {modified_numbers}
    product = 1
    for num in numbers:
        if num != "_____":  # Skip placeholders
            product *= num
    return product

# Call and print the result
result = calculate_product()
print(f"Product of numbers: {{result}}")"""
                blanks = [str(num_value)]
        
        else:  # concatenation
            words = random.sample(
                ["hello", "world", "python", "coding", "loops", "string"], 
                random.randint(3, 5)
            )
            blank_style = random.choice(["function", "variable", "words"])
            
            if blank_style == "function":
                code_template = f"""# Concatenate strings with a separator
def join_strings():
    words = {words}
    # TODO: Complete the string concatenation
    result = ""
    for i, word in _____:
        if i > 0:
            result += " | "
        result += word
    return result

# Call and print the result
joined = join_strings()
print(f"Joined string: {{joined}}")"""
                blanks = ["enumerate(words)"]
            
            elif blank_style == "variable":
                code_template = f"""# Concatenate strings with a separator
def join_strings():
    words = {words}
    # TODO: Complete the string concatenation
    result = ""
    for i, word in enumerate(words):
        if i > 0:
            result += " | "
        result += _____
    return result

# Call and print the result
joined = join_strings()
print(f"Joined string: {{joined}}")"""
                blanks = ["word"]
            
            else:  # words
                word_index1 = random.randint(0, len(words) - 1)
                word_index2 = random.randint(0, len(words) - 1)
                while word_index2 == word_index1:
                    word_index2 = random.randint(0, len(words) - 1)
                
                word_value1 = words[word_index1]
                word_value2 = words[word_index2]
                
                modified_words = words.copy()
                modified_words[word_index1] = "_____"
                modified_words[word_index2] = "_____"
                
                code_template = f"""# Concatenate strings with a separator
def join_strings():
    words = {modified_words}
    # First, replace the blanks with actual words
    words_copy = words.copy()
    words_copy[{word_index1}] = _____  # First blank
    words_copy[{word_index2}] = _____  # Second blank
    
    # Now join the words
    result = ""
    for i, word in enumerate(words_copy):
        if i > 0:
            result += " | "
        result += word
    return result

# Call and print the result
joined = join_strings()
print(f"Joined string: {{joined}}")"""
                blanks = [f'"{word_value1}"', f'"{word_value2}"']
        
        return {
            "title": f"Loop Accumulation Exercise: {acc_type.title()}",
            "pattern": "accumulation",
            "acc_type": acc_type,
            "blank_style": blank_style,
            "code_template": code_template,
            "blanks": blanks
        }
    
    # Generate a nested loops exercise (no solution or hints)
    def _generate_nested_loops(self) -> Dict[str, Any]:
        nested_type = random.choice(["matrix", "pattern", "coordinates"])
        
        if nested_type == "matrix":
            rows = random.randint(3, 5)
            cols = random.randint(3, 5)
            blank_style = random.choice(["loop_keywords", "expression", "dimensions"])
            
            if blank_style == "loop_keywords":
                code_template = f"""# Create a multiplication table
def create_multiplication_table():
    rows, cols = {rows}, {cols}
    # TODO: Complete the nested loops
    table = []
    _____ i in range(1, rows + 1):
        row = []
        _____ j in range(1, cols + 1):
            row.append(i * j)
        table.append(row)
    return table

# Call and print the result
table = create_multiplication_table()
for row in table:
    print(row)"""
                blanks = ["for", "for"]
            
            elif blank_style == "expression":
                code_template = f"""# Create a multiplication table
def create_multiplication_table():
    rows, cols = {rows}, {cols}
    # TODO: Complete the nested loops
    table = []
    for i in range(1, rows + 1):
        row = []
        for j in range(1, cols + 1):
            row.append(_____)
        table.append(row)
    return table

# Call and print the result
table = create_multiplication_table()
for row in table:
    print(row)"""
                blanks = ["i * j"]
            
            else:  # dimensions
                code_template = f"""# Create a multiplication table
def create_multiplication_table():
    # TODO: Fill in the dimensions
    rows, cols = _____, _____
    table = []
    for i in range(1, rows + 1):
        row = []
        for j in range(1, cols + 1):
            row.append(i * j)
        table.append(row)
    return table

# Call and print the result
table = create_multiplication_table()
for row in table:
    print(row)"""
                blanks = [str(rows), str(cols)]
        
        elif nested_type == "pattern":
            size = random.randint(4, 7)
            blank_style = random.choice(["loop_keywords", "range_expression", "size_value"])
            
            if blank_style == "loop_keywords":
                code_template = f"""# Print a triangle pattern
def print_triangle():
    size = {size}
    # TODO: Complete the nested loops
    _____ i in range(size):
        _____ j _____ range(i + 1):
            print("*", end="")
        print()  # Newline after each row

# Call the function
print_triangle()"""
                blanks = ["for", "for", "in"]
            
            elif blank_style == "range_expression":
                code_template = f"""# Print a triangle pattern
def print_triangle():
    size = {size}
    # TODO: Complete the range expression
    for i in range(size):
        for j in range(_____):
            print("*", end="")
        print()  # Newline after each row

# Call the function
print_triangle()"""
                blanks = ["i + 1"]
            
            else:  # size_value
                code_template = f"""# Print a triangle pattern
def print_triangle():
    # TODO: Set the pattern size
    size = _____
    for i in range(size):
        for j in range(i + 1):
            print("*", end="")
        print()  # Newline after each row

# Call the function
print_triangle()"""
                blanks = [str(size)]
        
        else:  # coordinates
            width = random.randint(3, 5)
            height = random.randint(3, 5)
            blank_style = random.choice(["keywords", "method", "tuple", "dimensions"])
            
            if blank_style == "keywords":
                code_template = f"""# Generate all coordinates in a grid
def generate_coordinates():
    width, height = {width}, {height}
    # TODO: Complete the nested loops
    coordinates = []
    for x _____ range(width):
        _____ y in range(height):
            coordinates.append((x, y))
    return coordinates

# Call and print the result
coords = generate_coordinates()
print(f"Generated {{len(coords)}} coordinates")
for coord in coords:
    print(coord)"""
                blanks = ["in", "for"]
            
            elif blank_style == "method":
                code_template = f"""# Generate all coordinates in a grid
def generate_coordinates():
    width, height = {width}, {height}
    # TODO: Complete the list operation
    coordinates = []
    for x in range(width):
        for y in range(height):
            coordinates._____(_____)
    return coordinates

# Call and print the result
coords = generate_coordinates()
print(f"Generated {{len(coords)}} coordinates")
for coord in coords:
    print(coord)"""
                blanks = ["append", "(x, y)"]
            
            elif blank_style == "tuple":
                code_template = f"""# Generate all coordinates in a grid
def generate_coordinates():
    width, height = {width}, {height}
    # TODO: Complete the coordinate tuple
    coordinates = []
    for x in range(width):
        for y in range(height):
            coordinates.append(_____)
    return coordinates

# Call and print the result
coords = generate_coordinates()
print(f"Generated {{len(coords)}} coordinates")
for coord in coords:
    print(coord)"""
                blanks = ["(x, y)"]
            
            else:  # dimensions
                code_template = f"""# Generate all coordinates in a grid
def generate_coordinates():
    # TODO: Set the grid dimensions
    width, height = _____, _____
    coordinates = []
    for x in range(width):
        for y in range(height):
            coordinates.append((x, y))
    return coordinates

# Call and print the result
coords = generate_coordinates()
print(f"Generated {{len(coords)}} coordinates")
for coord in coords:
    print(coord)"""
                blanks = [str(width), str(height)]
        
        return {
            "title": f"Nested Loops Exercise: {nested_type.title()}",
            "pattern": "nested_loops",
            "nested_type": nested_type,
            "blank_style": blank_style,
            "code_template": code_template,
            "blanks": blanks
        }

    def format_exercise(self, exercise: Dict[str, Any]) -> str:
        """
        Format an exercise for display
        """
        output = "\n" + "=" * 60 + "\n"
        output += f"EXERCISE: {exercise['title']}\n"
        output += "-" * 60 + "\n"
        output += "Fill in the blanks in this code:\n\n"
        output += f"{exercise['code_template']}\n\n"
        
        output += "Fill in with:\n"
        for i, blank in enumerate(exercise['blanks']):
            output += f"  {i+1}. {blank}\n"
        
        output += "=" * 60
        return output


def run_interactive_demo():
    """
    Run an interactive demo for the exercise generator 
    """
    generator = LoopGenerator()
    
    print("PYTHON LOOP EXERCISE GENERATOR")
    print("=" * 50)
    
    while True:
        print("\nChoose an exercise pattern:")
        print("  1. Basic For Loops")
        print("  2. Accumulation Patterns")
        print("  3. Nested Loops")
        print("  4. Random Pattern")
        print("  5. Quit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '5':
            break
        
        pattern_map = {
            '1': "basic_for",
            '2': "accumulation",
            '3': "nested_loops",
            '4': "random"
        }
        
        if choice not in pattern_map:
            print("Invalid choice. Please enter a number between 1 and 5.")
            continue
        
        pattern = pattern_map[choice]
        exercise = generator.generate_exercise(pattern)
        
        print(f"\nPattern: {exercise['pattern'].replace('_', ' ').title()}")
        if 'blank_style' in exercise:
            print(f"Blank Style: {exercise['blank_style'].replace('_', ' ').title()}")
        if 'acc_type' in exercise:
            print(f"Accumulation Type: {exercise['acc_type'].replace('_', ' ').title()}")
        if 'nested_type' in exercise:
            print(f"Nested Loop Type: {exercise['nested_type'].replace('_', ' ').title()}")
        
        print(generator.format_exercise(exercise))
    
    print("\nThank you for using the Python Loop Exercise Generator!")
    

if __name__ == "__main__":
    run_interactive_demo()
