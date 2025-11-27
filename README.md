# MathOracle 🧮

**AI-Powered Math Tutoring System with Dual RAG Architecture**

MathOracle uses Google's Gemini 2.5 models with File Search to provide:
- **Step-by-step solutions** from a curated solution repository
- **Exam trend analysis** from past exam archives

## 🏗️ Architecture

```
┌─────────────┐
│ Student     │
│ Image Input │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────┐
│ Gemini 2.5 Pro                  │
│ (Vision + Reasoning)            │
│ - Extract LaTeX                 │
│ - Identify problem type         │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│ Dual RAG File Search            │
├─────────────┬───────────────────┤
│ Store A:    │ Store B:          │
│ Solutions   │ Past Exams        │
│ Repository  │ Archive           │
└──────┬──────┴───────┬───────────┘
       │              │
       └──────┬───────┘
              ▼
┌─────────────────────────────────┐
│ Gemini 2.5 Flash                │
│ (Response Generation)           │
│ - Synthesize solution           │
│ - Analyze trends                │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────┐
│ Markdown    │
│ Response    │
│ + Citations │
└─────────────┘
```

## 📁 Project Structure

```
math-oracle/
├── backend/
│   ├── data/                    # PDF files for RAG
│   ├── .env                     # API keys (gitignored)
│   ├── main.py                  # FastAPI server
│   ├── upload_pipeline.py       # Data ingestion script
│   ├── create_dummy_data.py     # Generate test PDFs
│   ├── test_api.py              # API test script
│   ├── requirements.txt         # Python dependencies
│   └── store_ids.json           # Generated store IDs
├── frontend/                    # Next.js 14 app
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- Gemini API Key ([Get one here](https://aistudio.google.com/apikey))

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the `backend/` directory:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the data pipeline:**
   This will create File Search stores and upload sample PDFs:
   ```bash
   cd ..
   python backend/upload_pipeline.py
   ```

   You should see output like:
   ```
   🚀 Starting MathOracle Data Pipeline
   ✅ Store created: fileSearchStores/solutionrepository-xxxxx
   ✅ Store created: fileSearchStores/pastexamarchive-xxxxx
   🎉 Data Pipeline Completed Successfully!
   ```

5. **Start the FastAPI server:**
   ```bash
   python backend/main.py
   ```

   Server will run at `http://localhost:8000`

6. **Test the API:**
   In a new terminal:
   ```bash
   python backend/test_api.py
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run development server:**
   ```bash
   npm run dev
   ```

   Frontend will run at `http://localhost:3000`

## 📡 API Endpoints

### `GET /`
Health check and store information
```json
{
  "message": "MathOracle API is running",
  "stores": {
    "solution": "Solution_Repository",
    "exam": "Past_Exam_Archive"
  }
}
```

### `GET /stores`
Get File Search store configuration
```json
{
  "solution_store_id": "fileSearchStores/...",
  "exam_store_id": "fileSearchStores/..."
}
```

### `POST /analyze`
Analyze a math problem image

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: `file` (image file)

**Response:**
```json
{
  "status": "success",
  "response": "## Part 1. Step-by-Step Solution\n...\n## Part 2. Exam Trend Analysis\n...",
  "model": "gemini-2.5-flash"
}
```

## 🧪 Testing with cURL

```bash
# Test root endpoint
curl http://localhost:8000/

# Test analyze endpoint with an image
curl -X POST http://localhost:8000/analyze \
  -F "file=@path/to/math_problem.jpg"
```

## 🔧 Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Google GenAI SDK 1.52+**: Gemini API client
- **Gemini 2.5 Pro**: Vision & reasoning
- **Gemini 2.5 Flash**: Fast response generation
- **File Search**: Managed RAG with automatic chunking & embedding

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first styling
- **KaTeX/MathJax**: LaTeX rendering (to be implemented)

## 📚 Model Selection

| Use Case | Model | Rationale |
|----------|-------|-----------|
| Image Analysis | `gemini-2.5-pro` | Best vision + reasoning |
| Response Generation | `gemini-2.5-flash` | Fast, cost-effective |
| Embedding | `gemini-embedding-001` | Automatic via File Search |

## 💡 Next Steps

- [ ] Build frontend UI with camera capture
- [ ] Implement LaTeX rendering
- [ ] Add user authentication
- [ ] Deploy to production
- [ ] Add more exam data
- [ ] Implement caching for common problems

## 📖 Documentation

- [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [File Search Guide](https://ai.google.dev/gemini-api/docs/file-search)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Next.js Docs](https://nextjs.org/docs)

## 📄 License

MIT
