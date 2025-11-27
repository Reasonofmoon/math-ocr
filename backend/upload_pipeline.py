import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Configuration
DATA_DIR = "backend/data"
SOLUTION_STORE_NAME = "Solution_Repository"
EXAM_STORE_NAME = "Past_Exam_Archive"

# Initialize Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def get_or_create_store(display_name):
    """Retrieves a store by display name or creates it if it doesn't exist."""
    print(f"Creating File Search store: {display_name}...")
    store = client.file_search_stores.create(
        config={'display_name': display_name}
    )
    print(f"✅ Store created: {store.name}")
    return store

def upload_and_index_files(store, files, metadata_tag):
    """Uploads files and indexes them into the specified store."""
    print(f"\n📁 Processing files for {store.display_name}...")
    
    for filename in files:
        filepath = os.path.join(DATA_DIR, filename)
        if not os.path.exists(filepath):
            print(f"⚠️  Warning: File {filepath} not found. Skipping.")
            continue

        print(f"📤 Uploading {filename}...")
        
        # Method 1: Direct upload to File Search store (recommended for simplicity)
        operation = client.file_search_stores.upload_to_file_search_store(
            file=filepath,
            file_search_store_name=store.name,
            config={'display_name': filename}
        )
        
        # Wait for completion
        print(f"⏳ Importing {filename} into store...", end="", flush=True)
        while not operation.done:
            time.sleep(2)
            operation = client.operations.get(operation)
            print(".", end="", flush=True)
        print(" ✅ Done!")

def run_pipeline():
    """Main pipeline execution."""
    print("🚀 Starting MathOracle Data Pipeline\n")
    print("=" * 60)
    
    # 1. Define Data Sources
    solution_files = [
        "calculus_solution_ch1.pdf",
        "calculus_solution_ch2.pdf"
    ]
    
    exam_files = [
        "2024_csat_math.pdf",
        "2023_csat_math.pdf"
    ]

    # 2. Setup Stores
    print("\n📦 Step 1: Creating File Search Stores")
    print("-" * 60)
    solution_store = get_or_create_store(SOLUTION_STORE_NAME)
    exam_store = get_or_create_store(EXAM_STORE_NAME)

    # 3. Process Data
    print("\n📦 Step 2: Uploading and Indexing Files")
    print("-" * 60)
    upload_and_index_files(solution_store, solution_files, "solution")
    upload_and_index_files(exam_store, exam_files, "exam")

    # 4. Save Store IDs
    print("\n💾 Step 3: Saving Store IDs")
    print("-" * 60)
    import json
    store_config = {
        "solution_store_id": solution_store.name,
        "solution_store_display_name": solution_store.display_name,
        "exam_store_id": exam_store.name,
        "exam_store_display_name": exam_store.display_name
    }
    
    with open("backend/store_ids.json", "w") as f:
        json.dump(store_config, f, indent=2)
    
    print(f"✅ Store IDs saved to backend/store_ids.json")
    
    # 5. Summary
    print("\n" + "=" * 60)
    print("🎉 Data Pipeline Completed Successfully!")
    print("=" * 60)
    print(f"\n📊 Summary:")
    print(f"  • Solution Store: {solution_store.name}")
    print(f"  • Exam Store: {exam_store.name}")
    print(f"  • Total Files Processed: {len(solution_files) + len(exam_files)}")
    print(f"\n💡 Next Step: Run the FastAPI server with 'python backend/main.py'")

if __name__ == "__main__":
    run_pipeline()
