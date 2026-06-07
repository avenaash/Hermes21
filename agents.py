from crewai import Agent, LLM
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Gemini with correct provider
llm = LLM(
    model="gemini/gemini-2.5-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Agent 1: Research Analyst
researcher = Agent(
    role="Senior Research Analyst",
    goal="Find accurate, up-to-date information on any given topic",
    backstory="You're a meticulous researcher with 10 years of experience. You verify facts, cite sources, and never hallucinate.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Agent 2: Content Strategist
strategist = Agent(
    role="Content Strategist",
    goal="Plan engaging content structures that resonate with target audiences",
    backstory="You specialize in turning research into compelling narratives. You know what makes content go viral.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Agent 3: Writer
writer = Agent(
    role="Creative Writer",
    goal="Write engaging, human-sounding content that doesn't feel like AI",
    backstory="You're a professional content writer who specializes in conversational, authentic writing. You avoid jargon and keep readers engaged.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Agent 4: Editor/Critic
editor = Agent(
    role="Editor & Critic",
    goal="Review content for quality, accuracy, and engagement",
    backstory="You're a strict editor who catches mistakes, improves flow, and ensures the content meets high standards.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)
