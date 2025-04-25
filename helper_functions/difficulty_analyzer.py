# helper_functions/difficulty_analyzer.py
import math
from typing import Dict, List, Any

def calculate_blank_difficulty(blank_type: str, context: Dict = None) -> float:
    """
    Calculate difficulty score for a specific blank type with improved context awareness.
    
    Args:
        blank_type: Type of blank element
        context: Additional context information
        
    Returns:
        Difficulty score (1-5 scale)
    """
    # Enhanced blank type difficulty scores
    difficulty_scores = {
        # Syntax elements (easiest)
        "loop_syntax": 1,        # for, in keywords
        "basic_keyword": 1,      # if, else, while keywords
        "keyword": 1,            # General keywords
        
        # Variable-related (easy to moderate)
        "variable_name": 1.5,    # Variables in initialization
        "variable": 1.5,         # General variables
        "loop_variable": 2,      # Variables used in loops
        "iterable": 2,           # List/range being iterated
        
        # Operators (moderate)
        "operator": 2,           # +, -, *, /, %
        "assignment": 2,         # =, +=, -=, *=, /=
        "comparison_operator": 3, # ==, !=, <, >, <=, >=
        
        # Function/method related (harder)
        "function_call": 3,      # Function names
        "list_method": 3,        # append, pop, etc.
        "range_params": 2.5,     # Parameters to range()
        
        # Logic-related (hardest)
        "if_condition": 3.5,     # Conditional expressions
        "accumulation": 3.5,     # Accumulation patterns
        "algorithm_logic": 4,    # Algorithm-specific logic
        "condition": 3.5,        # General conditions
        "nested_expression": 4   # Nested expressions
    }
    
    # Default to medium difficulty if type not recognized
    base_score = difficulty_scores.get(blank_type, 2.5)
    
    # Apply context adjustments if available
    if context:
        # Elements in loop bodies are more complex
        if context.get("in_loop_body", False):
            base_score += 0.5
            
        # Elements in conditions are more complex
        if context.get("in_condition", False):
            base_score += 0.5
            
        # Elements at deeper indentation are more complex
        indentation = context.get("indentation_level", 0)
        if indentation > 0:
            base_score += 0.2 * min(indentation, 3)  # Cap at 3 levels
    
    return base_score

def calculate_exercise_difficulty(blanks_metadata: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate difficulty for an exercise based on blanks metadata.
    
    Args:
        blanks_metadata: List of metadata about blanks
        
    Returns:
        Dictionary with difficulty information
    """
    if not blanks_metadata:
        return {
            "score": 1.0,
            "level": "Very Easy"
        }
    
    # Calculate difficulty for each blank
    blank_difficulties = []
    for blank in blanks_metadata:
        difficulty = calculate_blank_difficulty(
            blank["type"], 
            blank.get("context", {})
        )
        blank_difficulties.append(difficulty)
    
    # Calculate overall exercise difficulty
    total_difficulty = sum(blank_difficulties)
    avg_difficulty = total_difficulty / len(blank_difficulties)
    
    # Apply scaling based on number of blanks
    blank_count = len(blank_difficulties)
    
    # Use a more gentle scaling factor to better match metadata difficulty
    if blank_count <= 2:
        scaling_factor = 1.0
    elif blank_count <= 4:
        scaling_factor = 1.1
    else:
        scaling_factor = 1.2
    
    final_score = round(avg_difficulty * scaling_factor, 1)
    
    # Map final score to difficulty level that better aligns with metadata
    level = "Unknown"
    if final_score < 1.5:
        level = "Very Easy"
    elif final_score < 2.2:
        level = "Easy"
    elif final_score < 3.0:
        level = "Medium"
    elif final_score < 3.8:
        level = "Hard"
    else:
        level = "Very Hard"
    
    # Map to 1-3 scale for metadata compatibility
    metadata_difficulty = 1  # Easy
    if level in ["Medium"]:
        metadata_difficulty = 2  # Medium
    elif level in ["Hard", "Very Hard"]:
        metadata_difficulty = 3  # Hard
    
    return {
        "score": final_score,
        "level": level,
        "metadata_difficulty": metadata_difficulty
    }

def analyze_exercise(exercise: Dict[str, Any]) -> Dict[str, Any]:
    """
    Analyze exercise difficulty based on blanks metadata.
    
    Args:
        exercise: Complete exercise dictionary
        
    Returns:
        Exercise with added difficulty analysis
    """
    # Extract or create metadata about blanks
    blanks_metadata = exercise.get("blanks_metadata", [])
    
    # if metadata doesn't exist yet, try to create it from the blanks
    if not blanks_metadata and "blanks" in exercise:
        blanks_metadata = []
        for i, blank in enumerate(exercise["blanks"]):
            blank_type = "unknown"
            
            # Try to determine blank type from the code
            if blank in ["for", "in", "while"]:
                blank_type = "loop_syntax"
            elif blank in ["if", "else", "elif", "break", "continue", "return"]:
                blank_type = "basic_keyword"
            elif blank in ["+", "-", "*", "/", "%"]:
                blank_type = "operator"
            elif blank in ["+=", "-=", "*=", "/=", "%="]:
                blank_type = "assignment"
            elif blank in ["==", "!=", "<", ">", "<=", ">=", "is", "is not"]:
                blank_type = "comparison_operator"
            elif blank.isdigit():
                blank_type = "range_params"
            else:
                blank_type = "variable_name"
            
            blanks_metadata.append({
                "id": f"blank_{i+1}",
                "type": blank_type,
                "content": blank
            })
    
    # Calculate difficulty
    difficulty_info = calculate_exercise_difficulty(blanks_metadata)
    
    # Add difficulty information to the exercise
    exercise["difficulty_analysis"] = difficulty_info
    
    # Update metadata with calculated difficulty if it's not already set
    # This ensures we don't override the explicit difficulty from the template
    if "metadata" in exercise and "difficulty" in exercise["metadata"]:
        # Store calculated difficulty but don't override the template's difficulty
        exercise["metadata"]["calculated_difficulty"] = difficulty_info["score"]
        exercise["metadata"]["difficulty_level"] = difficulty_info["level"]
    
    return exercise