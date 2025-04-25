# main.py
import sys
from content_generator.loop_generator import LoopGenerator
from data_structures.user_profile import UserProfile
from helper_functions.formatters import format_progress_report
import random 
import os 

def display_user_progress(user_profile: UserProfile):
    # Display the user's progress
    progress_report = format_progress_report(user_profile.username, user_profile.skills)
    print(progress_report)


def run_interactive_demo():
    """Run an interactive demo for the exercise generator with user profiles"""
    
    generator = LoopGenerator()
    
    # Initialize templates - this is the new way to load templates
    print("Initializing exercise templates...")
    generator.initialize_templates("exercise_examples", "variation_templates.json")
    
    # Get the available patterns from the template generator
    parsed_patterns = list(generator.template_generator.templates.keys())
    print(f"Loaded {len(parsed_patterns)} exercise templates")   
    
    # Create a map of exercise names for the menu
    exercise_map = {}
    for i, pattern in enumerate(parsed_patterns):
        # Generate an exercise to get the title
        try:
            exercise = generator.generate_exercise(pattern)
            title = exercise['title']
            if '(' in title:  # Remove difficulty level from title for menu
                title = title.split('(')[0].strip()
            exercise_map[str(i+1)] = (pattern, title)
        except Exception as e:
            print(f"Error generating exercise for pattern {pattern}: {e}")
            exercise_map[str(i+1)] = (pattern, f"Exercise {i+1}")
    
    print("\nPYTHON LOOP EXERCISE GENERATOR")
    print("=" * 50)
    
    # User identification
    username = input("Please enter your username: ").strip()
    user_profile = UserProfile(username)
    
    # Get recommended difficulty
    recommended_difficulty = user_profile.get_recommended_difficulty()
    print(f"\nBased on your past performance, we recommend difficulty level: {recommended_difficulty}")
    
    while True:
        print("\nChoose an exercise:")
        # Display all available exercises in the menu
        for number, (_, title) in exercise_map.items():
            print(f"  {number}. {title}")
        
        print(f"  {len(exercise_map) + 1}. Random Exercise")
        
        print("\nType 'progress' to view your progress")
        print("Type 'quit' to exit")
        
        choice = input("\nEnter your choice: ").strip().lower()
        
        if choice == 'quit':
            break
        
        if choice == 'progress':
            display_user_progress(user_profile)
            continue
        
        if choice == str(len(exercise_map) + 1):
            # Random exercise
            pattern = random.choice(parsed_patterns)
        elif choice in exercise_map:
            pattern = exercise_map[choice][0]
        else:
            print(f"Invalid choice. Please enter a number between 1 and {len(exercise_map) + 1}, 'progress', or 'quit'.")
            continue
        
        # Allow user to select difficulty
        print("\nSelect difficulty level:")
        print("  1. Easy")
        print("  2. Medium")
        print("  3. Hard")
        print("  4. Random (default)")
        
        diff_choice = input("Enter difficulty (1-4): ").strip()
        if diff_choice in ["1", "2", "3"]:
            difficulty = int(diff_choice)
        else:
            # Random difficulty
            difficulty = random.choice([1, 2, 3])
            print(f"Using random difficulty: {difficulty}")
        
        # Generate exercise with selected difficulty - now passing the difficulty parameter
        # With variation support, this will select a random variation at the specified difficulty
        try:
            exercise = generator.generate_exercise(pattern, difficulty)
        except Exception as e:
            print(f"Error generating exercise: {e}")
            continue
        
        print(generator.format_exercise(exercise))
        
        # Simulate exercise completion
        completion = input("\nDid you complete the exercise correctly? (y/n): ").lower().strip()
        success = completion.startswith('y')
        
        # Record the result
        user_profile.record_exercise_completion(exercise, success)
        
        # Provide feedback
        if success:
            print("Great job! Keep up the good work.")
        else:
            print("Don't worry, practice makes perfect. Let's try another one.")

if __name__ == "__main__":
    run_interactive_demo()