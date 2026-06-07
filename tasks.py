from crewai import Task

def create_research_task(agent, topic):
    return Task(
        description=f"""
        Research the following topic thoroughly: {topic}
        
        Your research should include:
        1. Key facts and statistics (cite your sources)
        2. Current trends and developments (2025-2026)
        3. Different perspectives on the topic
        4. Common questions people have about this topic
        
        Return a structured research brief with clear sections.
        """,
        expected_output="A detailed research brief with sourced information, formatted in markdown.",
        agent=agent
    )

def create_strategy_task(agent, research_output):
    return Task(
        description=f"""
        Based on this research: {research_output}
        
        Create a content strategy that includes:
        1. Target audience description
        2. Recommended content angle (educational, entertaining, or inspiring)
        3. Outline with 5-7 main sections
        4. Tone and voice guidelines
        5. Key takeaways for readers
        
        Make sure the strategy is practical and actionable.
        """,
        expected_output="A content strategy document with outline and guidelines in markdown format.",
        agent=agent
    )

def create_writing_task(agent, strategy_output):
    return Task(
        description=f"""
        Using this content strategy: {strategy_output}
        
        Write a complete blog post (800-1200 words) that:
        1. Has an engaging title and introduction
        2. Follows the outline provided
        3. Uses a conversational, human-like tone
        4. Includes examples and practical tips
        5. Ends with a strong conclusion and call-to-action
        
        Make this sound like a human wrote it, not an AI.
        """,
        expected_output="A complete blog post in markdown format, ready to publish.",
        agent=agent
    )

def create_editing_task(agent, draft_output):
    return Task(
        description=f"""
        Review and improve this draft: {draft_output}
        
        Check for:
        1. Grammar and spelling errors (fix them)
        2. Awkward phrasing or unclear sentences
        3. Logical flow between sections
        4. Engaging hooks and smooth transitions
        5. Overall readability (aim for 8th-10th grade level)
        
        Return the FINAL polished version with all improvements made.
        """,
        expected_output="The final, polished blog post ready for publication.",
        agent=agent
    )
