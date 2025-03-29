import sys
from content_generator.loop_generator import LoopGenerator
from data_structures.user_profile import UserProfile
from helper_functions.formatters import format_progress_report

def display_user_progress(user_profile: UserProfile):
    # Display the user's progress
    progress_report = format_progress_report(user_profile.username, user_profile.skills)
    print(progress_report)

def run_interactive_demo():
    """Run an interactive demo for the exercise generator with user profiles"""
    generator = LoopGenerator()
    
    print("PYTHON LOOP EXERCISE GENERATOR")
    print("=" * 50)
    
    # User identification
    username = input("Please enter your username: ").strip()
    user_profile = UserProfile(username)
    
    # Get recommended difficulty
    recommended_difficulty = user_profile.get_recommended_difficulty()
    print(f"\nBased on your past performance, we recommend difficulty level: {recommended_difficulty}")
    
    while True:
        print("\nChoose an exercise pattern:")
        print("  1. Basic For Loops")
        print("  2. Accumulation Patterns")
        print("  3. Nested Loops")
        print("  4. Random Pattern")
        print("  5. View Your Progress")
        print("  6. Quit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '6':
            break
        
        if choice == '5':
            display_user_progress(user_profile)
            continue
        
        pattern_map = {
            '1': "basic_for",
            '2': "accumulation",
            '3': "nested_loops",
            '4': "random"
        }
        
        if choice not in pattern_map:
            print("Invalid choice. Please enter a number between 1 and 6.")
            continue
        
        pattern = pattern_map[choice]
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