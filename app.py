from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
from fastapi.middleware.cors import CORSMiddleware

# Initialize FastAPI
app = FastAPI(title="AI Inference API", version="1.0")

# Allow CORS (important for frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change ["*"] to your domain for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input schema
class TextRequest(BaseModel):
    text: str
    max_length: int = 50

# Load AI Model (optimized for small & fast model)
# You can replace with any Hugging Face model
generator = pipeline("text-generation", model="gpt2")

@app.get("/")
def root():
    return {"message": "AI Model API is running 🚀"}

@app.post("/generate")
def generate_text(request: TextRequest):
    try:
        output = generator(
            request.text,
            max_length=request.max_length,
            num_return_sequences=1
        )
        return {"input": request.text, "output": output[0]["generated_text"]}
    except Exception as e:
        return {"error": str(e)}
