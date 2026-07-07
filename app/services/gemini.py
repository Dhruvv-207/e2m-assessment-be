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
    
    # Use gemini-2.5-flash for fast and cost-effective structured responses
    model_name = "gemini-2.5-flash"
    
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
            raise ValueError("Empty response received from Gemini API.")
            
        return MatchResponse.model_validate_json(response.text)
        
    except Exception as e:
        raise RuntimeError(f"Error communicating with Gemini API: {str(e)}")
