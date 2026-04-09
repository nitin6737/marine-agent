import sys
import os
import subprocess

# Add the agent directory to sys.path
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))
# Note: On Windows, use 'python.exe' from the venv if available, or just 'python'
VENV_PYTHON = os.path.join(AGENT_DIR, "venv", "Scripts", "python.exe")
if not os.path.exists(VENV_PYTHON):
    VENV_PYTHON = "python" # Fallback to system python if venv not found

def run_agent():
    print(f"Executing in: {AGENT_DIR}")
    log_file = "agent_run.log"
    with open(log_file, "w") as f:
        f.write("Log started...\n")
    
    try:
        env = os.environ.copy()
        env["PYTHONPATH"] = AGENT_DIR
        env["PYTHONUNBUFFERED"] = "1"
        
        # Open the log file for writing
        with open(log_file, "a") as f:
            process = subprocess.Popen(
                [VENV_PYTHON, "main.py"],
                cwd=AGENT_DIR,
                env=env,
                stdout=f,
                stderr=f,
                text=True
            )
            print(f"Agent process started (PID: {process.pid}). Writing to {log_file}...")
            process.wait()
            
        print(f"\nExecution finished. Check {log_file} for details.")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_agent()
