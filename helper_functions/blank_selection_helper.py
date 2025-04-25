# helper_functions/improved_blank_helper.py
import random
from typing import List, Dict, Any, Tuple
from helper_functions.blank_identifier import identify_potential_blanks, generate_blanks_metadata

def select_blanks_from_code(code: str, num_blanks: int = 3, 
                          difficulty_level: int = 2) -> Dict[str, Any]:
    """
    Select appropriate blanks from complete code based on difficulty level
    with improved distribution throughout the code
    
    Args:
        code: Complete code to convert to an exercise
        num_blanks: Maximum number of blanks to create
        difficulty_level: Desired difficulty (1=easy, 2=medium, 3=hard)
        
    Returns:
        Dictionary with code_template, blanks, and blanks_metadata
    """
    # Identify all potential blanks with their context
    potential_blanks = identify_potential_blanks(code)
    
    if not potential_blanks:
        return {
            "code_template": code,
            "blanks": [],
            "blanks_metadata": []
        }
    
    # Group blanks by location (initialization, loop body, etc.)
    init_blanks = [b for b in potential_blanks if b.get("indentation_level", 0) == 0]
    loop_body_blanks = [b for b in potential_blanks if b.get("in_loop_body", False)]
    condition_blanks = [b for b in potential_blanks if b.get("in_condition", False)]
    
    # Group blanks by type (for type-based selection)
    blanks_by_type = {}
    for blank in potential_blanks:
        blank_type = blank["blank_type"]
        if blank_type not in blanks_by_type:
            blanks_by_type[blank_type] = []
        blanks_by_type[blank_type].append(blank)
    
    # Define difficulty-specific types
    easy_types = ["loop_syntax", "basic_keyword", "variable_name"]
    medium_types = ["operator", "assignment", "list_method", "loop_variable"]
    hard_types = ["comparison_operator", "if_condition", "algorithm_logic", 
                 "accumulation", "range_params"]
    
    # Select blanks based on difficulty level with distribution across code sections
    selected_blanks = []
    
    # For easy difficulty, focus on fundamentals while still including some variety
    if difficulty_level == 1:
        # Try to get at least one blank from each relevant type
        for blank_type in easy_types:
            if blank_type in blanks_by_type and blanks_by_type[blank_type]:
                selected_blanks.append(random.choice(blanks_by_type[blank_type]))
                if len(selected_blanks) >= num_blanks:
                    break
        
        # If we need more blanks, add some from init section
        if len(selected_blanks) < num_blanks and init_blanks:
            # Filter out any we've already selected
            remaining_init = [b for b in init_blanks if b not in selected_blanks]
            selected_blanks.extend(remaining_init[:num_blanks - len(selected_blanks)])
    
    # For medium difficulty, include a mix of types and sections
    elif difficulty_level == 2:
        # First, try to get important loop body elements
        if loop_body_blanks:
            # Prioritize operators and assignments in loop bodies
            loop_ops = [b for b in loop_body_blanks 
                      if b["blank_type"] in ["operator", "assignment", "accumulation"]]
            if loop_ops:
                selected_blanks.append(random.choice(loop_ops))
        
        # Add one initialization variable if available
        init_vars = [b for b in init_blanks if b["blank_type"] == "variable_name"]
        if init_vars and len(selected_blanks) < num_blanks:
            selected_blanks.append(random.choice(init_vars))
        
        # Add one loop syntax element if available
        loop_syntax = [b for b in potential_blanks if b["blank_type"] == "loop_syntax"]
        if loop_syntax and len(selected_blanks) < num_blanks:
            selected_blanks.append(random.choice(loop_syntax))
        
        # Fill remaining slots with medium difficulty types
        remaining_slots = num_blanks - len(selected_blanks)
        if remaining_slots > 0:
            medium_candidates = []
            for blank_type in medium_types:
                if blank_type in blanks_by_type:
                    # Filter out any we've already selected
                    remaining = [b for b in blanks_by_type[blank_type] if b not in selected_blanks]
                    medium_candidates.extend(remaining)
            
            # Shuffle and take what we need
            if medium_candidates:
                random.shuffle(medium_candidates)
                selected_blanks.extend(medium_candidates[:remaining_slots])
    
    # For hard difficulty, focus on complex elements distributed across the code
    else:  # difficulty_level == 3
        # Prioritize comparison operators and conditions
        if condition_blanks:
            comp_ops = [b for b in condition_blanks 
                       if b["blank_type"] in ["comparison_operator", "if_condition"]]
            if comp_ops and len(selected_blanks) < num_blanks:
                selected_blanks.append(random.choice(comp_ops))
        
        # Prioritize loop accumulation operations
        accum_ops = [b for b in loop_body_blanks if b["blank_type"] == "accumulation"]
        if accum_ops and len(selected_blanks) < num_blanks:
            selected_blanks.append(random.choice(accum_ops))
        
        # Prioritize list methods
        list_methods = [b for b in potential_blanks if b["blank_type"] == "list_method"]
        if list_methods and len(selected_blanks) < num_blanks:
            selected_blanks.append(random.choice(list_methods))
        
        # Fill remaining slots with hard difficulty types
        remaining_slots = num_blanks - len(selected_blanks)
        if remaining_slots > 0:
            hard_candidates = []
            for blank_type in hard_types:
                if blank_type in blanks_by_type:
                    # Filter out any we've already selected
                    remaining = [b for b in blanks_by_type[blank_type] if b not in selected_blanks]
                    hard_candidates.extend(remaining)
            
            # If we don't have enough hard types, add some medium ones
            if len(hard_candidates) < remaining_slots:
                for blank_type in medium_types:
                    if blank_type in blanks_by_type:
                        # Filter out any we've already selected
                        remaining = [b for b in blanks_by_type[blank_type] if b not in selected_blanks]
                        hard_candidates.extend(remaining)
            
            # Shuffle and take what we need
            if hard_candidates:
                random.shuffle(hard_candidates)
                selected_blanks.extend(hard_candidates[:remaining_slots])
    
    # If we still don't have enough blanks, use any available
    if len(selected_blanks) < num_blanks:
        remaining = [b for b in potential_blanks if b not in selected_blanks]
        selected_blanks.extend(remaining[:num_blanks - len(selected_blanks)])
    
    # If we have more blanks than needed, keep the most diverse set
    if len(selected_blanks) > num_blanks:
        # Group by blank type
        by_type = {}
        for blank in selected_blanks:
            blank_type = blank["blank_type"]
            if blank_type not in by_type:
                by_type[blank_type] = []
            by_type[blank_type].append(blank)
        
        # Try to keep one of each type for diversity
        final_selection = []
        for blank_type in by_type:
            if len(final_selection) < num_blanks:
                final_selection.append(by_type[blank_type][0])
        
        # If we still need more, add randomly from remaining
        if len(final_selection) < num_blanks:
            remaining = [b for b in selected_blanks if b not in final_selection]
            random.shuffle(remaining)
            final_selection.extend(remaining[:num_blanks - len(final_selection)])
        
        selected_blanks = final_selection
    
    # Sort by position so we create blanks in the right order
    selected_blanks.sort(key=lambda x: x["position"])
    
    # Create template by replacing selected elements with blanks
    code_template = code
    blanks = []
    positions_adjustment = 0  # To adjust positions as we modify the string
    
    for blank in selected_blanks:
        element = blank["element"]
        position = blank["position"] - positions_adjustment
        
        # Find the element at this position
        start = code_template.find(element, max(0, position - 10), min(len(code_template), position + 10))
        if start < 0:  # Try a wider search if needed
            start = code_template.find(element, max(0, position - 30), min(len(code_template), position + 30))
        
        if start >= 0:
            end = start + len(element)
            
            # Replace with blank
            code_template = code_template[:start] + "_____" + code_template[end:]
            
            # Adjust positions for subsequent replacements
            positions_adjustment += len(element) - 5  # 5 is the length of "_____"
            
            # Add to blanks list
            blanks.append(element)
    
    # Generate metadata for the blanks
    blanks_metadata = generate_blanks_metadata(blanks, code_template, code)
    
    return {
        "code_template": code_template,
        "blanks": blanks,
        "blanks_metadata": blanks_metadata
    }

def convert_to_fill_blanks_exercise(code: str, title: str = "Fill in the Blanks", 
                                  difficulty: int = 2, num_blanks: int = 3) -> Dict[str, Any]:
    """
    Convert complete code to a fill-in-the-blanks exercise with improved blank selection
    
    Args:
        code: Complete code to convert
        title: Exercise title
        difficulty: Desired difficulty level (1-3)
        num_blanks: Number of blanks to include
        
    Returns:
        Complete exercise dictionary
    """
    # Select blanks with improved distribution
    selection = select_blanks_from_code(code, num_blanks, difficulty)
    
    # Create exercise
    concepts = extract_concepts_from_blanks(selection["blanks_metadata"])
    
    exercise = {
        "title": title,
        "pattern": "fill_blanks",
        "blank_style": f"{len(selection['blanks'])}_blanks",
        "code_template": selection["code_template"],
        "blanks": selection["blanks"],
        "blanks_metadata": selection["blanks_metadata"],
        "metadata": {
            "difficulty": difficulty,
            "concepts_tested": concepts,
            "estimated_time": 30 * difficulty,
            "prerequisites": ["basic python syntax"]
        }
    }
    
    return exercise

def extract_concepts_from_blanks(blanks_metadata: List[Dict[str, Any]]) -> List[str]:
    """Extract programming concepts tested by a set of blanks"""
    concepts = set()
    
    for blank in blanks_metadata:
        blank_type = blank["type"]
        
        if blank_type in ["loop_syntax"]:
            concepts.add("loops")
        elif blank_type in ["basic_keyword"]:
            if blank["content"] in ["if", "else", "elif"]:
                concepts.add("conditionals")
            else:
                concepts.add("control flow")
        elif blank_type in ["variable_name", "loop_variable"]:
            concepts.add("variables")
        elif blank_type in ["operator", "assignment"]:
            concepts.add("operators")
        elif blank_type in ["comparison_operator"]:
            concepts.add("comparisons")
        elif blank_type in ["if_condition"]:
            concepts.add("conditional logic")
        elif blank_type in ["list_method"]:
            concepts.add("list operations")
        elif blank_type in ["range_params"]:
            concepts.add("ranges")
        elif blank_type in ["accumulation"]:
            concepts.add("accumulation patterns")
        elif blank_type in ["algorithm_logic"]:
            concepts.add("algorithmic thinking")
    
    return list(concepts) if concepts else ["python basics"]