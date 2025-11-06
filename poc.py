
import json

def read_file_content(filepath):
    """Reads and returns the content of a file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def simulate_ai_analysis(cv_content, job_ad_content):
    """
    Simulates a call to an AI model for analysis.
    In a real application, this function would make an API call to a service like OpenAI.
    For this PoC, it returns a hardcoded, realistic-looking response.
    """
    # The AI would receive the CV and job ad, along with a detailed prompt.
    # The prompt would ask for a gap analysis and CV improvement suggestions.
    
    # This is a simulated response from the AI model.
    ai_response = {
        "gap_analysis": {
            "missing_must_haves": [
                {
                    "requirement": "Kjennskap til relasjonsdatabaser som PostgreSQL eller MySQL",
                    "cv_evidence": "CV mentions SQLite and 'litt erfaring med PostgreSQL', which is a partial match.",
                    "suggestion": "If experience allows, rephrase 'litt erfaring' to be more confident, or add a project/coursework that used PostgreSQL."
                }
            ],
            "missing_nice_to_haves": [
                {
                    "requirement": "Erfaring med skyplattformer (AWS, Azure, Google Cloud)",
                    "cv_evidence": "Not mentioned in CV.",
                    "suggestion": "Consider adding a personal project that uses a free tier of AWS or another cloud provider to gain this experience."
                }
            ]
        },
        "cv_improvement_suggestion": {
            "original_bullet_point": "- Hjalp til med å skrive API-endepunkter.",
            "suggested_rewrite": "- Bidro til design og implementering av REST API-endepunkter for en ny kundeportal, primært ved bruk av Python og Flask.",
            "reasoning": "The rewrite is more specific, uses a stronger action verb ('Bidro til design og implementering' vs. 'Hjalp til'), and includes relevant keywords ('Python', 'Flask')."
        }
    }
    
    return ai_response

def main():
    """Main function to run the PoC script."""
    try:
        cv_text = read_file_content('sample_cv.txt')
        job_ad_text = read_file_content('sample_job_ad.txt')
        
        print("--- Analyzing CV and Job Ad (Simulated) ---")
        
        # Get the simulated analysis from the "AI"
        analysis_result = simulate_ai_analysis(cv_text, job_ad_text)
        
        print("\n--- Full AI Response (JSON) ---")
        print(json.dumps(analysis_result, indent=2, ensure_ascii=False))
        
        print("\n--- Example of Extracted Insight ---")
        improvement = analysis_result.get('cv_improvement_suggestion', {})
        original = improvement.get('original_bullet_point')
        suggestion = improvement.get('suggested_rewrite')
        
        if original and suggestion:
            print(f"\nCV Improvement Suggestion:\n")
            print(f"Original: \t{original}")
            print(f"Suggested: \t{suggestion}\n")

    except FileNotFoundError as e:
        print(f"Error: Could not find a required file. Make sure 'sample_cv.txt' and 'sample_job_ad.txt' exist.")
        print(e)

if __name__ == "__main__":
    main()
