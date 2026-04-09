import os
from src.crew import MaritimeIntelligenceCrew
from dotenv import load_dotenv

def main():
    load_dotenv()
    
    if not os.getenv("GEMINI_API_KEY"):
        print("=========================================")
        print("ERROR: Missing API Key.")
        print("Please create a .env file and add:")
        print("GEMINI_API_KEY=your_actual_api_key_here")
        print("=========================================")
        return

    print("Starting Maritime Intelligence Agent System...")
    crew = MaritimeIntelligenceCrew()
    
    print("\n--- Kicking off Intelligence Analysis ---\n")
    try:
        report = crew.kickoff()
        
        print("\n--- Final Output: Maritime Intelligence Report ---\n")
        print(report)

        # Save report
        with open("intelligence_report.md", "w") as f:
            f.write(str(report))
        print("\nReport successfully saved to intelligence_report.md")
    except Exception as e:
        print(f"An error occurred during execution: {e}")

if __name__ == "__main__":
    main()
