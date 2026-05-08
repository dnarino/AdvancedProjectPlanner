import warnings
warnings.filterwarnings('ignore')
#load environment variables
from dotenv import load_env
import os
import yaml
from crewai import Agent, Task, Crew

def main():
    os.environ['OPENAI_MODEL_NAME']= 'gpt-4o-mini'

if __name__ == "__main__":
    main()
