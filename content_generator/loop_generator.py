#content_generator/loop_generator.py
import random
from typing import Dict, List, Any, Optional
from .base_generator import ExerciseGenerator

class LoopGenerator(ExerciseGenerator):
    
    def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
        """Generate a loop exercise with the specified pattern"""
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
        
        # Add metadata
        metadata = {
            "difficulty": 1 if blank_style == "syntax" else (2 if blank_style == "range_params" else 3),
            "concepts_tested": ["loop syntax", "range function"] if blank_style in ["syntax", "range_params"] else ["print statement", "loop body"],
            "estimated_time": 30,  # seconds
            "prerequisites": ["basic python syntax"]
        }
        
        return {
            "title": "Basic For Loop Exercise",
            "pattern": "basic_for",
            "blank_style": blank_style,
            "code_template": code_template,
            "blanks": blanks,
            "metadata": metadata
        }
    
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
                difficulty = 1
                concepts = ["variable initialization", "accumulation pattern"]
            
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
                difficulty = 1
                concepts = ["operators", "accumulation pattern"]
            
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
                difficulty = 2
                concepts = ["variable initialization", "iteration variables", "accumulation pattern"]
            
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
                difficulty = 2
                concepts = ["values and variables", "conditional logic"]
            
            # Create metadata
            metadata = {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 45,
                "prerequisites": ["basic loops", "variables"]
            }
        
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
                difficulty = 1
                concepts = ["operators", "multiplication"]
            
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
                difficulty = 1
                concepts = ["variable initialization", "accumulation pattern", "multiplication"]
            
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
                difficulty = 2
                concepts = ["values and variables", "conditional logic", "multiplication"]
            
            # Create metadata
            metadata = {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 45,
                "prerequisites": ["basic loops", "multiplication"]
            }
        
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
                difficulty = 3
                concepts = ["string concatenation", "enumerate function"]
            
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
                difficulty = 2
                concepts = ["string concatenation", "variables"]
            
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
                difficulty = 2
                concepts = ["string values", "list indexing"]
            
            # Create metadata
            metadata = {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 60, #seconds
                "prerequisites": ["basic loops", "strings"]
            }
        
        return {
            "title": f"Loop Accumulation Exercise: {acc_type.title()}",
            "pattern": "accumulation",
            "acc_type": acc_type,
            "blank_style": blank_style,
            "code_template": code_template,
            "blanks": blanks,
            "metadata": metadata
        }
    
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
                difficulty = 3
                concepts = ["nested loops", "loop syntax"]
            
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
                difficulty = 2
                concepts = ["expressions", "nested loops"]
            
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
                difficulty = 2
                concepts = ["variable initialization", "nested loops"]
            
            # Create metadata
            metadata = {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 60,
                "prerequisites": ["basic loops", "2D arrays"]
            }
        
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
                difficulty = 3
                concepts = ["nested loops", "loop syntax", "pattern printing"]
            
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
                difficulty = 2
                concepts = ["range function", "expressions", "pattern printing"]
            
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
                difficulty = 1
                concepts = ["variable initialization", "pattern printing"]
            
            # Create metadata
            metadata = {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 45,
                "prerequisites": ["basic loops", "print formatting"]
            }
        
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
                difficulty = 3
                concepts = ["nested loops", "loop syntax"]
            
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
                difficulty = 2
                concepts = ["list methods", "tuples"]
            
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
                difficulty = 2
                concepts = ["tuples", "coordinates"]
            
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
                difficulty = 1
                concepts = ["variable initialization", "coordinates"]
            
            # Create metadata
            metadata = {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 60,
                "prerequisites": ["basic loops", "tuples", "lists"]
            }
        
        return {
            "title": f"Nested Loops Exercise: {nested_type.title()}",
            "pattern": "nested_loops",
            "nested_type": nested_type,
            "blank_style": blank_style,
            "code_template": code_template,
            "blanks": blanks,
            "metadata": metadata
        }

    def format_exercise(self, exercise: Dict[str, Any]) -> str:
        # Format an exercise for display
        output = "\n" + "=" * 60 + "\n"
        output += f"EXERCISE: {exercise['title']}\n"
        output += "-" * 60 + "\n"
        
        # Add metadata display
        if 'metadata' in exercise:
            output += f"Difficulty: {exercise['metadata']['difficulty']}/3 | "
            output += f"Est. Time: {exercise['metadata']['estimated_time']} sec\n"
            output += f"Concepts: {', '.join(exercise['metadata']['concepts_tested'])}\n"
            output += "-" * 60 + "\n"
        
        output += "Fill in the blanks in this code:\n\n"
        output += f"{exercise['code_template']}\n\n"
        
        output += "Fill in with:\n"
        for i, blank in enumerate(exercise['blanks']):
            output += f"  {i+1}. {blank}\n"
        
        output += "=" * 60
        return output