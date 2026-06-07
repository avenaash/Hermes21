from crewai import Crew, Process
from agents import researcher, strategist, writer, editor
from tasks import create_research_task, create_strategy_task, create_writing_task, create_editing_task
import os
from dotenv import load_dotenv

load_dotenv()

def create_content(topic):
    print(f"🚀 Starting content creation for: {topic}\n")
    
    # Create tasks with dynamic outputs
    research_task = create_research_task(researcher, topic)
    
    # Note: In CrewAI v1.5+, tasks can reference previous task outputs
    # For simplicity, we'll run sequentially
    
    # Assemble the crew
    content_crew = Crew(
        agents=[researcher, strategist, writer, editor],
        tasks=[research_task],  # We'll add more dynamically
        process=Process.sequential,
        verbose=True
    )
    
    # Execute research
    print("📚 Step 1: Researching...")
    research_result = content_crew.kickoff()
    
    # Create remaining tasks with the research output
    strategy_task = create_strategy_task(strategist, research_result)
    writing_task = create_writing_task(writer, "Waiting for strategy...")
    editing_task = create_editing_task(editor, "Waiting for draft...")
    
    # Rebuild crew with all tasks
    full_crew = Crew(
        agents=[researcher, strategist, writer, editor],
        tasks=[research_task, strategy_task, writing_task, editing_task],
        process=Process.sequential,
        verbose=True
    )
    
    # Execute full pipeline
    print("📝 Step 2: Strategizing...")
    print("✍️ Step 3: Writing...")
    print("✅ Step 4: Editing...")
    
    final_result = full_crew.kickoff()
    
    # Save the output
    output_file = f"output_{topic.replace(' ', '_')}.md"
    with open(output_file, "w") as f:
        f.write(str(final_result))
    
    print(f"\n🎉 Content created! Saved to {output_file}")
    return final_result

if __name__ == "__main__":
    topic = input("Enter a topic for content creation: ")
    create_content(topic)
