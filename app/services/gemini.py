from google import genai
from google.genai import types
from app.config import settings
from app.schemas.match import MatchResponse

def analyze_resume_and_jd(resume_text: str, jd_text: str) -> MatchResponse:
    """
    Analyzes the resume and JD text using the Gemini API and returns a structured MatchResponse.
    """
    if not settings.GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is not configured. Please create a .env file "
            "inside the e2m-assessment-be directory and set GEMINI_API_KEY=your_key"
        )
    
    # Initialize the Gemini GenAI client
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    
    prompt = f"""
You are an expert technical recruiter and AI talent matcher.
Analyze the following candidate's Resume and the Job Description (JD) to evaluate the match.

RESUME:
\"\"\"
{resume_text}
\"\"\"

JOB DESCRIPTION:
\"\"\"
{jd_text}
\"\"\"

Perform the following:
1. Extract skills from both the Resume and the JD. Categorize them (e.g., Technical, Soft Skill, or Tool/Platform).
2. Identify "matched" skills: skills present in both the resume and the JD.
3. Identify "missing" skills: critical or important skills present in the JD but not found or very weak in the resume.
4. Calculate a match score between 0 and 100 based on the overlap of must-have skills, nice-to-have skills, and overall semantic alignment.
5. Provide a detailed narrative explanation highlighting the candidate's strengths and major gaps.
6. Provide concrete, actionable suggestions for improving the resume to match the JD better.
"""

    # List of models to try in sequence if a rate limit or error is hit
    models_to_try = ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-2.5-pro", "gemini-1.5-pro"]
    last_error = None
    
    for model_name in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=MatchResponse,
                    temperature=0.2,
                )
            )
            
            # Parse the JSON string output into the MatchResponse Pydantic model
            if not response.text:
                raise ValueError(f"Empty response received from {model_name}.")
                
            return MatchResponse.model_validate_json(response.text)
            
        except Exception as e:
            last_error = e
            # Print log warning (will show in Vercel function logs)
            print(f"Fallback warning: Model {model_name} failed. Error: {str(e)}. Retrying with next model...")
            continue
            
    raise RuntimeError(f"All Gemini models exhausted. Last error: {str(last_error)}")
