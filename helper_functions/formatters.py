#helper_functions/formatters.py
from typing import Dict

def format_progress_report(username: str, skills: Dict[str, Dict[str, int]]) -> str:
    # Format a user's progress report for display
    output = f"\n{'=' * 60}\n"
    output += f"PROGRESS REPORT FOR: {username}\n"
    output += f"{'-' * 60}\n"
    
    if not skills:
        output += "No exercises completed yet.\n"
    else:
        output += "SKILL PROFICIENCY:\n\n"
        
        for concept, data in sorted(skills.items()):
            attempts = data['attempts']
            successes = data['successes']
            proficiency = (successes / attempts) * 100 if attempts > 0 else 0
            
            output += f"{concept.ljust(20)}: "
            output += f"{proficiency:.1f}% ({successes}/{attempts})\n"
    
    output += f"{'=' * 60}\n"
    return output