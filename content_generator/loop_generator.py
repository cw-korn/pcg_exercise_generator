# content_generator/loop_generator.py
import random
from typing import Dict, List, Any
from content_generator.base_generator import ExerciseGenerator
from helper_functions.template_generator import VariationTemplateGenerator
from helper_functions.difficulty_analyzer import analyze_exercise
from helper_functions.exercise_parser import parse_directory, generate_template_variations

class LoopGenerator(ExerciseGenerator):
    # Enhanced loop generator using improved blank selection with
    # multiple variations per difficulty level for better variety.
    
    def __init__(self):
        # Initialize the enhanced template generator
        self.template_generator = VariationTemplateGenerator()
        self.templates_initialized = False
        self.difficulty_names = {
            1: "Easy",
            2: "Medium",
            3: "Hard"
        }
    
    def initialize_templates(self, exercise_dir: str = "exercise_examples", 
                           template_file: str = "variation_templates.json",
                           force_reload: bool = False):

        import os
        
        # Skip if already initialized
        if self.templates_initialized and not force_reload:
            return
        
        # Try to load from template file first
        if os.path.exists(template_file) and not force_reload:
            try:
                self.template_generator.load_templates_from_file(template_file)
                self.templates_initialized = True
                return
            except Exception as e:
                print(f"Error loading templates from file: {e}")
        
        # Parse directory if template file doesn't exist or force_reload is True
        if os.path.exists(exercise_dir):
            print(f"Parsing exercise examples from {exercise_dir}...")
            templates = parse_directory(exercise_dir)
            
            # Generate variations with multiple per difficulty level
            templates_with_variations = generate_template_variations(templates, variations_per_difficulty=3)
            
            # Load into template generator
            self.template_generator.load_templates_from_parser(templates_with_variations)
            
            # Save templates for future use
            self.template_generator.save_templates(template_file)
            
            self.templates_initialized = True
        else:
            print(f"Warning: Exercise directory {exercise_dir} not found")
    
    def generate_exercise(self, pattern: str = "random", difficulty: int = None) -> Dict[str, Any]:

        # Initialize templates if not done yet
        self.initialize_templates()
        
        # If not initialized, create a fallback exercise
        if not self.templates_initialized:
            return self._generate_fallback_exercise()
        
        # If random is requested, choose from available templates
        if pattern == "random" and hasattr(self.template_generator, 'templates') and self.template_generator.templates:
            pattern = random.choice(list(self.template_generator.templates.keys()))
        
        # If no specific difficulty is provided, determine based on pattern
        if difficulty is None:
            # Extract pattern number for consistent difficulty
            pattern_num = -1
            if isinstance(pattern, str) and pattern.isdigit():
                pattern_num = int(pattern)
            elif isinstance(pattern, str) and '_' in pattern:
                parts = pattern.split('_')
                if len(parts) > 0 and parts[0].isdigit():
                    pattern_num = int(parts[0])
            
            # Use pattern number for deterministic difficulty if available
            if pattern_num > 0:
                # Map pattern number to difficulty (1, 2, or 3)
                difficulty = (pattern_num % 3) + 1
            else:
                # Random difficulty
                difficulty = random.choice([1, 2, 3])
        
        try:
            # Generate exercise with the specified difficulty
            # The variation template generator will automatically choose a random variation
            exercise = self.template_generator.generate_from_template(pattern, difficulty)
            
            # Analyze difficulty (will use our updated analyzer)
            exercise = analyze_exercise(exercise)
            
            return exercise
        except ValueError as e:
            raise ValueError(f"Error generating exercise: {e}")
    
    def _generate_fallback_exercise(self) -> Dict[str, Any]:
        return {
            "title": "Basic For Loop Exercise",
            "pattern": "basic_for",
            "blank_style": "basic",
            "code_template": "for _____ in range(1, 11):\n    print(\"Number:\", _____)",
            "blanks": ["number", "number"],
            "metadata": {
                "difficulty": 1,
                "concepts_tested": ["loops", "variables"],
                "estimated_time": 30,
                "prerequisites": ["basic python syntax"]
            }
        }
    
    def format_exercise(self, exercise: Dict[str, Any]) -> str:

        output = "\n" + "=" * 60 + "\n"
        output += f"EXERCISE: {exercise['title']}\n"
        
        # Add variation ID if available
        if 'variation_id' in exercise:
            output += f"Variation: {exercise['variation_id']}\n"
        
        output += "-" * 60 + "\n"
        
        # Display calculated difficulty
        if 'difficulty_analysis' in exercise:
            diff = exercise['difficulty_analysis']
            calculated_level = diff['level']
            output += f"Calculated Difficulty: {calculated_level} ({diff['score']})\n"
            output += "-" * 60 + "\n"
        
        # Add metadata display
        if 'metadata' in exercise:
            output += f"Difficulty Level: {exercise['metadata']['difficulty']}/3 | "
            output += f"Est. Time: {exercise['metadata']['estimated_time']} sec\n"
            output += f"Concepts: {', '.join(exercise['metadata']['concepts_tested'])}\n"
            output += "-" * 60 + "\n"
        
        output += "Fill in the blanks in this code:\n\n"
        output += f"{exercise['code_template']}\n\n"
        
        output += "Fill in with:\n"
        for i, blank in enumerate(exercise['blanks']):
            # Add blank type if available
            blank_info = ""
            if 'blanks_metadata' in exercise and i < len(exercise['blanks_metadata']):
                blank_type = exercise['blanks_metadata'][i]['type']
                blank_info = f" ({blank_type})"
            
            output += f"  {i+1}. {blank}{blank_info}\n"
        
        output += "=" * 60
        return output