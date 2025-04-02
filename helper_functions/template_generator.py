# helper_functions/template_generator.py

import random
import re
from typing import Dict, List, Any, Tuple

class TemplateGenerator:
    # Generates exercise templates dynamically based on template definitions
    
    def __init__(self):
        self.templates = {}
        self.load_default_templates()
    
    def load_default_templates(self):
        # Load the default set of template definitions
        
        # Basic for loop template
        self.add_template(
            "basic_for",
            {
                "title": "Basic For Loop Exercise",
                "complete_code": """# Print numbers in a range
def print_numbers():
    # Initialize a loop to iterate through numbers
    for i in range(1, 10):
        print(i)

# Call the function
print_numbers()""",
                "blank_options": [
                    {
                        "name": "syntax",
                        "blanks": {
                            "loop_syntax": ("for i in", "_____ i _____")
                        },
                        "answers": ["for", "in"],
                        "difficulty": 1,
                        "concepts": ["loop syntax", "for loops"]
                    },
                    {
                        "name": "range_params",
                        "blanks": {
                            "range_values": ("range(1, 10)", "range(_____, _____)")
                        },
                        "answers": ["1", "10"],
                        "difficulty": 2,
                        "concepts": ["range function", "parameters"]
                    },
                    {
                        "name": "body",
                        "blanks": {
                            "print_statement": ("print(i)", "_____")
                        },
                        "answers": ["print(i)"],
                        "difficulty": 1,
                        "concepts": ["print statement", "loop body"]
                    }
                ],
                "variations": [
                    # Different function names
                    {"original": "print_numbers", "alternatives": ["display_range", "iterate_values"]},
                    # Different range values
                    {"original": "range(1, 10)", "alternatives": ["range(0, 5)", "range(1, 15)", "range(5)"]},
                    # Different print statements
                    {"original": "print(i)", "alternatives": ["print(f\"Number: {i}\")", "print(f\"Value: {i}\")"]}
                ]
            }
        )
        
        # Accumulation template (sum)
        self.add_template(
            "accumulation",
            {
                "title": "Loop Accumulation Exercise",
                "complete_code": """# Calculate the sum of numbers
def calculate_sum():
    numbers = [5, 10, 15, 8, 12, 3]
    total = 0
    for num in numbers:
        total += num
    return total

# Call and print the result
result = calculate_sum()
print(f"Sum of numbers: {result}")""",
                "blank_options": [
                    {
                        "name": "initialization",
                        "blanks": {
                            "init_value": ("total = 0", "total = _____")
                        },
                        "answers": ["0"],
                        "difficulty": 1,
                        "concepts": ["variable initialization", "accumulation pattern"]
                    },
                    {
                        "name": "accumulation",
                        "blanks": {
                            "accumulator": ("total += num", "total _____ num")
                        },
                        "answers": ["+="],
                        "difficulty": 1,
                        "concepts": ["operators", "accumulation pattern"]
                    },
                    {
                        "name": "combined",
                        "blanks": {
                            "init_value": ("total = 0", "_____ = 0"),
                            "loop_var": ("for num in", "for _____ in")
                        },
                        "answers": ["total", "num"],
                        "difficulty": 2,
                        "concepts": ["variable naming", "iteration variables"]
                    }
                ],
                "variations": [
                    # Different function names
                    {"original": "calculate_sum", "alternatives": ["sum_values", "add_numbers"]},
                    # Different number lists
                    {"original": "[5, 10, 15, 8, 12, 3]", "alternatives": ["[2, 4, 6, 8, 10]", "[7, 14, 21, 28]", "[1, 3, 5, 7, 9, 11, 13]"]},
                    # Different variable names
                    {"original": "total", "alternatives": ["sum", "accumulator", "result"]},
                    # Different loop variable names
                    {"original": "num", "alternatives": ["number", "value", "n"]}
                ]
            }
        )
        
        # Nested loops template
        self.add_template(
            "nested_loops",
            {
                "title": "Nested Loops Exercise",
                "complete_code": """# Create a multiplication table
def create_multiplication_table():
    rows, cols = 3, 4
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
    print(row)""",
                "blank_options": [
                    {
                        "name": "loop_keywords",
                        "blanks": {
                            "outer_loop": ("for i in", "_____ i in"),
                            "inner_loop": ("for j in", "_____ j in")
                        },
                        "answers": ["for", "for"],
                        "difficulty": 3,
                        "concepts": ["nested loops", "loop syntax"]
                    },
                    {
                        "name": "expression",
                        "blanks": {
                            "calculation": ("i * j", "_____")
                        },
                        "answers": ["i * j"],
                        "difficulty": 2,
                        "concepts": ["expressions", "multiplication"]
                    },
                    {
                        "name": "dimensions",
                        "blanks": {
                            "dimensions": ("rows, cols = 3, 4", "rows, cols = _____, _____")
                        },
                        "answers": ["3", "4"],
                        "difficulty": 1,
                        "concepts": ["variable initialization", "parameters"]
                    }
                ],
                "variations": [
                    # Different function names
                    {"original": "create_multiplication_table", "alternatives": ["generate_table", "make_mult_table"]},
                    # Different dimensions
                    {"original": "rows, cols = 3, 4", "alternatives": ["rows, cols = 2, 5", "rows, cols = 4, 4", "rows, cols = 5, 3"]},
                    # Different variable names
                    {"original": "table", "alternatives": ["result", "grid", "matrix"]}
                ]
            }
        )
    
    def add_template(self, pattern_type: str, template_def: Dict[str, Any]):
        # Add a template definition to the generator
        self.templates[pattern_type] = template_def
    
    def generate_from_template(self, pattern_type: str) -> Dict[str, Any]:
        # Generate a new exercise from a template definition
        if pattern_type not in self.templates:
            raise ValueError(f"Unknown pattern type: {pattern_type}")
        
        template = self.templates[pattern_type]
        
        # Start with the complete code
        code = template["complete_code"]
        
        # Apply random variations
        code = self._apply_variations(code, template["variations"])
        
        # Select blank style
        blank_option = random.choice(template["blank_options"])
        blank_style = blank_option["name"]
        
        # Create template with blanks
        code_with_blanks = self._generate_exercise_template(
            code, 
            blank_option["blanks"]
        )
        
        # Get answers, difficulty and concepts
        blanks = blank_option["answers"]
        difficulty = blank_option["difficulty"]
        concepts = blank_option["concepts"]
        
        # Create the exercise
        return {
            "title": template["title"],
            "pattern": pattern_type,
            "blank_style": blank_style,
            "code_template": code_with_blanks,
            "blanks": blanks,
            "metadata": {
                "difficulty": difficulty,
                "concepts_tested": concepts,
                "estimated_time": 30 + (difficulty * 15),  # Simple time estimate formula
                "prerequisites": ["basic python syntax"]
            }
        }
    
    def _apply_variations(self, code: str, variations: List[Dict[str, Any]]) -> str:
        # Apply random variations to the code
        result = code
        
        for variation in variations:
            original = variation["original"]
            # Randomly decide whether to apply this variation
            if random.choice([True, False]):
                alternative = random.choice(variation["alternatives"])
                result = result.replace(original, alternative)
        
        return result
    
    def _generate_exercise_template(self, code: str, blanks: Dict[str, Tuple[str, str]]) -> str:
        # Generate a template with blanks from complete code
        templated_code = code
        
        for region, (original, blanked) in blanks.items():
            templated_code = templated_code.replace(original, blanked)
            
        return templated_code