from crewai import LLM
import warnings
warnings.filterwarnings('ignore')
#load environment variables
from dotenv import load_env
import os
import yaml
from crewai import Agent, Task, Crew


#set openAi model
llm =LLM(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)
#Loading Task and Agents
configs={}
files={
    'agents':'config/agents.yaml',
    'tasks':'config/tasks.yaml'
 }


