# helper_functions/variation_enhanced_parser.py
import re
import os
import random
import math
from typing import Dict, List, Any, Tuple

def parse_python_file(file_path: str) -> Dict[str, Any]:
    # Parse a Python file into a template and identify blanks.
    with open(file_path, 'r') as f:
        code = f.read()
    
    # Create basic template
    template = {
        "title": extract_title(file_path),
        "complete_code": code,
        "blank_options": [],
        "variations": []
    }
    
    # Identify potential blank spots with enhanced context awareness
    blank_options = identify_potential_blanks(code)
    template["blank_options"] = blank_options
    
    return template

def extract_title(file_path: str) -> str:
    #Extract a title from the file name.
    base_name = os.path.basename(file_path)
    name_without_ext = os.path.splitext(base_name)[0]
    # Convert snake_case to Title Case
    title = ' '.join(word.capitalize() for word in name_without_ext.split('_'))
    return f"{title} Exercise"

def is_within_string_literal(code: str, position: int) -> bool:
    # Check if a character position in code is inside a string literal.
    # Count quotes before this position
    single_quotes = 0
    double_quotes = 0
    escape_active = False
    
    for i in range(position):
        char = code[i]
        if escape_active:
            escape_active = False
            continue
            
        if char == '\\':
            escape_active = True
        elif char == "'":
            if double_quotes % 2 == 0:  # Not inside double quotes
                single_quotes += 1
        elif char == '"':
            if single_quotes % 2 == 0:  # Not inside single quotes
                double_quotes += 1
    
    # If either quote type has an odd count, we're inside a string
    return (single_quotes % 2 == 1) or (double_quotes % 2 == 1)

def detect_context(code: str, position: int) -> Dict[str, Any]:
    # Detect syntactic and semantic context of a code element.
    context = {
        "in_string_literal": False,
        "in_comment": False,
        "in_print_statement": False,
        "is_output_string": False,
        "in_loop_body": False,
        "in_condition": False,
        "indentation_level": 0
    }
    
    # Check if within string literal
    context["in_string_literal"] = is_within_string_literal(code, position)
    
    # Get the line containing this position
    line_start = code.rfind('\n', 0, position) + 1
    line_end = code.find('\n', position)
    if line_end == -1:
        line_end = len(code)
    line = code[line_start:line_end]
    
    # Check indentation level
    leading_spaces = len(line) - len(line.lstrip())
    context["indentation_level"] = leading_spaces
    
    # Check if in a comment
    line_prefix = line[:position - line_start]
    context["in_comment"] = '#' in line_prefix
    
    # Check if in a print statement
    print_match = re.search(r'print\s*\(', line_prefix)
    context["in_print_statement"] = print_match is not None
    
    # Check if it's an output string in a print statement
    if context["in_print_statement"] and context["in_string_literal"]:
        # Look for the element to determine if it's a string literal
        next_quote = code.find('"', position)
        prev_quote = code.rfind('"', 0, position)
        if next_quote > 0 and prev_quote > 0:
            potential_string = code[prev_quote:next_quote+1]
            if re.match(r'^"[^"]*"$', potential_string) or re.match(r'^\'[^\']*\'$', potential_string):
                context["is_output_string"] = True
    
    # Check if in a loop body or condition based on indentation and previous lines
    if context["indentation_level"] > 0:
        # Look for the parent line (with less indentation)
        parent_line_end = line_start - 1
        while parent_line_end >= 0:
            parent_line_start = code.rfind('\n', 0, parent_line_end) + 1
            if parent_line_start < 0:
                parent_line_start = 0
            
            parent_line = code[parent_line_start:parent_line_end]
            parent_indent = len(parent_line) - len(parent_line.lstrip())
            
            if parent_indent < context["indentation_level"]:
                # Found a line with less indentation - check if it's a loop or condition
                if re.search(r'for\s+.*\s+in\s+.*:', parent_line) or re.search(r'while\s+.*:', parent_line):
                    context["in_loop_body"] = True
                if re.search(r'if\s+.*:', parent_line) or re.search(r'else\s*:', parent_line) or re.search(r'elif\s+.*:', parent_line):
                    context["in_condition"] = True
                break
            
            parent_line_end = parent_line_start - 1
    
    return context

def is_appropriate_blank_candidate(element: str, context: Dict[str, Any]) -> bool:
    # Decide if a code element is a good blank candidate.
    # Avoid string literals in print statements (output messages)
    if context["is_output_string"]:
        return False
    
    # Avoid comments
    if context["in_comment"]:
        return False
    
    # Avoid regular string literals (not part of f-strings)
    if context["in_string_literal"] and not ('{' in element and '}' in element):
        return False
    
    # Avoid common punctuation and syntax elements
    if element in [".", ",", ":", ";", "(", ")", "[", "]", "{", "}"]:
        return False
    
    # Avoid Python keywords that wouldn't be educational
    if element in ["True", "False", "None"]:
        return False
    
    return True

def calculate_blank_difficulty(element: str, context: Dict[str, Any]) -> int:
    # Estimate the difficulty level of a code element.
    # Basic keywords
    if element in ["for", "in", "while"]:
        return 1  # Very Easy
    
    if element in ["if", "else", "elif", "break", "continue", "return"]:
        return 1  # Very Easy
    
    # Basic operators
    if element in ["+", "-", "*", "/", "%"]:
        # Operators in loop bodies are more complex
        if context["in_loop_body"]:
            return 3  # Moderate
        return 2  # Easy
    
    # Assignment operators
    if element in ["+=", "-=", "*=", "/=", "%="]:
        # Accumulation in loops is more complex
        if context["in_loop_body"]:
            return 4  # Hard
        return 2  # Easy
    
    # Comparison operators
    if element in ["==", "!=", "<", ">", "<=", ">=", "is", "is not"]:
        return 3  # Moderate
    
    # Boolean operators
    if element in ["and", "or", "not"]:
        return 4  # Hard
    
    # List methods
    if element in ["append", "extend", "insert", "remove", "pop", "clear", "index", "count", "sort", "reverse"]:
        return 3  # Moderate
    
    # Range parameters (numbers)
    if element.isdigit():
        # Complex ranges have higher difficulty
        if ',' in element:
            return 3  # Moderate
        return 2  # Easy
    
    # Variable names - adjust based on context
    if context["in_loop_body"]:
        return 2  # Easy (variables in loop bodies)
    elif context["in_condition"]:
        return 3  # Moderate (variables in conditions)
    
    # Default - assume it's a simple variable
    return 1  # Very Easy

def determine_educational_value(element: str, context: Dict[str, Any]) -> float:
    # Estimate the educational value of a code element.
    # Core programming concepts have high value
    if element in ["for", "in", "while"]:
        return 0.7  # High value for loop syntax
    
    if element in ["if", "else", "elif"]:
        return 0.7  # High value for conditional syntax
    
    # Operators have high value, especially in loops
    if element in ["+", "-", "*", "/", "%", "+=", "-=", "*=", "/=", "%="]:
        if context["in_loop_body"]:
            return 0.9  # Very high value for operations in loops
        return 0.7  # High value for operations
    
    # Comparison operators have high value in conditions
    if element in ["==", "!=", "<", ">", "<=", ">=", "is", "is not"]:
        return 0.8  # High value for comparisons
    
    # List methods have high value
    if element in ["append", "extend", "insert", "remove", "pop"]:
        return 0.9  # Very high value for list operations
    
    # Variables have medium value
    return 0.5  # Medium value for variables and other elements

def identify_potential_blanks(code: str) -> List[Dict[str, Any]]:
    # Identify potential blanks in code with context.
    potential_blanks = []
    
    # Find keywords
    keyword_pattern = r'\b(for|in|if|else|elif|while|break|continue|return)\b'
    for match in re.finditer(keyword_pattern, code):
        keyword = match.group(1)
        pos = match.start(1)
        
        # Check context
        context = detect_context(code, pos)
        
        # Check if appropriate
        if is_appropriate_blank_candidate(keyword, context):
            # Get the line
            line_start = code.rfind('\n', 0, pos) + 1
            line_end = code.find('\n', pos)
            if line_end == -1:
                line_end = len(code)
            line = code[line_start:line_end]
            
            # Calculate difficulty and value
            difficulty = calculate_blank_difficulty(keyword, context)
            educational_value = determine_educational_value(keyword, context)
            
            # Create blank info
            blank_info = {
                "name": f"keyword_{len(potential_blanks)+1}",
                "blank_type": "keyword",
                "element": keyword,
                "position": pos,
                "line": line,
                "blanks": {
                    f"blank_{len(potential_blanks)+1}": (keyword, "_____")
                },
                "answers": [keyword],
                "difficulty": difficulty,
                "educational_value": educational_value,
                "concepts": ["keywords", "syntax"],
                "context": context
            }
            
            # Add specific concepts based on keyword
            if keyword in ["for", "in", "while"]:
                blank_info["concepts"].append("loops")
                blank_info["blank_type"] = "loop_syntax"
            elif keyword in ["if", "else", "elif"]:
                blank_info["concepts"].append("conditionals")
                blank_info["blank_type"] = "basic_keyword"
            
            potential_blanks.append(blank_info)
    
    # Find variables
    var_pattern = r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b'
    for match in re.finditer(var_pattern, code):
        var_name = match.group(1)
        pos = match.start(1)
        
        # Skip keywords and builtins
        if var_name in ['for', 'if', 'else', 'elif', 'while', 'in', 'return', 
                         'break', 'continue', 'True', 'False', 'None', 'print']:
            continue
        
        # Check context
        context = detect_context(code, pos)
        
        # Check if appropriate
        if is_appropriate_blank_candidate(var_name, context):
            # Get the line
            line_start = code.rfind('\n', 0, pos) + 1
            line_end = code.find('\n', pos)
            if line_end == -1:
                line_end = len(code)
            line = code[line_start:line_end]
            
            # Calculate difficulty and value
            difficulty = calculate_blank_difficulty(var_name, context)
            educational_value = determine_educational_value(var_name, context)
            
            # Determine blank type based on context
            blank_type = "variable_name"
            if context["in_loop_body"]:
                blank_type = "loop_variable"
            
            # Create blank info
            blank_info = {
                "name": f"variable_{len(potential_blanks)+1}",
                "blank_type": blank_type,
                "element": var_name,
                "position": pos,
                "line": line,
                "blanks": {
                    f"blank_{len(potential_blanks)+1}": (var_name, "_____")
                },
                "answers": [var_name],
                "difficulty": difficulty,
                "educational_value": educational_value,
                "concepts": ["variables"],
                "context": context
            }
            
            potential_blanks.append(blank_info)
    
    # Find operators
    operator_pattern = r'([+\-*/]=|[+\-*/%]|==|!=|<=|>=|<|>)'
    for match in re.finditer(operator_pattern, code):
        operator = match.group(1)
        pos = match.start(1)
        
        # Check context
        context = detect_context(code, pos)
        
        # Check if appropriate
        if is_appropriate_blank_candidate(operator, context):
            # Get the line
            line_start = code.rfind('\n', 0, pos) + 1
            line_end = code.find('\n', pos)
            if line_end == -1:
                line_end = len(code)
            line = code[line_start:line_end]
            
            # Calculate difficulty and value
            difficulty = calculate_blank_difficulty(operator, context)
            educational_value = determine_educational_value(operator, context)
            
            # Determine blank type based on operator
            blank_type = "operator"
            if operator in ["==", "!=", "<", ">", "<=", ">="]:
                blank_type = "comparison_operator"
            elif operator in ["+=", "-=", "*=", "/=", "%="]:
                if context["in_loop_body"]:
                    blank_type = "accumulation"
                else:
                    blank_type = "assignment"
            
            # Create blank info
            blank_info = {
                "name": f"operator_{len(potential_blanks)+1}",
                "blank_type": blank_type,
                "element": operator,
                "position": pos,
                "line": line,
                "blanks": {
                    f"blank_{len(potential_blanks)+1}": (operator, "_____")
                },
                "answers": [operator],
                "difficulty": difficulty,
                "educational_value": educational_value,
                "concepts": ["operators"],
                "context": context
            }
            
            # Add specific concepts based on operator type
            if blank_type == "comparison_operator":
                blank_info["concepts"].append("comparisons")
            elif blank_type == "accumulation":
                blank_info["concepts"].append("accumulation patterns")
            
            potential_blanks.append(blank_info)
    
    # Find range parameters
    range_pattern = r'range\((.*?)\)'
    for match in re.finditer(range_pattern, code):
        range_params = match.group(1)
        params_start = match.start(1)
        
        # Split by commas but handle nested function calls
        param_parts = []
        current_part = ""
        paren_level = 0
        
        for char in range_params:
            if char == ',' and paren_level == 0:
                param_parts.append(current_part.strip())
                current_part = ""
            else:
                current_part += char
                if char == '(':
                    paren_level += 1
                elif char == ')':
                    paren_level = max(0, paren_level - 1)
        
        if current_part:
            param_parts.append(current_part.strip())
        
        # Process each parameter
        for i, param in enumerate(param_parts):
            # Find position of this parameter in the code
            param_pos = params_start + range_params.find(param)
            
            # Check context
            context = detect_context(code, param_pos)
            
            # Check if appropriate
            if is_appropriate_blank_candidate(param, context):
                # Get the line
                line_start = code.rfind('\n', 0, param_pos) + 1
                line_end = code.find('\n', param_pos)
                if line_end == -1:
                    line_end = len(code)
                line = code[line_start:line_end]
                
                # Calculate difficulty based on parameter position
                difficulty = 2  # Default to moderate
                if i > 0:
                    difficulty = 3  # Step or end params are harder
                
                # Create blank info
                blank_info = {
                    "name": f"range_param_{len(potential_blanks)+1}",
                    "blank_type": "range_params",
                    "element": param,
                    "position": param_pos,
                    "line": line,
                    "blanks": {
                        f"blank_{len(potential_blanks)+1}": (param, "_____")
                    },
                    "answers": [param],
                    "difficulty": difficulty,
                    "educational_value": 0.7,  # High value for range params
                    "concepts": ["range function", "parameters"],
                    "context": context
                }
                
                potential_blanks.append(blank_info)
    
    # Find list methods
    method_pattern = r'(\w+)\.(append|extend|insert|remove|pop|clear|index|count|sort|reverse)'
    for match in re.finditer(method_pattern, code):
        obj_name = match.group(1)
        method = match.group(2)
        method_pos = match.start(2)
        
        # Check context
        context = detect_context(code, method_pos)
        
        # Check if appropriate
        if is_appropriate_blank_candidate(method, context):
            # Get the line
            line_start = code.rfind('\n', 0, method_pos) + 1
            line_end = code.find('\n', method_pos)
            if line_end == -1:
                line_end = len(code)
            line = code[line_start:line_end]
            
            # Calculate difficulty
            difficulty = calculate_blank_difficulty(method, context)
            
            # Create blank info
            blank_info = {
                "name": f"list_method_{len(potential_blanks)+1}",
                "blank_type": "list_method",
                "element": method,
                "position": method_pos,
                "line": line,
                "blanks": {
                    f"blank_{len(potential_blanks)+1}": (method, "_____")
                },
                "answers": [method],
                "difficulty": difficulty,
                "educational_value": 0.9,  # Very high value for list methods
                "concepts": ["list methods"],
                "context": context
            }
            
            potential_blanks.append(blank_info)
    
    # Sort by educational value (highest first) 
    potential_blanks.sort(key=lambda x: x["educational_value"], reverse=True)
    
    return potential_blanks

def parse_directory(directory_path: str) -> List[Dict[str, Any]]:
    #Parse all Python files in a directory into templates.
    templates = []
    
    # Get all files that end with .txt or .py
    files = [f for f in os.listdir(directory_path) 
             if f.endswith(".txt") or f.endswith(".py")]
    
    # Sort files numerically if they start with numbers
    def get_file_number(filename):
        # Extract the number from the beginning of the filename
        match = re.match(r'^(\d+)', filename)
        if match:
            return int(match.group(1))
        return float('inf')  # Files without numbers come last
    
    # Sort files based on their numbers
    files.sort(key=get_file_number)
    
    for filename in files:
        file_path = os.path.join(directory_path, filename)
        template = parse_python_file(file_path)
        templates.append(template)
    
    return templates

def save_templates(templates: List[Dict[str, Any]], output_file: str):
    #Save templates to a JSON file for later use.
    import json
    with open(output_file, 'w') as f:
        json.dump(templates, f, indent=2)

def calculate_variation_difficulty(selected_blanks: List[Dict[str, Any]]) -> float:
    if not selected_blanks:
        return 1.0  # Default to very easy if no blanks
    
    # Calculate base difficulty from blank types
    base_difficulties = [blank["difficulty"] for blank in selected_blanks]
    avg_difficulty = sum(base_difficulties) / len(base_difficulties)
    
    # Apply logarithmic scaling based on number of blanks
    num_blanks = len(selected_blanks)
    scaling_factor = 1 + math.log(num_blanks, 10) * 0.5  # Gentle logarithmic scaling
    
    # Calculate final score
    final_score = avg_difficulty * scaling_factor
    
    return final_score

def generate_template_variations(templates: List[Dict[str, Any]], 
                             variations_per_difficulty: int = 3) -> List[Dict[str, Any]]:

    enhanced_templates = []
    
    for template in templates:
        enhanced_template = template.copy()
        
        # Get all blank options sorted by educational value
        blank_options = template["blank_options"]
        
        difficulty_variations = {}
        
        # Generate variations for each difficulty level
        for difficulty in [1, 2, 3]:
            level_variations = []
            
            # Define blank counts and difficulty ranges for each level
            if difficulty == 1:  # Easy
                min_blanks, max_blanks = 2, 3
                target_types = ["loop_syntax", "basic_keyword", "variable_name"]
                difficulty_range = (1, 2)
            elif difficulty == 2:  # Medium
                min_blanks, max_blanks = 2, 4
                target_types = ["operator", "assignment", "loop_variable", "range_params"]
                difficulty_range = (2, 3)
            else:  # Hard
                min_blanks, max_blanks = 3, 5
                target_types = ["comparison_operator", "accumulation", "if_condition", "list_method"]
                difficulty_range = (3, 5)
            
            # Filter blanks by difficulty and type
            eligible_blanks = [b for b in blank_options 
                             if b["difficulty"] >= difficulty_range[0] and
                                b["difficulty"] <= difficulty_range[1]]
            
            # If not enough eligible blanks, expand to other types
            if len(eligible_blanks) < min_blanks:
                eligible_blanks = [b for b in blank_options
                                 if b["difficulty"] >= difficulty_range[0] - 0.5]
            
            # Create multiple variations
            for variation_num in range(variations_per_difficulty):
                # Determine number of blanks for this variation
                num_blanks = random.randint(min_blanks, max_blanks)
                
                # Try to create a variation with target types first
                target_blanks = [b for b in eligible_blanks if b["blank_type"] in target_types]
                
                variation_blanks = []
                if target_blanks and len(target_blanks) >= num_blanks // 2:
                    # Include some target blanks
                    selected_target = random.sample(target_blanks, min(len(target_blanks), num_blanks // 2))
                    variation_blanks.extend(selected_target)
                
                # Fill remaining slots with any eligible blanks
                remaining_slots = num_blanks - len(variation_blanks)
                if remaining_slots > 0:
                    # Filter out already selected blanks
                    remaining_eligible = [b for b in eligible_blanks if b not in variation_blanks]
                    if remaining_eligible:
                        additional_blanks = random.sample(remaining_eligible, min(len(remaining_eligible), remaining_slots))
                        variation_blanks.extend(additional_blanks)
                
                # If we still don't have enough, include any blank
                if len(variation_blanks) < num_blanks:
                    remaining_all = [b for b in blank_options if b not in variation_blanks]
                    if remaining_all:
                        more_blanks = random.sample(remaining_all, min(len(remaining_all), num_blanks - len(variation_blanks)))
                        variation_blanks.extend(more_blanks)
                
                # Check if we have a valid variation
                if variation_blanks:
                    # Calculate difficulty
                    variation_difficulty = calculate_variation_difficulty(variation_blanks)
                    
                    # Extract concepts
                    concepts = []
                    for blank in variation_blanks:
                        concepts.extend(blank.get("concepts", []))
                    concepts = list(set(concepts))  # Remove duplicates
                    
                    # Create the variation
                    variation = {
                        "variation_id": f"{difficulty}_{variation_num}",
                        "difficulty": difficulty,
                        "calculated_difficulty": variation_difficulty,
                        "blanks": variation_blanks,
                        "total_blanks": len(variation_blanks),
                        "concepts_tested": concepts
                    }
                    
                    level_variations.append(variation)
            
            # Store variations for this difficulty level
            if level_variations:
                difficulty_variations[difficulty] = level_variations
        
        enhanced_template["difficulty_variations"] = difficulty_variations
        enhanced_templates.append(enhanced_template)
    
    return enhanced_templates

# For testing
if __name__ == "__main__":
    # Test with sample code
    sample_code = """
# Program to calculate the sum of numbers from 1 to 100
total_sum = 0
for number in range(1, 101):
    total_sum += number
print("The sum of numbers from 1 to 100 is:", total_sum)
"""
    
    blanks = identify_potential_blanks(sample_code)
    print(f"Found {len(blanks)} potential blanks:")
    for i, blank in enumerate(blanks):
        print(f"{i+1}. Type: {blank['blank_type']}, Element: '{blank['element']}', " + 
              f"Educational value: {blank['educational_value']:.2f}, " +
              f"Difficulty: {blank['difficulty']}")
    
    templates = [{"title": "Test Template", "complete_code": sample_code, "blank_options": blanks}]
    variations = generate_template_variations(templates)
    
    print("\nTemplate variations:")
    for difficulty, level_variations in variations[0]["difficulty_variations"].items():
        print(f"\nDifficulty level {difficulty} (with {len(level_variations)} variations):")
        for i, variation in enumerate(level_variations):
            print(f"  Variation {i+1}:")
            print(f"  - Calculated difficulty: {variation['calculated_difficulty']:.2f}")
            print(f"  - Total blanks: {variation['total_blanks']}")
            print(f"  - Concepts tested: {variation['concepts_tested']}")
            print("  - Blanks:")
            for blank in variation['blanks']:
                print(f"    * Type: {blank['blank_type']}, Element: '{blank['element']}'")