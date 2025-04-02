# helper_functions/template_generator.py

import random
import re
from typing import Dict, List, Any, Tuple
import json

class TemplateGenerator:
    # Generates exercise templates dynamically based on template definitions
    
    def __init__(self):
        self.templates = {}
    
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

    # Parameters: file_path (str): Path to the JSON file containing parsed templates
    def load_parsed_templates(self, file_path: str):
                    
        with open(file_path, 'r') as f:
            templates = json.load(f)
        
        pattern_types = []
        
        for i, template in enumerate(templates):
            pattern_type = f"parsed_{i+1}"
            self.add_template(pattern_type, template)
            pattern_types.append(pattern_type)
            
        print(f"Loaded {len(pattern_types)} parsed templates")
        #Returns: List[str]: List of pattern types for the loaded templates
        return pattern_types
