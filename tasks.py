from crewai import Task

class JobApplicationTasks:
    
    def research_jobs_task(self, agent, job_criteria):
        return Task(
            description=f"""
            Search for the top 3 job opportunities based on:
            - Role: {job_criteria.get('role')}
            - Location: {job_criteria.get('location')}
            - Experience: {job_criteria.get('experience')}
            - Keywords: {job_criteria.get('keywords')}
            
            For each job, you MUST provide:
            1. Job Title & Company
            2. Application Link (if found)
            3. **Minimum Requirements** (Strict list: Years of Exp, Degree, Specific Tools)
            4. **Nice-to-Have Skills** (Bonus points)
            """,
            agent=agent,
            expected_output="A list of 3 jobs with clear Minimum Requirements for each."
        )

    def tailor_resume_task(self, agent, current_resume):
        return Task(
            description=f"""
            Select the best matching job from the Research task.
            Then, write a **COMPLETE MODEL RESUME** for the candidate targeting this job.
            
            The Resume MUST follow this structure:
            1. **Professional Summary** (Optimized for the job)
            2. **Technical Skills** (Grouped by Languages, Frameworks, Tools)
            3. **Work Experience** (Rewrite the user's experience to sound high-impact. Use STAR method.)
            4. **Projects** (Include the 'Weekend Project' designed by the Architect as a real entry)
            5. **Certifications & Education** (If not provided, suggest 2 industry-standard certifications relevant to this role).
            
            Current User Data: {current_resume}
            """,
            agent=agent,
            expected_output="A complete, professional Model Resume formatted in Markdown."
        )

    def design_project_task(self, agent):
        return Task(
            description="""
            Design a "Weekend Project" the candidate can build.
            This project WILL BE INCLUDED in the generated resume, so make it sound professional.
            
            Provide:
            1. Project Title
            2. Tech Stack used
            3. 3-4 Bullet points describing the architecture and features (Resume-ready language).
            """,
            agent=agent,
            expected_output="A mini-project specification ready for the resume."
        )
    
    def write_cover_letter_task(self, agent):
        return Task(
            description="Write a professional cover letter for the selected job.",
            agent=agent,
            expected_output="A complete cover letter."
        )
    
    def prepare_interview_task(self, agent):
        return Task(
            description="Generate 5 technical and 5 behavioral interview questions with ideal answers.",
            agent=agent,
            expected_output="Interview Prep Guide."
        )