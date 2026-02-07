from crewai import Task

def create_tasks(topic, planner, researcher, writer):
    return [
        Task(
            description=f"Break the topic '{topic}' into logical subtopics",
            expected_output="A numbered list of clear and logical subtopics",
            agent=planner
        ),
        Task(
            description="Research each subtopic using reliable sources",
            expected_output="Well-researched bullet points with factual information",
            agent=researcher
        ),
        Task(
            description="Write a detailed and structured research report",
            expected_output="A clean, well-structured research article with headings",
            agent=writer
        )
    ]