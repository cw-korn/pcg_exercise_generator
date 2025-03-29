#data_structures/exercise.py
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class ExerciseMetadata:
    difficulty: int
    concepts_tested: List[str]
    estimated_time: int
    prerequisites: List[str]

class Exercise:
    def __init__(self, title: str, pattern: str, blank_style: str, 
                 code_template: str, blanks: List[str], metadata: ExerciseMetadata):
        self.title = title
        self.pattern = pattern
        self.blank_style = blank_style
        self.code_template = code_template
        self.blanks = blanks
        self.metadata = metadata
    
    def to_dict(self) -> Dict[str, Any]:
        # Convert exercise to dictionary format
        return {
            "title": self.title,
            "pattern": self.pattern,
            "blank_style": self.blank_style,
            "code_template": self.code_template,
            "blanks": self.blanks,
            "metadata": {
                "difficulty": self.metadata.difficulty,
                "concepts_tested": self.metadata.concepts_tested,
                "estimated_time": self.metadata.estimated_time,
                "prerequisites": self.metadata.prerequisites
            }
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Exercise':
        # Create an Exercise instance from a dictionary
        metadata = ExerciseMetadata(
            difficulty=data["metadata"]["difficulty"],
            concepts_tested=data["metadata"]["concepts_tested"],
            estimated_time=data["metadata"]["estimated_time"],
            prerequisites=data["metadata"]["prerequisites"]
        )
        return cls(
            title=data["title"],
            pattern=data["pattern"],
            blank_style=data["blank_style"],
            code_template=data["code_template"],
            blanks=data["blanks"],
            metadata=metadata
        )