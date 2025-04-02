# content_generator/loop_generator.py

import random
from typing import Dict, List, Any
from content_generator.base_generator import ExerciseGenerator
from helper_functions.template_generator import TemplateGenerator

class LoopGenerator(ExerciseGenerator):
    
    def __init__(self):
        # Initialize the template generator
        self.template_generator = TemplateGenerator()
    
    # def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
    #     """Generate a loop exercise with the specified pattern"""
    #     if pattern == "random":
    #         pattern = random.choice(["basic_for", "accumulation", "nested_loops"])
        
    #     # Try to use the template generator first for dynamic generation
    #     try:
    #         return self.template_generator.generate_from_template(pattern)
    #     except ValueError:
    #         # Fall back to original methods if template not available
    #         if pattern == "basic_for":
    #             return self._generate_basic_for()
    #         elif pattern == "accumulation":
    #             return self._generate_accumulation()
    #         elif pattern == "nested_loops":
    #             return self._generate_nested_loops()
    #         else:
    #             raise ValueError(f"Unknown pattern: {pattern}")
    
    #Generate a loop exercise with the specified pattern
    def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
        # If random is requested, choose from available templates
        if pattern == "random" and hasattr(self.template_generator, 'templates') and self.template_generator.templates:
            pattern = random.choice(list(self.template_generator.templates.keys()))
        
        # Generate from template
        try:
            return self.template_generator.generate_from_template(pattern)
        except ValueError as e:
            raise ValueError(f"Unknown pattern: {pattern}")
    

    
    def format_exercise(self, exercise: Dict[str, Any]) -> str:
        #Format an exercise for display
        output = "\n" + "=" * 60 + "\n"
        output += f"EXERCISE: {exercise['title']}\n"
        output += "-" * 60 + "\n"
        
        # Add metadata display
        if 'metadata' in exercise:
            output += f"Difficulty: {exercise['metadata']['difficulty']}/3 | "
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