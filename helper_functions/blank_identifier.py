# helper_functions/improved_blank_identifier.py
import re
from typing import Dict, List, Any, Tuple

class CodeContext:
    """Analyzes the context of a specific code element"""
    
    def __init__(self, full_code: str):
        self.full_code = full_code
        self.in_string_literal = False
        self.in_comment = False
        self.in_print_argument = False
        self.is_output_string = False
        self.in_loop_body = False
        self.in_condition = False
        self.indentation_level = 0
    
    def analyze(self, element: str, position: int) -> Dict[str, Any]:
        """Analyze the context of a code element at the given position"""
        # Get the line containing this element
        line_start = self.full_code.rfind('\n', 0, position) + 1
        line_end = self.full_code.find('\n', position)
        if line_end == -1:
            line_end = len(self.full_code)
        
        line = self.full_code[line_start:line_end]
        
        # Check indentation level (to identify if inside loop/condition body)
        leading_spaces = len(line) - len(line.lstrip())
        self.indentation_level = leading_spaces
        
        # Find previous line for context
        prev_line_end = line_start - 1
        prev_line_start = self.full_code.rfind('\n', 0, prev_line_end) + 1
        if prev_line_start < prev_line_end:
            prev_line = self.full_code[prev_line_start:prev_line_end]
            # Check if we're in a loop body
            if re.search(r'for\s+.*\s+in\s+.*:', prev_line) or re.search(r'while\s+.*:', prev_line):
                self.in_loop_body = leading_spaces > 0
            # Check if we're in a condition body
            if re.search(r'if\s+.*:', prev_line) or re.search(r'else\s*:', prev_line) or re.search(r'elif\s+.*:', prev_line):
                self.in_condition = leading_spaces > 0
        
        # Check if in a string literal
        in_string = is_within_string(self.full_code, position)
        
        # Check if in a comment
        in_comment = '#' in line[:position - line_start]
        
        # Check if in a print statement
        in_print = False
        is_output_string = False
        
        print_match = re.search(r'print\s*\(', line[:position - line_start])
        if print_match:
            in_print = True
            # Check if this is a string literal inside a print
            if in_string and re.match(r'["\'].*["\']', element):
                is_output_string = True
        
        return {
            "line": line,
            "in_string": in_string,
            "in_comment": in_comment,
            "in_print": in_print,
            "is_output_string": is_output_string,
            "in_loop_body": self.in_loop_body,
            "in_condition": self.in_condition,
            "indentation_level": self.indentation_level
        }

def is_within_string(code: str, position: int) -> bool:
    """Check if a position in code is within a string literal"""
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

def is_appropriate_blank_candidate(element: str, context: Dict[str, Any]) -> bool:
    """
    Determine if an element is appropriate to use as a blank in an exercise
    
    Args:
        element: The code element being considered
        context: Dictionary with context information
        
    Returns:
        True if this would make a good blank, False otherwise
    """
    # Skip string literals inside print statements (output messages)
    if context["is_output_string"]:
        return False
    
    # Skip comments
    if context["in_comment"]:
        return False
    
    # Skip most string literals, except for F-strings which can have meaningful parts
    if context["in_string"] and not ('{' in element and '}' in element):
        return False
    
    # Simple heuristics for common non-educational elements
    if element in [".", ",", ":", ";", "(", ")", "[", "]", "{", "}"]:
        return False
    
    return True

def determine_blank_type(element: str, context: Dict[str, Any]) -> str:
    """
    Determine the type of a potential blank for difficulty calculation
    
    Args:
        element: The code element being considered
        context: Dictionary with context information
        
    Returns:
        String representing the blank type
    """
    # First check for keywords
    if element in ["for", "in", "while"]:
        return "loop_syntax"
    
    if element in ["if", "else", "elif", "break", "continue", "return"]:
        return "basic_keyword"
    
    # Operators
    if element in ["+", "-", "*", "/", "%"]:
        # If inside a loop body, prioritize these operations
        if context.get("in_loop_body", False):
            return "algorithm_logic"
        return "operator"
    
    if element in ["+=", "-=", "*=", "/=", "%="]:
        # If inside a loop body, prioritize these operations
        if context.get("in_loop_body", False):
            return "accumulation"
        return "assignment"
    
    if element in ["==", "!=", "<", ">", "<=", ">=", "is", "is not"]:
        if context.get("in_condition", False):
            return "if_condition"
        return "comparison_operator"
    
    # Boolean operators
    if element in ["and", "or", "not"]:
        return "if_condition"
    
    # Check for list methods - highly educational
    if element in ["append", "extend", "insert", "remove", "pop", "clear", "index", "count", "sort", "reverse"]:
        return "list_method"
    
    # Check for range parameters (numbers)
    if element.isdigit():
        return "range_params"
    
    # Check for common patterns
    if "=" in element and not element in ["==", "!=", "<=", ">="]:
        return "assignment"
    
    if any(op in element for op in ["==", "!=", "<", ">", "<=", ">="]):
        return "if_condition"
    
    # Default - assume it's a variable name
    # Differentiate between variables in loop bodies vs. elsewhere
    if context.get("in_loop_body", False):
        return "loop_variable"
    elif context.get("in_condition", False):
        return "condition_variable"
    return "variable_name"

def identify_potential_blanks(code: str) -> List[Dict[str, Any]]:
    """
    Identify potential blank candidates in code with context awareness
    
    Args:
        code: Complete Python code to analyze
        
    Returns:
        List of dictionaries with information about potential blanks
    """
    # Create context analyzer
    context_analyzer = CodeContext(code)
    
    # List to store potential blanks
    potential_blanks = []
    
    # Find significant code elements using regex patterns
    patterns = [
        # Keywords
        (r'\b(for|in|if|else|elif|while|break|continue|return)\b', "keyword"),
        # Variables (simplified)
        (r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b', "variable"),
        # Operators
        (r'(\+=|-=|\*=|/=|==|!=|<=|>=|<|>|\+|-|\*|/|%|=)', "operator"),
        # String literals - just for matching, we'll filter inappropriate ones
        (r'("[^"\\]*(?:\\.[^"\\]*)*"|\'[^\'\\]*(?:\\.[^\'\\]*)*\')', "string"),
        # Numbers
        (r'\b(\d+)\b', "number"),
        # Methods (function calls)
        (r'\.([a-zA-Z_][a-zA-Z0-9_]*)\b(?=\s*\()', "method")
    ]
    
    for pattern, element_type in patterns:
        for match in re.finditer(pattern, code):
            element = match.group(1)
            position = match.start(1)
            
            # Skip Python keywords that aren't considered educational as blanks
            if element in ['True', 'False', 'None']:
                continue
                
            # Analyze context
            element_context = context_analyzer.analyze(element, position)
            
            # Check if appropriate
            if is_appropriate_blank_candidate(element, element_context):
                # Determine specific blank type
                blank_type = determine_blank_type(element, element_context)
                
                # Create blank info
                blank_info = {
                    "element": element,
                    "position": position,
                    "line": element_context["line"],
                    "blank_type": blank_type,
                    "context": element_context,
                    "indentation_level": element_context["indentation_level"],
                    "in_loop_body": element_context["in_loop_body"],
                    "in_condition": element_context["in_condition"]
                }
                
                potential_blanks.append(blank_info)
    
    # Add special handling for method calls (e.g., append, pop)
    # This requires a separate regex to match the full method call
    method_pattern = r'(\w+)\.(\w+)\s*\('
    for match in re.finditer(method_pattern, code):
        obj_name = match.group(1)
        method_name = match.group(2)
        position = match.start(2)
        
        # Check if it's a list method - these are important for learning
        if method_name in ["append", "extend", "insert", "remove", "pop", "clear", "index", "count", "sort", "reverse"]:
            # Analyze context
            element_context = context_analyzer.analyze(method_name, position)
            
            # Create blank info for the method
            blank_info = {
                "element": method_name,
                "position": position,
                "line": element_context["line"],
                "blank_type": "list_method",
                "context": element_context,
                "indentation_level": element_context["indentation_level"],
                "in_loop_body": element_context["in_loop_body"]
            }
            
            potential_blanks.append(blank_info)
    
    # Add special handling for comparison expressions in conditionals
    conditional_pattern = r'if\s+(.*?):'
    for match in re.finditer(conditional_pattern, code):
        condition = match.group(1)
        condition_start = match.start(1)
        
        # Check for comparison operators
        for op_match in re.finditer(r'(==|!=|<=|>=|<|>)', condition):
            operator = op_match.group(1)
            position = condition_start + op_match.start(1)
            
            # Analyze context
            element_context = context_analyzer.analyze(operator, position)
            
            # Create blank info for the comparison operator
            blank_info = {
                "element": operator,
                "position": position,
                "line": element_context["line"],
                "blank_type": "comparison_operator",
                "context": element_context,
                "indentation_level": element_context["indentation_level"],
                "in_condition": True
            }
            
            potential_blanks.append(blank_info)
    
    # Remove duplicates (same element at same position)
    unique_blanks = []
    seen_positions = set()
    
    for blank in potential_blanks:
        position = blank["position"]
        element = blank["element"]
        key = (position, element)
        
        if key not in seen_positions:
            seen_positions.add(key)
            unique_blanks.append(blank)
    
    # Sort by position in code for consistency
    return sorted(unique_blanks, key=lambda x: x["position"])

def generate_blanks_metadata(blanks: List[str], code_template: str, original_code: str = None) -> List[Dict[str, Any]]:
    """
    Generate enhanced blanks metadata for difficulty analysis
    
    Args:
        blanks: List of blank values
        code_template: The code template with blanks
        original_code: Original code before blanks (optional)
        
    Returns:
        List of dictionaries with metadata about each blank
    """
    blanks_metadata = []
    
    # If we have original code, use it for better analysis
    if original_code:
        all_potential_blanks = identify_potential_blanks(original_code)
        
        # Match the blanks to the potential blanks we identified
        for i, blank_value in enumerate(blanks):
            matching_blanks = [b for b in all_potential_blanks if b["element"] == blank_value]
            
            if matching_blanks:
                # Use the first match (could be improved to find the correct instance)
                match = matching_blanks[0]
                blanks_metadata.append({
                    "id": f"blank_{i+1}",
                    "type": match["blank_type"],
                    "content": blank_value,
                    "context": {
                        "line": match["line"],
                        "in_loop_body": match.get("in_loop_body", False),
                        "in_condition": match.get("in_condition", False),
                        "indentation_level": match.get("indentation_level", 0)
                    }
                })
            else:
                # Fallback if we couldn't find a match
                blanks_metadata.append({
                    "id": f"blank_{i+1}",
                    "type": "unknown",
                    "content": blank_value
                })
    else:
        # Without original code, use simplified analysis
        for i, blank in enumerate(blanks):
            context_dict = {"line": ""}  # Minimal context
            blank_type = determine_blank_type(blank, context_dict)
            
            blanks_metadata.append({
                "id": f"blank_{i+1}",
                "type": blank_type,
                "content": blank
            })
    
    return blanks_metadata