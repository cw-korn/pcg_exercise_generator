# helper_functions/variation_template_generator.py
import random
import json
import re
from typing import Dict, List, Any, Optional
from helper_functions.exercise_parser import generate_template_variations

class VariationTemplateGenerator:

    
    def __init__(self):
        self.templates = {}
        self.difficulty_levels = {
            1: "Easy",
            2: "Medium",
            3: "Hard"
        }
    
    def add_template(self, pattern_type: str, template_def: Dict[str, Any]):
        # Add a template definition to the generator
        self.templates[pattern_type] = template_def
    
    def generate_from_template(self, pattern_type: str, difficulty: int = None) -> Dict[str, Any]:
        # Generate an exercise from a template with improved blank selection
        if pattern_type not in self.templates:
            raise ValueError(f"Unknown pattern type: {pattern_type}")
        
        template = self.templates[pattern_type]
        
        # If no difficulty specified, choose a random one
        if difficulty is None:
            # Try to use a consistent difficulty based on pattern number
            pattern_num = -1
            if isinstance(pattern_type, str) and pattern_type.isdigit():
                pattern_num = int(pattern_type)
            elif isinstance(pattern_type, str) and '_' in pattern_type:
                parts = pattern_type.split('_')
                if len(parts) > 0 and parts[0].isdigit():
                    pattern_num = int(parts[0])
            
            if pattern_num > 0:
                # Use pattern number to determine difficulty
                difficulty = (pattern_num % 3) + 1  # 1, 2, or 3
            else:
                # Random difficulty
                difficulty = random.choice([1, 2, 3])
        
        # Ensure difficulty is valid
        if difficulty not in self.difficulty_levels:
            difficulty = random.choice([1, 2, 3])
        
        # Check if we have variations for this difficulty
        if "difficulty_variations" in template and difficulty in template["difficulty_variations"]:
            # Get all variations for this difficulty
            variations = template["difficulty_variations"][difficulty]
            
            # Choose a random variation
            if variations:
                variation = random.choice(variations)
                
                # Create code template by applying blanks
                code_with_blanks, blanks = self._apply_blanks_to_code(
                    template["complete_code"],
                    variation["blanks"]
                )
                
                # Generate blanks metadata
                blanks_metadata = []
                for i, blank_info in enumerate(variation["blanks"]):
                    blanks_metadata.append({
                        "id": f"blank_{i+1}",
                        "type": blank_info["blank_type"],
                        "content": blank_info["element"],
                        "context": blank_info.get("context", {})
                    })
                
                # Create the exercise
                exercise = {
                    "title": f"{template['title']} ({self.difficulty_levels[difficulty]})",
                    "pattern": pattern_type,
                    "variation_id": variation.get("variation_id", "unknown"),
                    "blank_style": f"{len(blanks)}_blanks",
                    "code_template": code_with_blanks,
                    "blanks": blanks,
                    "blanks_metadata": blanks_metadata,
                    "metadata": {
                        "difficulty": difficulty,
                        "calculated_difficulty": variation.get("calculated_difficulty", 0),
                        "concepts_tested": variation["concepts_tested"],
                        "estimated_time": 30 * difficulty,
                        "prerequisites": ["basic python syntax"]
                    }
                }
                
                return exercise
        
        # If we don't have variations or the requested difficulty,
        # generate variations on-the-fly
        if "blank_options" in template and template["blank_options"]:
            # Generate variations
            templates_with_variations = generate_template_variations([template])
            if templates_with_variations:
                enhanced_template = templates_with_variations[0]
                
                # Update our template with variations for future use
                self.templates[pattern_type] = enhanced_template
                
                # Try again with the enhanced template
                return self.generate_from_template(pattern_type, difficulty)
        
        # Fallback to a simple blank selection if we can't generate variations
        return self._generate_fallback_exercise(template, difficulty)
    
    def _apply_blanks_to_code(self, complete_code: str, 
                            selected_blanks: List[Dict[str, Any]]) -> tuple:
        # Apply selected blanks to complete code to create an exercise
        code_with_blanks = complete_code
        blank_values = []
        
        # Sort blanks by position in reverse order to maintain indices
        sorted_blanks = sorted(selected_blanks, key=lambda x: x["position"], reverse=True)
        
        for blank in sorted_blanks:
            element = blank["element"]
            position = blank["position"]
            
            # Find the element at this position
            start = position
            end = start + len(element)
            
            # Replace with blank
            code_with_blanks = code_with_blanks[:start] + "_____" + code_with_blanks[end:]
            
            # Add to blanks list
            blank_values.append(element)
        
        # Reverse blank values to match the order they appear in the code
        blank_values.reverse()
        
        return code_with_blanks, blank_values
    
    def _generate_fallback_exercise(self, template: Dict[str, Any], 
                                 difficulty: int) -> Dict[str, Any]:
        # Generate a fallback exercise if variations aren't available
        # Get max blanks based on difficulty
        max_blanks = difficulty + 1  # 2 for easy, 3 for medium, 4 for hard
        
        # Try to use blank options if available
        if "blank_options" in template and template["blank_options"]:
            blank_options = template["blank_options"]
            
            # Select based on difficulty
            selected_blanks = []
            
            # Easy: select blanks with lower difficulty scores
            if difficulty == 1:
                easy_blanks = [b for b in blank_options if b["difficulty"] <= 2]
                selected_blanks = easy_blanks[:min(max_blanks, len(easy_blanks))]
            
            # Medium: select a mix of blank difficulties
            elif difficulty == 2:
                medium_blanks = [b for b in blank_options if 2 <= b["difficulty"] <= 3]
                selected_blanks = medium_blanks[:min(max_blanks, len(medium_blanks))]
            
            # Hard: select harder blanks
            else:
                hard_blanks = [b for b in blank_options if b["difficulty"] >= 3]
                selected_blanks = hard_blanks[:min(max_blanks, len(hard_blanks))]
            
            # If we don't have enough blanks, add more from blank_options
            if len(selected_blanks) < max_blanks:
                # Find blanks not already selected
                remaining = [b for b in blank_options if b not in selected_blanks]
                # Sort by educational value
                remaining.sort(key=lambda x: x["educational_value"], reverse=True)
                # Add to selected blanks
                selected_blanks.extend(remaining[:max_blanks - len(selected_blanks)])
            
            # Generate code with blanks
            if selected_blanks:
                code_with_blanks, blanks = self._apply_blanks_to_code(
                    template["complete_code"],
                    selected_blanks
                )
                
                # Generate blanks metadata
                blanks_metadata = []
                for i, blank_info in enumerate(selected_blanks):
                    blanks_metadata.append({
                        "id": f"blank_{i+1}",
                        "type": blank_info["blank_type"],
                        "content": blank_info["element"],
                        "context": blank_info.get("context", {})
                    })
                
                # Extract concepts
                concepts = []
                for blank in selected_blanks:
                    if "concepts" in blank:
                        concepts.extend(blank["concepts"])
                concepts = list(set(concepts))  # Remove duplicates
                
                # Create exercise
                return {
                    "title": f"{template['title']} ({self.difficulty_levels[difficulty]})",
                    "pattern": "fill_blanks",
                    "blank_style": f"{len(blanks)}_blanks",
                    "code_template": code_with_blanks,
                    "blanks": blanks,
                    "blanks_metadata": blanks_metadata,
                    "metadata": {
                        "difficulty": difficulty,
                        "concepts_tested": concepts,
                        "estimated_time": 30 * difficulty,
                        "prerequisites": ["basic python syntax"]
                    }
                }
        
        # Ultimate fallback: create a simple exercise
        return {
            "title": f"{template['title']} ({self.difficulty_levels[difficulty]})",
            "pattern": "basic",
            "blank_style": "simple",
            "code_template": template.get("complete_code", "# No code available"),
            "blanks": [],
            "metadata": {
                "difficulty": difficulty,
                "concepts_tested": ["python basics"],
                "estimated_time": 30,
                "prerequisites": ["basic python syntax"]
            }
        }
    
    def load_templates_from_parser(self, parser_output: List[Dict[str, Any]]):
        # Load templates from enhanced parser output
        for i, template in enumerate(parser_output):
            pattern_type = f"template_{i+1}"
            self.add_template(pattern_type, template)
    
    def load_templates_from_file(self, file_path: str):
        # Load templates from a JSON file
        with open(file_path, 'r') as f:
            templates = json.load(f)
        
        if isinstance(templates, list):
            self.load_templates_from_parser(templates)
        elif isinstance(templates, dict):
            for pattern_type, template in templates.items():
                self.add_template(pattern_type, template)
    
    def save_templates(self, file_path: str):
        # Save templates to a JSON file
        with open(file_path, 'w') as f:
            json.dump(self.templates, f, indent=2)