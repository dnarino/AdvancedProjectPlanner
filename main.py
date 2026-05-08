from crewai import LLM
import warnings
warnings.filterwarnings('ignore')
#load environment variables
import os
import yaml
from crewai import Agent, Task, Crew
from typing import List
from pydantic import BaseModel, Field


#set openAi model
llm =LLM(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY")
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
    required_resources:list=Field(...,description="List of resources needed to complete the task")
class Milestone(BaseModel):
    milestone_name:str=Field(...,description="Name of the milestone")
    tasks:List[str]=Field(...,description="List of task that is needed to achive the milestone")
class ProjectPlan(BaseModel):
    task:List[TaskEstimate]
    Milestone:List[Milestone]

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
    agent=resource_allocation_agent
)

