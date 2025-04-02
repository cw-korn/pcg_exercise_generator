import sys
from content_generator.loop_generator import LoopGenerator
from data_structures.user_profile import UserProfile
from helper_functions.formatters import format_progress_report
import random 
import os 
from helper_functions.exercise_parser import parse_directory, save_templates
def display_user_progress(user_profile: UserProfile):
    # Display the user's progress
    progress_report = format_progress_report(user_profile.username, user_profile.skills)
    print(progress_report)


def run_interactive_demo():
    
    #Run an interactive demo for the exercise generator with user profiles
    
    generator = LoopGenerator()
    if not os.path.exists("parsed_templates.json"):
        print("No template file found. Parsing exercise examples...")
        templates = parse_directory("exercise_examples")
        save_templates(templates, "parsed_templates.json")
        print(f"Created template file with {len(templates)} exercises")
    
    # Load the parsed templates
    print("Loading exercise templates...")
    parsed_patterns = generator.template_generator.load_parsed_templates("parsed_templates.json")
    print(f"Loaded {len(parsed_patterns)} exercise templates")   
    
    # Create a map of exercise names for the menu
    exercise_map = {}
    for i, pattern in enumerate(parsed_patterns):
        # Get the exercise title from the template
        exercise = generator.template_generator.generate_from_template(pattern)
        exercise_map[str(i+1)] = (pattern, exercise['title'])
    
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
        
        exercise = generator.generate_exercise(pattern)
        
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