#helper_functions/exercise_parser.py
import re
import os
from typing import Dict, List, Any

def parse_python_file(file_path: str) -> Dict[str, Any]:
    # Parse a Python file containing an exercise into a template. The function will analyze the code and identify potential blank spots.
    with open(file_path, 'r') as f:
        code = f.read()
    
    # Create basic template
    template = {
        "title": extract_title(file_path),
        "complete_code": code,
        "blank_options": [],
        "variations": []
    }
    
    # Identify potential blank spots
    blank_options = identify_potential_blanks(code)
    template["blank_options"] = blank_options
    
    return template

def extract_title(file_path: str) -> str:
    # Extract a title from the file name.
    base_name = os.path.basename(file_path)
    name_without_ext = os.path.splitext(base_name)[0]
    # Convert snake_case to Title Case
    title = ' '.join(word.capitalize() for word in name_without_ext.split('_'))
    return f"{title} Exercise"

def identify_potential_blanks(code: str) -> List[Dict[str, Any]]:
    # Analyze code and identify potential places for blanks. Returns a list of blank options.
    blank_options = []
    
    # Look for for loops
    for_loop_matches = re.finditer(r'for\s+(\w+)\s+in\s+(.+?):', code)
    for i, match in enumerate(for_loop_matches):
        full_match = match.group(0)
        var_name = match.group(1)
        iterable = match.group(2)
        
        # Add blank option for loop syntax
        blank_options.append({
            "name": f"syntax_{i+1}",
            "blanks": {
                f"loop_syntax_{i+1}": (f"for {var_name} in", f"_____ {var_name} _____")
            },
            "answers": ["for", "in"],
            "difficulty": 1,
            "concepts": ["loop syntax", "for loops"]
        })
        
        # Add blank option for the variable name
        blank_options.append({
            "name": f"loop_variable_{i+1}",
            "blanks": {
                f"loop_variable_{i+1}": (f"for {var_name}", f"for _____")
            },
            "answers": [var_name],
            "difficulty": 1,
            "concepts": ["variable naming", "loop variables"]
        })
        
        # Add blank option for iterable
        if "range" in iterable:
            range_match = re.search(r'range\((.*?)\)', iterable)
            if range_match:
                range_params = range_match.group(1)
                if ',' in range_params:
                    blank_options.append({
                        "name": f"range_params_{i+1}",
                        "blanks": {
                            f"range_params_{i+1}": (f"range({range_params})", f"range(_____, _____)")
                        },
                        "answers": range_params.split(', '),
                        "difficulty": 2,
                        "concepts": ["range function", "parameters"]
                    })
                else:
                    blank_options.append({
                        "name": f"range_params_{i+1}",
                        "blanks": {
                            f"range_params_{i+1}": (f"range({range_params})", f"range(_____)")
                        },
                        "answers": [range_params],
                        "difficulty": 1,
                        "concepts": ["range function", "parameters"]
                    })
        
        # If iterable is a variable name (not a function call), blank that too
        elif not ('(' in iterable or '[' in iterable):
            blank_options.append({
                "name": f"iterable_{i+1}",
                "blanks": {
                    f"iterable_{i+1}": (f"in {iterable}", f"in _____")
                },
                "answers": [iterable],
                "difficulty": 1,
                "concepts": ["iterable", "loop syntax"]
            })
    
    # Look for if conditions
    if_matches = re.finditer(r'if\s+(.*?):', code)
    for i, match in enumerate(if_matches):
        condition = match.group(1)
        
        # Add blank for the condition
        blank_options.append({
            "name": f"if_condition_{i+1}",
            "blanks": {
                f"if_condition_{i+1}": (f"if {condition}", f"if _____")
            },
            "answers": [condition],
            "difficulty": 2,
            "concepts": ["conditional logic", "boolean expressions"]
        })
        
        # Add blank for comparison operators
        comparison_matches = re.finditer(r'([<>=!]+)', condition)
        for j, comp_match in enumerate(comparison_matches):
            operator = comp_match.group(1)
            if operator in ['==', '!=', '<', '>', '<=', '>=']:
                operator_with_context = condition
                blanked_condition = condition.replace(operator, "_____")
                blank_options.append({
                    "name": f"comparison_operator_{i+1}_{j+1}",
                    "blanks": {
                        f"comparison_operator_{i+1}_{j+1}": (f"if {operator_with_context}", f"if {blanked_condition}")
                    },
                    "answers": [operator],
                    "difficulty": 2,
                    "concepts": ["comparison operators", "conditional logic"]
                })
    
    # Look for list methods (append, extend, etc.)
    list_method_matches = re.finditer(r'(\w+)\.(\w+)\((.*?)\)', code)
    for i, match in enumerate(list_method_matches):
        obj_name = match.group(1)
        method = match.group(2)
        args = match.group(3)
        
        if method in ['append', 'extend', 'insert', 'remove', 'pop', 'clear', 'index', 'count', 'sort', 'reverse']:
            # Add blank for the method name
            blank_options.append({
                "name": f"list_method_{i+1}",
                "blanks": {
                    f"list_method_{i+1}": (f"{obj_name}.{method}", f"{obj_name}._____")
                },
                "answers": [method],
                "difficulty": 2,
                "concepts": ["list methods", "object methods"]
            })
    
    # Look for assignment operations (accumulation patterns)
    acc_matches = re.finditer(r'(\w+)\s*([\+\-\*\/]?=)\s*(.+)', code)
    for i, match in enumerate(acc_matches):
        var_name = match.group(1)
        operator = match.group(2)
        expression = match.group(3)
        
        if operator != "=" and not operator.startswith("="):  # It's an accumulation operator
            blank_options.append({
                "name": f"accumulation_{i+1}",
                "blanks": {
                    f"accumulation_{i+1}": (f"{var_name} {operator}", f"{var_name} _____")
                },
                "answers": [operator],
                "difficulty": 2,
                "concepts": ["operators", "accumulation pattern"]
            })
        else:
            # Simple assignment - blank the right side if it's a simple value
            if re.match(r'^[0-9]+$', expression.strip()):  # It's a number
                blank_options.append({
                    "name": f"assignment_{i+1}",
                    "blanks": {
                        f"assignment_{i+1}": (f"{var_name} = {expression}", f"{var_name} = _____")
                    },
                    "answers": [expression.strip()],
                    "difficulty": 1,
                    "concepts": ["variable assignment", "initialization"]
                })
            elif re.match(r'^".*?"$', expression.strip()) or re.match(r"^'.*?'$", expression.strip()):  # It's a string
                blank_options.append({
                    "name": f"assignment_{i+1}",
                    "blanks": {
                        f"assignment_{i+1}": (f"{var_name} = {expression}", f"{var_name} = _____")
                    },
                    "answers": [expression.strip()],
                    "difficulty": 1,
                    "concepts": ["variable assignment", "string literals"]
                })
            elif expression.strip() in ["[]", "{}", "()"]:  # Empty container
                blank_options.append({
                    "name": f"empty_container_{i+1}",
                    "blanks": {
                        f"empty_container_{i+1}": (f"{var_name} = {expression}", f"{var_name} = _____")
                    },
                    "answers": [expression.strip()],
                    "difficulty": 1,
                    "concepts": ["empty containers", "initialization"]
                })
    
    # Look for print statements
    print_matches = re.finditer(r'print\((.*?)\)', code)
    for i, match in enumerate(print_matches):
        print_arg = match.group(1)
        
        # Look for variables within the print argument
        var_in_print = re.finditer(r'(?<![\'"])(\b\w+\b)(?![\'"])', print_arg)
        var_blanks_added = False
        
        for j, var_match in enumerate(var_in_print):
            var_name = var_match.group(1)
            # Skip common words that aren't likely to be variables
            if var_name in ['print', 'if', 'else', 'for', 'while', 'in', 'and', 'or', 'not', 'True', 'False', 'None']:
                continue
                
            # Create a blank for just this variable in the print statement
            original_arg = print_arg
            blanked_arg = print_arg.replace(var_name, "_____")
            
            blank_options.append({
                "name": f"print_var_{i+1}_{j+1}",
                "blanks": {
                    f"print_var_{i+1}_{j+1}": (f"print({original_arg})", f"print({blanked_arg})")
                },
                "answers": [var_name],
                "difficulty": 2,
                "concepts": ["variables", "print statements"]
            })
            var_blanks_added = True
        
        # If we couldn't find variables, fall back to the whole print statement
        if not var_blanks_added:
            blank_options.append({
                "name": f"print_stmt_{i+1}",
                "blanks": {
                    f"print_stmt_{i+1}": (f"print({print_arg})", f"_____")
                },
                "answers": [f"print({print_arg})"],
                "difficulty": 1,
                "concepts": ["print function", "output"]
            })  
            # Just the argument as blank
            if print_arg:  # Non-empty print
                blank_options.append({
                    "name": f"print_arg_{i+1}",
                    "blanks": {
                        f"print_arg_{i+1}": (f"print({print_arg})", f"print(_____)")
                    },
                    "answers": [print_arg],
                    "difficulty": 2,
                    "concepts": ["function arguments", "print function"]
                })
        
        # Look for arithmetic operations
        arith_matches = re.finditer(r'([^=<>!])([\+\-\*\/\%])([^=])', code)
        for i, match in enumerate(arith_matches):
            left = match.group(1)
            operator = match.group(2)
            right = match.group(3)
            
            full_expr = f"{left}{operator}{right}"
            blank_expr = f"{left}_____"
            
            blank_options.append({
                "name": f"arithmetic_{i+1}",
                "blanks": {
                    f"arithmetic_{i+1}": (full_expr, blank_expr)
                },
                "answers": [operator],
                "difficulty": 1,
                "concepts": ["arithmetic operators", "expressions"]
            })
        
        return blank_options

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
    # Save templates to a JSON file for later use.
    import json
    with open(output_file, 'w') as f:
        json.dump(templates, f, indent=2)