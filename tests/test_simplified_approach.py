# test_simplified_approach.py
from helper_functions.blank_selection_helper import select_blanks_from_code
from helper_functions.difficulty_analyzer import analyze_exercise

def test_with_example(code_snippet, title="Test Exercise", show_original=True):
    """Test the simplified blank selection with an example code snippet"""
    print("\n" + "=" * 80)
    print(f"TESTING: {title}")
    print("-" * 80)
    
    if show_original:
        print("ORIGINAL CODE:")
        print("-" * 40)
        print(code_snippet)
        print()
    
    print("RESULTS AT DIFFERENT DIFFICULTY LEVELS:")
    
    for difficulty in [1, 2, 3]:
        print(f"\nDifficulty Level {difficulty}:")
        print("-" * 40)