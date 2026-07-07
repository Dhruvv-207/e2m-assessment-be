from pydantic import BaseModel, Field
from typing import List

class SkillItem(BaseModel):
    name: str = Field(..., description="Name of the skill, e.g., Python, React, Project Management")
    category: str = Field(..., description="Category of the skill, e.g., Technical, Soft Skill, Tool/Platform")

class MatchResponse(BaseModel):
    score: int = Field(..., description="Match score between 0 and 100", ge=0, le=100)
    matched_skills: List[SkillItem] = Field(..., description="Skills found in both the resume and the job description")
    missing_skills: List[SkillItem] = Field(..., description="Critical or important skills present in the job description but missing or weak in the resume")
    explanation: str = Field(..., description="Detailed narrative explanation of the match, highlighting strengths and major gaps")
    suggestions: List[str] = Field(..., description="Actionable recommendations on how the candidate can improve their resume for this specific job description")
