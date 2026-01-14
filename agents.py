from crewai import Agent, LLM
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
import os
from dotenv import load_dotenv

load_dotenv()

# We use the 70B model because it is the "Smartest" available on Groq.
llm = LLM(
    model="groq/llama-3.3-70b-versatile", 
    api_key=os.getenv("GROQ_API_KEY")
)

search_tool = SerperDevTool(api_key=os.getenv("SERPER_API_KEY"))
scrape_tool = ScrapeWebsiteTool()

class JobApplicationAgents:
    
    def job_researcher_agent(self):
        return Agent(
            role='Job Research Specialist',
            goal='Find ONE perfect job posting matching the criteria.',
            backstory='You are a recruiter who values quality over quantity. You find the single best match.',
            tools=[search_tool, scrape_tool],
            llm=llm,
            verbose=True
        )
    
    def resume_strategist_agent(self):
        return Agent(
            role='Resume Optimization Specialist',
            goal='Tailor the resume to match the specific job found.',
            backstory='You are an expert at beating ATS systems with keyword optimization.',
            llm=llm,
            verbose=True
        )
    
    def portfolio_architect_agent(self):
        return Agent(
            role='Portfolio Architect',
            goal='Design a specific "Weekend Project" to bridge the skill gap.',
            backstory='You believe in "Show, Don\'t Tell". You design mini-projects (like "Build a Redis Clone") to prove skills.',
            llm=llm,
            verbose=True
        )
    
    def cover_letter_writer_agent(self):
        return Agent(
            role='Cover Letter Expert',
            goal='Write a short, punchy cover letter.',
            backstory='You write letters that get read, avoiding corporate fluff.',
            llm=llm,
            verbose=True
        )
    
    def interview_prep_agent(self):
        return Agent(
            role='Interview Coach',
            goal='Generate technical interview questions.',
            backstory='You ask the hard technical questions candidates are afraid of.',
            llm=llm,
            verbose=True
        )