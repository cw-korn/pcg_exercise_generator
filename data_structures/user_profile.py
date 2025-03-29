#data_structures/user_profile.py
import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime

class UserProfile:
    def __init__(self, username: str):
        self.username = username
        self.completed_exercises = []
        self.skills = {}  # Track proficiency in different concepts
        self.load_profile()
    
    def load_profile(self):
        #Load user profile from JSON file if it exists
        filename = f"{self.username}_profile.json"
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                data = json.load(f)
                self.completed_exercises = data.get('completed_exercises', [])
                self.skills = data.get('skills', {})
    
    def save_profile(self):
        #Save user profile to JSON file
        filename = f"{self.username}_profile.json"
        data = {
            'username': self.username,
            'completed_exercises': self.completed_exercises,
            'skills': self.skills
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def record_exercise_completion(self, exercise: Dict[str, Any], success: bool):
        #Record the completion of an exercise
        exercise_data = {
            'pattern': exercise['pattern'],
            'blank_style': exercise['blank_style'],
            'difficulty': exercise['metadata']['difficulty'],
            'success': success,
            'timestamp': datetime.now().isoformat()
        }
        self.completed_exercises.append(exercise_data)
        
        # Update skills based on concepts tested in this exercise
        for concept in exercise['metadata']['concepts_tested']:
            if concept not in self.skills:
                self.skills[concept] = {'attempts': 0, 'successes': 0}
            
            self.skills[concept]['attempts'] += 1
            if success:
                self.skills[concept]['successes'] += 1
        
        self.save_profile()
    
    def get_skill_level(self, concept: str) -> float:
        #Calculate skill level for a specific concept (0.0 to 1.0)
        if concept not in self.skills or self.skills[concept]['attempts'] == 0:
            return 0.0
        
        return self.skills[concept]['successes'] / self.skills[concept]['attempts']
    
    def get_recommended_difficulty(self) -> int:
        #Determine recommended difficulty level based on past performance
        if not self.completed_exercises:
            return 1  # Start with easiest exercises
        
        # Calculate average success rate across all exercises
        successes = sum(1 for ex in self.completed_exercises if ex['success'])
        success_rate = successes / len(self.completed_exercises)
        
        # Get highest difficulty completed successfully
        max_difficulty = max([ex['difficulty'] for ex in self.completed_exercises if ex['success']], default=0)
        
        # Logic to recommend next difficulty
        if success_rate > 0.8 and max_difficulty < 5:
            return max_difficulty + 1  # Level up
        elif success_rate < 0.3 and max_difficulty > 1:
            return max_difficulty - 1  # Level down
        else:
            return max_difficulty  # Stay at current level