# helper_functions/difficulty_analyzer.py
import math
from typing import Dict, List, Any

def calculate_blank_difficulty(blank_type: str, context: Dict = None) -> float:
    # Base difficulty scores for different blank types
    difficulty_scores = {
        # Syntax elements (easiest)
        "loop_syntax": 1,        # for, in keywords
        "basic_keyword": 1,      # if, else, while keywords
        
        # Variable-related (moderate)
        "variable_name": 2,      # i, total, count, etc.
        "loop_variable": 2,      # Variables used in loops
        "iterable": 2,            #List/range being iterated
        
        # Operators (moderate)
        "operator": 2,           # +, -, *, /, %
        "assignment": 2,         # =, +=, -=, *=, /=
        "comparison_operator": 3, # ==, !=, <, >, <=, >=
        
        # Function/method related (harder)
        "function_call": 3,      # Function names
        "list_method": 3,        # append, pop, etc.
        "range_params": 3,       # Parameters to range()
        
        # Logic-related (hardest)
        "if_condition": 4,       # Conditional expressions
        "accumulation": 4,       # Accumulation patterns
        "algorithm_logic": 5     # Algorithm-specific logic
    }
    
    # Default to medium difficulty if type not recognized
    base_score = difficulty_scores.get(blank_type, 3)
    
    
    return base_score

def calculate_exercise_difficulty(blanks_metadata: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not blanks_metadata:
        return {
            "score": 1.0,
            "level": "Very Easy",
            "explanation": "No blanks to fill in."
        }
    
    # Calculate difficulty for each blank
    blank_difficulties = []
    for blank in blanks_metadata:
        difficulty = calculate_blank_difficulty(
            blank["type"], 
            blank.get("context", {})
        )
        blank_difficulties.append({
            "blank_id": blank.get("id", "unknown"),
            "type": blank["type"],
            "difficulty": difficulty
        })
    
    # Calculate overall exercise difficulty
    total_difficulty = sum(item["difficulty"] for item in blank_difficulties)
    avg_difficulty = total_difficulty / len(blank_difficulties)
    
    # Apply a scaling factor based on number of blanks
    # More blanks = higher difficulty, but not linearly
    blank_count = len(blank_difficulties)
    scaling_factor = 1 + math.log(blank_count, 10) if blank_count > 1 else 1
    
    final_score = round(avg_difficulty * scaling_factor, 1)
    
    # Determine difficulty level label
    level = "Unknown"
    if final_score < 1.5:
        level = "Very Easy"
    elif final_score < 2.5:
        level = "Easy"
    elif final_score < 3.5:
        level = "Medium"
    elif final_score < 4.5:
        level = "Hard"
    else:
        level = "Very Hard"
    
    # Create explanation of difficulty factors
    explanation = []
    explanation.append(f"Exercise has {blank_count} blank(s) to fill in.")
    
    # Group blanks by type for the explanation
    blank_types = {}
    for item in blank_difficulties:
        blank_type = item["type"]
        if blank_type not in blank_types:
            blank_types[blank_type] = 0
        blank_types[blank_type] += 1
    
    for blank_type, count in blank_types.items():
        explanation.append(f"- {count} {blank_type} blank(s)")
    
    return {
        "score": final_score,
        "level": level,
        "explanation": explanation,
        "blank_details": blank_difficulties
    }

def analyze_exercise(exercise: Dict[str, Any]) -> Dict[str, Any]:

    # Extract or create metadata about blanks
    blanks_metadata = exercise.get("blanks_metadata", [])
    
    # if metadata doesn't exist yet, try to create it from the blanks
    if not blanks_metadata and "blanks" in exercise:
        # to determine blank types based on your existing code
        blanks_metadata = []
        for i, blank in enumerate(exercise["blanks"]):
            blanks_metadata.append({
                "id": f"blank_{i+1}",
                "type": "unknown",  
                "content": blank
            })
    
    # Calculate difficulty
    difficulty_info = calculate_exercise_difficulty(blanks_metadata)
    
    # Add difficulty information to the exercise
    exercise["difficulty_analysis"] = difficulty_info
    
    # Update metadata with calculated difficulty
    if "metadata" in exercise:
        exercise["metadata"]["calculated_difficulty"] = difficulty_info["score"]
        exercise["metadata"]["difficulty_level"] = difficulty_info["level"]
    
    return exercise