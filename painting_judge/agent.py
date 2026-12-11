from google.adk.agents.llm_agent import LlmAgent
import os
from google.adk.models.lite_llm import LiteLlm
from .critics import critic_agent
from .painter import painter_agent
from google.adk.agents import SequentialAgent, LoopAgent
#Sakuko runs first, then Shinori gives the feedback and the loop continues until Shinori thinks it's good enough
current_directory = os.path.dirname(os.path.abspath(__file__)) #Locate current directory contain the python file 
file_path = os.path.join(current_directory, ".env")
with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()
api_k = content.split("=")[1].strip()
#Standardize method to call and apply APIs between each models
agent_model = LiteLlm(
    model= "openai/jwwqblcgkizlhxjjbkcp",
    api_base="https://api.lehmus-ai.oulu.fi/v1",
    api_key=api_k
)
painting_process_agent = SequentialAgent(name="DrawingPipeline", sub_agents=[painter_agent, critic_agent])
painting_loop_agent = LoopAgent(name="LoopingAgent", sub_agents=[painting_process_agent], max_iterations=30)

root_agent = painting_loop_agent
