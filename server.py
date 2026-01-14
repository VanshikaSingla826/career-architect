from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from crewai import Crew, Process
from agents import JobApplicationAgents
from tasks import JobApplicationTasks
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the HTML file at the root URL
@app.get("/")
def read_root():
    return FileResponse('index.html')

class JobRequest(BaseModel):
    role: str
    location: str
    experience: str
    keywords: str
    resume_text: str

@app.post("/search-jobs")
def run_crew(criteria: JobRequest):
    agents_class = JobApplicationAgents()
    tasks_class = JobApplicationTasks()
    
    researcher = agents_class.job_researcher_agent()
    resume_strat = agents_class.resume_strategist_agent()
    architect = agents_class.portfolio_architect_agent()
    cover_letter = agents_class.cover_letter_writer_agent()
    coach = agents_class.interview_prep_agent()

    job_criteria = {
        "role": criteria.role,
        "location": criteria.location,
        "experience": criteria.experience,
        "keywords": criteria.keywords
    }

    t_research = tasks_class.research_jobs_task(researcher, job_criteria)
    t_resume = tasks_class.tailor_resume_task(resume_strat, criteria.resume_text)
    t_project = tasks_class.design_project_task(architect)
    t_cover = tasks_class.write_cover_letter_task(cover_letter)
    t_interview = tasks_class.prepare_interview_task(coach)

    t_resume.context = [t_research, t_project] 
    t_project.context = [t_research]
    t_cover.context = [t_research, t_resume]
    t_interview.context = [t_research, t_resume]

    crew = Crew(
        agents=[researcher, architect, resume_strat, cover_letter, coach],
        tasks=[t_research, t_project, t_resume, t_cover, t_interview],
        process=Process.sequential,
        verbose=True
    )

    crew.kickoff()
    
    full_report = f"""
OFFICIAL CAREER STRATEGY REPORT
==================================================

[PHASE 1] MARKET ANALYSIS & JOB TARGETS
--------------------------------------------------
{t_research.output}


[PHASE 2] FULL MODEL RESUME
--------------------------------------------------
[RESUME_START]
{t_resume.output}
[RESUME_END]


[PHASE 3] TECHNICAL PORTFOLIO PROPOSAL
--------------------------------------------------
{t_project.output}


[PHASE 4] OUTREACH / COVER LETTER
--------------------------------------------------
{t_cover.output}


[PHASE 5] INTERVIEW PREPARATION GUIDE
--------------------------------------------------
{t_interview.output}

==================================================
End of Report.
    """

    return {"success": True, "result": full_report}