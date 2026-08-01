import subprocess
import sys

def run_script(script_name):
    print(f"🔄 Running {script_name}...")
    result = subprocess.run([sys.executable , script_name])

    if result.returncode !=0:
        print(f"❌ Error: {script_name} failed!")
        sys.exit(1)
    print(f"✅ {script_name} completed successfully.\n")

def main():
    
    print("==============================================")
    print("🚀 Global Superstore Analytics Pipeline Master Run")
    print("==============================================\n")
    run_script("download_real_data.py")
    run_script("clean_data.py")
    run_script("load_to_sqlite.py")
    run_script("train_and_save.py")
    
    print("🖥️ Starting Streamlit Dashboard...")
    subprocess.run([sys.executable , "-m" , "streamlit" , "run" , "superstore_app.py"])


if __name__ == "__main__":
    main()