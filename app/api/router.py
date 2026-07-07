from fastapi import APIRouter, File, UploadFile, Form, HTTPException, status
from typing import Optional
from app.schemas.match import MatchResponse
from app.services.parser import extract_text_from_pdf
from app.services.gemini import analyze_resume_and_jd

router = APIRouter(prefix="/api")

@router.post("/match", response_model=MatchResponse)
async def match_resume_to_jd(
    jd_text: str = Form(..., description="The job description text to match against"),
    resume_text: Optional[str] = Form(None, description="The resume text if copy-pasted"),
    resume_file: Optional[UploadFile] = File(None, description="The resume PDF file")
):
    """
    Compares a candidate's resume (PDF upload or pasted text) against a Job Description,
    extracts skills, calculates a match score, and generates improvement suggestions.
    """
    final_resume_text = ""
    
    # 1. Extract Resume Text
    if resume_file:
        # Check if the file uploaded is actually a PDF
        if not resume_file.filename.lower().endswith('.pdf'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file format. Only PDF files are supported for upload."
            )
        try:
            pdf_bytes = await resume_file.read()
            final_resume_text = extract_text_from_pdf(pdf_bytes)
            if not final_resume_text.strip():
                raise ValueError("The uploaded PDF file appears to be empty or unscannable.")
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Failed to process the PDF: {str(e)}"
            )
    elif resume_text and resume_text.strip():
        final_resume_text = resume_text.strip()
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide a resume by either uploading a PDF file or pasting the resume text."
        )

    # 2. Validate JD Text
    if not jd_text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Job description text cannot be empty."
        )

    # 3. Perform AI Matching Analysis
    try:
        analysis_result = analyze_resume_and_jd(final_resume_text, jd_text)
        return analysis_result
    except ValueError as ve:
        # e.g., missing API key
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ve)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during AI analysis: {str(e)}"
        )

@router.get("/health")
def health_check():
    """
    Simple check to confirm the API is running.
    """
    return {"status": "healthy"}
