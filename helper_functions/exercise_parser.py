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
    
    # Look for print statements
    print_matches = re.finditer(r'print\((.*?)\)', code)
    for i, match in enumerate(print_matches):
        print_arg = match.group(1)
        blank_options.append({
            "name": f"print_stmt_{i+1}",
            "blanks": {
                f"print_stmt_{i+1}": (f"print({print_arg})", f"_____")
            },
            "answers": [f"print({print_arg})"],
            "difficulty": 1,
            "concepts": ["print function", "output"]
        })
    
    # Look for initialization in loops (like total = 0)
    init_matches = re.finditer(r'(\w+)\s*=\s*([0-9]+)', code)
    for i, match in enumerate(init_matches):
        var_name = match.group(1)
        init_value = match.group(2)
        
        # Check if this looks like an accumulator initialization
        if var_name in ['sum', 'total', 'result', 'accumulator', 'product', 'count']:
            blank_options.append({
                "name": f"initialization_{i+1}",
                "blanks": {
                    f"initialization_{i+1}": (f"{var_name} = {init_value}", f"{var_name} = _____")
                },
                "answers": [init_value],
                "difficulty": 1,
                "concepts": ["variable initialization", "accumulation pattern"]
            })
    
    return blank_options

def parse_directory(directory_path: str) -> List[Dict[str, Any]]:
    # Parse all Python files in a directory into templates.
    templates = []
    
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt") or filename.endswith(".py"):
            file_path = os.path.join(directory_path, filename)
            template = parse_python_file(file_path)
            templates.append(template)
    
    return templates

def save_templates(templates: List[Dict[str, Any]], output_file: str):
    # Save templates to a JSON file for later use.
    import json
    with open(output_file, 'w') as f:
        json.dump(templates, f, indent=2)