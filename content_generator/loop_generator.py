import random
from typing import Dict, List, Any
from content_generator.base_generator import ExerciseGenerator
from helper_functions.template_generator import TemplateGenerator
from helper_functions.difficulty_analyzer import analyze_exercise, calculate_blank_difficulty

class LoopGenerator(ExerciseGenerator):
    
    def __init__(self):
        # Initialize the template generator
        self.template_generator = TemplateGenerator()
    
    def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
        # If random is requested, choose from available templates
        if pattern == "random" and hasattr(self.template_generator, 'templates') and self.template_generator.templates:
            pattern = random.choice(list(self.template_generator.templates.keys()))
        
        # Generate from template
        try:
            exercise = self.template_generator.generate_from_template(pattern)
            
            # Add this new code to create blanks_metadata
            exercise["blanks_metadata"] = []
            for i, blank in enumerate(exercise["blanks"]):
                # Simple detection of blank type based on content
                blank_type = self._determine_blank_type(blank, exercise["code_template"])
                
                exercise["blanks_metadata"].append({
                    "id": f"blank_{i+1}",
                    "type": blank_type,
                    "content": blank
                })
            
            # Analyze difficulty
            exercise = analyze_exercise(exercise)
            
            return exercise
            
        except ValueError as e:
            raise ValueError(f"Unknown pattern: {pattern}")
    
    def _determine_blank_type(self, blank: str, code_template: str) -> str:
        # Keywords
        if blank in ["for", "in", "if", "else", "while"]:
            return "basic_keyword"
        
        # Operators
        if blank in ["+", "-", "*", "/", "%", "+=", "-=", "*=", "/="]:
            return "operator"
        if blank in ["==", "!=", "<", ">", "<=", ">="]:
            return "comparison_operator"
        
        # Range parameters (numbers)
        if blank.isdigit():
            return "range_params"
        
        # List methods
        if blank in ["append", "pop", "extend", "remove", "insert"]:
            return "list_method"
        
        # Default - assume it's a variable name
        return "variable_name"
    
    def format_exercise(self, exercise: Dict[str, Any]) -> str:
        #Format an exercise for display
        output = "\n" + "=" * 60 + "\n"
        output += f"EXERCISE: {exercise['title']}\n"
        output += "-" * 60 + "\n"
        
        # code to display difficulty
        if 'difficulty_analysis' in exercise:
            diff = exercise['difficulty_analysis']
            output += f"Calculated Difficulty: {diff['level']} ({diff['score']})\n"
            for line in diff['explanation']:
                if isinstance(line, str):
                    output += f"  {line}\n"
            output += "-" * 60 + "\n"
        
        # Add metadata display
        if 'metadata' in exercise:
            output += f"Metadata Difficulty: {exercise['metadata']['difficulty']}/3 | "
            output += f"Est. Time: {exercise['metadata']['estimated_time']} sec\n"
            output += f"Concepts: {', '.join(exercise['metadata']['concepts_tested'])}\n"
            output += "-" * 60 + "\n"
        
        output += "Fill in the blanks in this code:\n\n"
        output += f"{exercise['code_template']}\n\n"
        
        output += "Fill in with:\n"
        for i, blank in enumerate(exercise['blanks']):
            output += f"  {i+1}. {blank}\n"
        
        output += "=" * 60
        return output