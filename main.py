from crewai import LLM
import warnings
warnings.filterwarnings('ignore')
#load environment variables
import os
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"
import yaml
from crewai import Agent, Task, Crew
from typing import List
from pydantic import BaseModel, Field


from dotenv import load_dotenv
load_dotenv()

#set openAi model
llm =LLM(
    #model="openai/gpt-4o-mini",
    #api_key=os.getenv("OPENAI_API_KEY")
    model="openai/deepseek-ai/deepseek-v4-pro",
    api_key=os.getenv("NVIDIA_API_KEY"),
    base_url="https://integrate.api.nvidia.com/v1"
)
#Loading Task and Agents

files={
    'agents':'config/agents.yaml',
    'tasks':'config/tasks.yaml'
 }
configs={}
for config_type, file_path in files.items():
    with open(file_path,'r') as file:
        configs[config_type] = yaml.safe_load(file)

# Assign loaded configurations to specific variables
agents_config =configs['agents']
tasks_config =configs['tasks']

#creating pydantic models 
class TaskEstimate(BaseModel):
    task_name:str=Field(..., description="Name of the Task")
    estimated_time_hours:float=Field(...,description="Estimated hours to complete a tasks")
    required_resources:List[str]=Field(...,description="List of resources needed to complete the task")
class Milestone(BaseModel):
    milestone_name:str=Field(...,description="Name of the milestone")
    tasks:List[str]=Field(...,description="List of task that is needed to achive the milestone")
class ProjectPlan(BaseModel):
    tasks:List[TaskEstimate]
    milestones:List[Milestone]

# add Agents
project_planning_agent = Agent(
    config=agents_config['project_planning_agent']
)
estimation_agent=Agent(
    config=agents_config['estimation_agent']
)

resource_allocation_agent =Agent(
    config=agents_config['resource_allocation_agent']
)

#add Tasks
task_breakdown=Task(
    config=tasks_config['task_breakdown'],
    agent=project_planning_agent
)
time_resource_estimation=Task(
    config=tasks_config['time_resource_estimation'],
    agent=estimation_agent
)

resource_allocation=Task(
    config=tasks_config['resource_allocation'],
    agent=resource_allocation_agent,
    output_pydantic=ProjectPlan
)

#Creating the Crew
crew = Crew(
    agents=[
        project_planning_agent,
        estimation_agent,
        resource_allocation_agent
    ],
    tasks=[
        task_breakdown,
        time_resource_estimation,
        resource_allocation,
    ],
    verbose=True,

)

#defining variables
project = 'Website'
industry = 'Technology'
project_objectives = 'Create a website for a small business'
team_members = """
- John Doe (Project Manager)
- Jane Doe (Software Engineer)
- Bob Smith (Designer)
- Alice Johnson (QA Engineer)
- Tom Brown (QA Engineer)
"""
project_requirements = """
- Create a responsive design that works well on desktop tablets and mobile devices
- Implement a modern material design (google) guidelines, visually appealing user interface with a clean look
- Develop a user-friendly navigation system with intuitive menu structure
- Include an "About Us" page highlighting the company's history and values
- Design a "Services" page showcasing the business's offerings with descriptions
- Create a "Contact Us" page with a form and integrated map for communication
- Implement a blog section for sharing industry news and company updates
- Ensure fast loading times and optimize for search engines (SEO)
- Integrate social media links and sharing capabilities
- Include a testimonials section to showcase customer feedback and build trust
"""

#The given Python dict
inputs={
    'project_type': project,
    'project_objectives': project_objectives,
    'industry': industry,
    'team_members': team_members,
    'project_requirements': project_requirements
} 

#Run the Crew

result= crew.kickoff(
    inputs=inputs
)

#adding metrics and costs
import pandas as pd
costs = (0.150 * crew.usage_metrics.prompt_tokens + 0.600 * crew.usage_metrics.completion_tokens) / 1_000_000
print(f"Total costs: ${costs:.4f}")

# Convert UsageMetrics instance to a DataFrame
df_usage_metrics = pd.DataFrame([crew.usage_metrics.dict()])
print("---------------------------------------------------")
print(df_usage_metrics)
# Print the final raw output
tasks = result.pydantic.dict()['tasks']
df_tasks = pd.DataFrame(tasks)

print("\n=== TASK DETAILS ===")
print(df_tasks.to_string())

milestones = result.pydantic.dict()['milestones']
df_milestones = pd.DataFrame(milestones)

print("\n=== MILESTONE DETAILS ===")
print(df_milestones.to_string())