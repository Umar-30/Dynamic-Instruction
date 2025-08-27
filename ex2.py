# Requirement: Build a dynamic instructions system for an airline booking agent that customizes responses based on 
# seat_preference and travel_experience.

# Window + First-time: Explain window benefits, mention scenic views, reassure about flight experience 
# Middle + Frequent: Acknowledge the compromise, suggest strategies, offer alternatives 
# Any + Premium: Highlight luxury options, upgrades, priority boarding

# Context Fields: seat_preference (window/aisle/middle/any), travel_experience
#  (first_time/occasional/frequent/premium)

import asyncio
from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import rich

class User_type(BaseModel):
    name: str  # passenger name
    seat_preference: str  # window, aisle, middle, any
    travel_experience: str  # first_time, occasional, frequent, premium

# make instance
passengerOne = User_type(
    name="Shakeel Rajpoot",
    seat_preference="window",
    travel_experience="first_time"
)

#  dynamic instruction use with if, elif
async def my_dynamic_instruction(ctx: RunContextWrapper[User_type], agent: Agent):
    if ctx.context.seat_preference == 'window' and ctx.context.travel_experience == 'first_time':
        return """
            Explain window benefits, mention scenic views, reassure about flight experience.
        """
    elif ctx.context.seat_preference == 'middle' and ctx.context.travel_experience == 'frequent':
        return """
            Acknowledge the compromise, suggest strategies, offer alternatives.
        """
    elif ctx.context.travel_experience == 'premium' and ctx.context.seat_preference == 'any':
        return """
            Highlight luxury options, upgrades, priority boarding.
        """
    else:
        return """
            Provide general information about seat options and travel tips.
        """
    
booking_agent = Agent(
    name="Smart Agent",
    instructions=my_dynamic_instruction,    
)

async def main():
    with trace("Learn Dynamic Instruction"):
        result = await Runner.run(
            booking_agent,
            "What are the benefits of my seat choice?",
            run_config=config,
            context=passengerOne # local context
            )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())