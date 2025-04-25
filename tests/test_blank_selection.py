import os
import sys
from helper_functions.blank_selection_helper import select_blanks_from_code, convert_to_fill_blanks_exercise
from helper_functions.difficulty_analyzer import analyze_exercise

def test_with_example(code_snippet, title="Test Exercise", show_original=True):
    """Test the enhanced blank selection with an example code snippet"""
    print("\n" + "=" * 80)
    print(f"TESTING: {title}")
    print("-" * 80)
    
    if show_original:
        print("ORIGINAL CODE:")
        print("-" * 40)
        print(code_snippet)
        print()
    
    print("RESULTS AT DIFFERENT DIFFICULTY LEVELS:")
    
    for difficulty in [1, 2, 3]:
        print(f"\nDifficulty Level {difficulty}:")
        print("-" * 40)
        
        # Create exercise
        exercise = convert_to_fill_blanks_exercise(
            code_snippet, 
            title=f"{title} (Level {difficulty})",
            difficulty=difficulty,
            num_blanks=difficulty + 1  # More blanks for higher difficulty
        )
        
        # Analyze difficulty
        exercise = analyze_exercise(exercise)
        
        # Display results
        print(f"Template with blanks:")
        print(exercise["code_template"])
        print("\nBlanks to fill in:")
        
        for i, (blank, metadata) in enumerate(zip(exercise["blanks"], exercise["blanks_metadata"])):
            print(f"  {i+1}. '{blank}' - Type: {metadata['type']}")
        
        print("\nDifficulty Analysis:")
        diff = exercise["difficulty_analysis"]
        print(f"  Score: {diff['score']}, Level: {diff['level']}")
        for line in diff["explanation"]:
            print(f"  {line}")

def main():
    """Run tests on example code snippets"""
    # Example 1: Basic loop with print
    example1 = """# Print numbers from 1 to 5
for i in range(1, 6):
    print("Number:", i)
"""

    # Example 2: Sum calculation
    example2 = """# Calculate sum of numbers from 1 to 100
total = 0
for number in range(1, 101):
    total += number
print("The sum is:", total)
"""

    # Example 3: Nested loop
    example3 = """# Print multiplication table
for i in range(1, 6):
    for j in range(1, 6):
        product = i * j
        print(f"{i} × {j} = {product}")
"""

    # Example 4: List processing with conditionals
    example4 = """# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print("Even numbers:", even_numbers)
"""

    # Run tests
    test_with_example(example1, "Basic For Loop")
    test_with_example(example2, "Sum Calculation")
    test_with_example(example3, "Nested Loops")
    test_with_example(example4, "List Filtering")

if __name__ == "__main__":
    main()