import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerperDevTool
)






@CrewBase
class TravelPlanningAssistantCrew:
    """TravelPlanningAssistant crew"""

    
    @agent
    def travel_attractions_research_specialist(self) -> Agent:

        
        return Agent(
            config=self.agents_config["travel_attractions_research_specialist"],
            
            
            tools=[
				SerperDevTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="claude-sonnet-4-5-20250929",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def travel_itinerary_planning_specialist(self) -> Agent:

        
        return Agent(
            config=self.agents_config["travel_itinerary_planning_specialist"],
            
            
            tools=[
				SerperDevTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="claude-sonnet-4-5-20250929",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def research_attractions_and_costs(self) -> Task:
        return Task(
            config=self.tasks_config["research_attractions_and_costs"],
            markdown=False,
            
            
        )
    
    @task
    def create_travel_itinerary_plan(self) -> Task:
        return Task(
            config=self.tasks_config["create_travel_itinerary_plan"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the TravelPlanningAssistant crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )

    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)
