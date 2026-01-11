from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import query_movie

app = FastAPI(title="Movie Info API")

# Request body schema
class MovieQuery(BaseModel):
    query: str

# Response schema
class MovieResponse(BaseModel):
    success: bool
    response: str

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok"}

@app.post("/movie", response_model=MovieResponse)
def get_movie(request: MovieQuery):
    """
    Query the movie agent with a user question.
    Example: {"query": "Tell me about Inception"}
    """
    try:
        result = query_movie(request.query)
        return MovieResponse(success=True, response=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)