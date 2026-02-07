from crewai import Crew, Process
from tasks import create_tasks
from agents import planner, researcher, writer

if __name__ == "__main__":
    topic = "Impact of AI in Healthcare"

    crew = Crew(
        agents=[planner, researcher, writer],
        tasks=create_tasks(topic, planner, researcher, writer),
        process=Process.sequential,
        verbose=True,
        enable_metrics=False
    )

    result = crew.kickoff()

    print("\n" + "=" * 80)
    print("FINAL OUTPUT")
    print("=" * 80)
    print(result)