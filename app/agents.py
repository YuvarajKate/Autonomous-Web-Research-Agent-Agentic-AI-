from crewai import Agent
from langchain_openai import ChatOpenAI
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in environment variables")

def groq_llm():
    return ChatOpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        max_tokens=1800
    )

planner = Agent(
    role="Research Planner",
    goal="Break complex topics into structured subtopics",
    backstory="You are an expert research planner.",
    llm=groq_llm(),
    allow_delegation=True,
    verbose=True
)

researcher = Agent(
    role="Web Researcher",
    goal="Research each subtopic with accurate and reliable information",
    backstory="You are a skilled online researcher.",
    llm=groq_llm(),
    allow_delegation=False,
    verbose=True
)

writer = Agent(
    role="Research Writer",
    goal="Write a clean, structured, and well-articulated research report",
    backstory="You are a professional technical writer.",
    llm=groq_llm(),
    allow_delegation=False,
    verbose=True
)