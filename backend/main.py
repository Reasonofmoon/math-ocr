from fastapi import FastAPI, UploadFile, File, HTTPException
from google import genai
from google.genai import types
import os
import shutil
import json
import uuid
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Initialize Gemini Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# Load store IDs
def load_store_ids():
    """Load File Search store IDs from config file."""
    try:
        with open("backend/store_ids.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Store IDs not found. Please run upload_pipeline.py first."
        )

STORE_CONFIG = load_store_ids()

@app.get("/")
def read_root():
    return {
        "message": "MathOracle API is running",
        "stores": {
            "solution": STORE_CONFIG["solution_store_display_name"],
            "exam": STORE_CONFIG["exam_store_display_name"]
        }
    }

@app.get("/stores")
def get_stores():
    """Get information about configured File Search stores."""
    return STORE_CONFIG

@app.post("/analyze")
async def analyze_math_problem(file: UploadFile = File(...)):
    """
    Analyzes a math problem image and provides:
    1. Step-by-step solution (using Solution Repository)
    2. Exam trend analysis (using Past Exam Archive)
    """
    try:
        # Generate a unique temp filename with proper extension
        file_ext = Path(file.filename).suffix or '.jpg'
        temp_filename = f"temp_{uuid.uuid4()}{file_ext}"
        temp_path = os.path.join("backend", temp_filename)
        
        # Save uploaded file
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Upload image to Gemini
        print(f"Uploading {file.filename} to Gemini...")
        user_img = client.files.upload(file=temp_path)
        
        # Setup Dual RAG Tool
        rag_tool = types.Tool(
            file_search=types.FileSearch(
                file_search_store_names=[
                    STORE_CONFIG["solution_store_id"],
                    STORE_CONFIG["exam_store_id"]
                ]
            )
        )

        # Call Gemini 2.5 Flash with File Search
        print("Generating response with Gemini 2.5 Flash...")
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                user_img,
                """
                Analyze this math problem image.
                
                [Role]
                You are 'MathOracle', an AI Math Tutor.
                
                [Instruction]
                1. Use the File Search tool to find:
                   - Standard solutions and similar problems
                   - Past exam data and trends
                
                2. Provide your answer in Markdown format with TWO sections:
                
                ## Part 1. Step-by-Step Solution
                - Extract the problem from the image
                - Provide detailed step-by-step solution
                - Use LaTeX for math formulas: $$formula$$
                
                ## Part 2. Exam Trend Analysis
                - Identify similar problems from past exams
                - Mention exam years and difficulty levels
                - Provide strategic study tips based on trends
                """
            ],
            config=types.GenerateContentConfig(
                tools=[rag_tool],
                temperature=0.2  # Low temperature for factual accuracy
            )
        )
        
        # Cleanup temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        return {
            "status": "success",
            "response": response.text,
            "model": "gemini-2.5-flash"
        }
        
    except Exception as e:
        # Cleanup on error
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
