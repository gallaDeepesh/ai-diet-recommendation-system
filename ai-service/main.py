import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional

# Import the logic from your agent.py file
from agent import run_diet_agent

app = FastAPI(
    title="Diet AI Service",
    description="LangChain + Groq (Llama 3.1) powered diet recommendation engine",
    version="1.1.0"
)

# Allow Spring Boot (8080) and Postman to communicate with this service
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input Validation Schema
class UserHealthData(BaseModel):
    age: int = Field(..., ge=10, le=100)
    gender: str = Field(...)
    height_cm: float = Field(..., ge=100, le=250)
    weight_kg: float = Field(..., ge=20, le=300)
    activity_level: str = Field(...)
    goal: str = Field(...)
    diet_preference: str = Field(...)
    health_conditions: Optional[str] = "None"

# Output Schema
class DietResponse(BaseModel):
    recommendation: str
    status: str = "success"

@app.get("/health")
def health_check():
    """Check if the AI service and Groq connection are alive."""
    return {
        "status": "AI service running", 
        "model": "llama-3.1-8b-instant",
        "port": 8000
    }

@app.post("/recommend", response_model=DietResponse)
async def recommend_diet(user_data: UserHealthData):
    try:
        # This calls the run_diet_agent function in agent.py
        # user_data.model_dump() converts the Pydantic object to a Python dictionary
        recommendation = run_diet_agent(user_data.model_dump())
        return DietResponse(recommendation=recommendation)
    except Exception as e:
        print(f"Error during AI generation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # Run the server
    # 'main:app' refers to this file (main.py) and the FastAPI instance (app)
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)