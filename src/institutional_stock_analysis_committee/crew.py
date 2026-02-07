import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerplyWebSearchTool
)





@CrewBase
class InstitutionalStockAnalysisCommitteeCrew:
    """InstitutionalStockAnalysisCommittee crew"""

    
    @agent
    def senior_geopolitical_strategist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["senior_geopolitical_strategist"],
            
            
            tools=[				SerplyWebSearchTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def chief_macroeconomist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["chief_macroeconomist"],
            
            
            tools=[				SerplyWebSearchTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def forensic_accountant(self) -> Agent:
        
        return Agent(
            config=self.agents_config["forensic_accountant"],
            
            
            tools=[				SerplyWebSearchTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def competitive_intelligence_officer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["competitive_intelligence_officer"],
            
            
            tools=[				SerplyWebSearchTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def chief_investment_officer_cio(self) -> Agent:
        
        return Agent(
            config=self.agents_config["chief_investment_officer_cio"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def conduct_geopolitical_risk_assessment(self) -> Task:
        return Task(
            config=self.tasks_config["conduct_geopolitical_risk_assessment"],
            markdown=False,
            
            
        )
    
    @task
    def analyze_macroeconomic_impact(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_macroeconomic_impact"],
            markdown=False,
            
            
        )
    
    @task
    def perform_financial_deep_dive(self) -> Task:
        return Task(
            config=self.tasks_config["perform_financial_deep_dive"],
            markdown=False,
            
            
        )
    
    @task
    def analyze_competitive_landscape(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_competitive_landscape"],
            markdown=False,
            
            
        )
    
    @task
    def create_investment_dossier(self) -> Task:
        return Task(
            config=self.tasks_config["create_investment_dossier"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the InstitutionalStockAnalysisCommittee crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


