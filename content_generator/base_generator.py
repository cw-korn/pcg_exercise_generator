#content_generator/base_generator.py
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional

class ExerciseGenerator(ABC):
    # Abstract base class for exercise generators
    
    @abstractmethod
    def generate_exercise(self, pattern: str = "random") -> Dict[str, Any]:
        # Generate an exercise with the specified pattern
        pass
    
    @abstractmethod
    def format_exercise(self, exercise: Dict[str, Any]) -> str:
        # Format an exercise for display
        pass