# content_generator/loop_generator.py
import random
from typing import Dict, List, Any
from content_generator.base_generator import ExerciseGenerator
from helper_functions.template_generator import TemplateGenerator
from helper_functions.difficulty_analyzer import analyze_exercise, calculate_blank_difficulty
from helper_functions.blank_selection_helper import select_blanks_from_code, convert_to_fill_blanks_exercise

class LoopGenerator(ExerciseGenerator):
    """
    Enhanced loop generator with improved blank selection and difficulty analysis.
    """
    
    def __init__(self):
        """Initialize the template generator"""
        self.template_generator = TemplateGenerator()
    
    def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
        """
        Generate a loop exercise with the specified pattern
        
        Args:
            pattern: Pattern type or "random" for a random selection
            
        Returns:
            Complete exercise dictionary
        """
        # If random is requested, choose from available templates
        if pattern == "random" and hasattr(self.template_generator, 'templates') and self.template_generator.templates:
            pattern = random.choice(list(self.template_generator.templates.keys()))
        
        # Extract pattern number for consistent difficulty if available
        pattern_num = -1
        if isinstance(pattern, str) and pattern.isdigit():
            pattern_num = int(pattern)
        elif isinstance(pattern, str) and '_' in pattern:
            parts = pattern.split('_')
            if len(parts) > 0 and parts[0].isdigit():
                pattern_num = int(parts[0])
        
        # Use pattern number for deterministic difficulty if available
        if pattern_num > 0:
            # Map file numbers to consistent difficulties 
            # (this ensures the same exercise always has the same difficulty level)
            difficulties = [1, 2, 3]
            difficulty = difficulties[pattern_num % len(difficulties)]
        else:
            # Random difficulty
            difficulty = random.choice([1, 2, 3])
        
        # Generate from template
        try:
            # Get the complete code and template info first
            template_info = self._get_template_info(pattern)
            
            if not template_info or "complete_code" not in template_info:
                # Fallback to the old method if we can't get complete code
                exercise = self.template_generator.generate_from_template(pattern)
                exercise = self._enhance_exercise(exercise)
                return exercise
            
            # Use our improved blank selection with the complete code
            complete_code = template_info["complete_code"]
            title = template_info.get("title", f"Exercise: {pattern}")
            
            # Scale number of blanks with difficulty
            num_blanks = difficulty + 1  # 2 blanks for easy, 3 for medium, 4 for hard
            
            # Generate a proper exercise with smart blank selection
            exercise = convert_to_fill_blanks_exercise(
                complete_code,
                title=title,
                difficulty=difficulty,
                num_blanks=num_blanks
            )
            
            # Analyze and add difficulty information
            exercise = analyze_exercise(exercise)
            
            return exercise
            
        except ValueError as e:
            raise ValueError(f"Unknown pattern: {pattern}")
    
    def _enhance_exercise(self, exercise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enhance an existing exercise with metadata and difficulty analysis
        
        Args:
            exercise: Exercise dictionary from template generator
            
        Returns:
            Enhanced exercise with difficulty analysis
        """
        # Add blanks metadata if it doesn't exist
        if "blanks_metadata" not in exercise:
            exercise["blanks_metadata"] = []
            for i, blank in enumerate(exercise["blanks"]):
                # Improved blank type detection
                blank_type = self._determine_blank_type(blank, exercise["code_template"])
                
                exercise["blanks_metadata"].append({
                    "id": f"blank_{i+1}",
                    "type": blank_type,
                    "content": blank
                })
        
        # Analyze difficulty
        exercise = analyze_exercise(exercise)
        
        return exercise
    
    def _determine_blank_type(self, blank: str, code_template: str) -> str:
        """
        Determine the type of a blank based on its content and context
        
        Args:
            blank: The blank content
            code_template: The code template with blanks
            
        Returns:
            String describing the blank type
        """
        # Keywords
        if blank in ["for", "in", "while"]:
            return "loop_syntax"
        
        if blank in ["if", "else", "elif", "break", "continue", "return"]:
            return "basic_keyword"
        
        # Operators
        if blank in ["+", "-", "*", "/", "%"]:
            return "operator"
        
        if blank in ["+=", "-=", "*=", "/=", "%="]:
            return "assignment"
        
        if blank in ["==", "!=", "<", ">", "<=", ">=", "is", "is not"]:
            return "comparison_operator"
        
        # Boolean operators
        if blank in ["and", "or", "not"]:
            return "if_condition"
        
        # List methods
        if blank in ["append", "extend", "insert", "remove", "pop", "clear", "index", "count", "sort", "reverse"]:
            return "list_method"
        
        # Check for range parameters (numbers)
        if blank.isdigit():
            return "range_params"
        
        # Check for assignment context (if template has "= _____")
        if "= _____" in code_template:
            return "assignment"
        
        # Check for condition context (if template has "if _____:")
        if "if _____:" in code_template:
            return "if_condition"
        
        # Check for accumulation context
        if "+= _____" in code_template or "-= _____" in code_template:
            return "accumulation"
        
        # Default - assume it's a variable name
        return "variable_name"
    
    def format_exercise(self, exercise: Dict[str, Any]) -> str:
        """
        Format an exercise for display
        
        Args:
            exercise: Exercise dictionary
            
        Returns:
            Formatted string representation of the exercise
        """
        output = "\n" + "=" * 60 + "\n"
        output += f"EXERCISE: {exercise['title']}\n"
        output += "-" * 60 + "\n"
        
        # Display calculated difficulty
        if 'difficulty_analysis' in exercise:
            diff = exercise['difficulty_analysis']
            output += f"Calculated Difficulty: {diff['level']} ({diff['score']})\n"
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
            # Add blank type if available
            blank_info = ""
            if 'blanks_metadata' in exercise and i < len(exercise['blanks_metadata']):
                blank_type = exercise['blanks_metadata'][i]['type']
                blank_info = f" ({blank_type})"
            
            output += f"  {i+1}. {blank}{blank_info}\n"
        
        output += "=" * 60
        return output
    
    def _get_template_info(self, pattern_type: str) -> Dict[str, Any]:
        """
        Get complete information about a template including complete code
        
        Args:
            pattern_type: The pattern type identifier
            
        Returns:
            Dictionary with template information including complete code
        """
        if not hasattr(self.template_generator, 'templates'):
            return None
            
        if pattern_type not in self.template_generator.templates:
            return None
            
        template = self.template_generator.templates[pattern_type]
        
        # Extract complete code
        complete_code = None
        
        # Check various possible field names for complete code
        if "complete_code" in template:
            complete_code = template["complete_code"]
        elif "code" in template:
            complete_code = template["code"]
            
        if not complete_code:
            return None
            
        # Extract title
        title = template.get("title", f"Exercise: {pattern_type}")
        
        # Try to extract number from pattern for consistent difficulty
        pattern_num = -1
        if isinstance(pattern_type, str) and pattern_type.isdigit():
            pattern_num = int(pattern_type)
        elif isinstance(pattern_type, str) and '_' in pattern_type:
            parts = pattern_type.split('_')
            if len(parts) > 0 and parts[0].isdigit():
                pattern_num = int(parts[0])
        
        # Return all template info
        return {
            "title": title,
            "complete_code": complete_code,
            "pattern_num": pattern_num
        }