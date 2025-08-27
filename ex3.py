# Requirement: Build a dynamic instructions system for a travel planning agent that customizes recommendations
#  based on trip_type and traveler_profile.

# Adventure + Solo: Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for
# meeting people.

# Cultural + Family: Focus on educational attractions, kid-friendly museums, interactive experiences, family
# accommodations.

# Business + Executive: Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges.
# medical_student/doctor

import asyncio
from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config   
import rich


class Trip_type(BaseModel):
    name: str  # traveler name
    trip_type: str  # adventure, cultural, business
    traveler_profile: str  # solo, family, executive

# make instance
traveler = Trip_type(
    name="Shahzen Rajpoot",
    trip_type="adventure",
    traveler_profile="solo"
)

#  dynamic instruction use with if, elif
async def my_dynamic_instruction(ctx: RunContextWrapper[Trip_type], agent: Agent):
    trip = ctx.context.trip_type.lower()
    profile = ctx.context.traveler_profile.lower()
    if ctx.context.trip_type == 'adventure' and ctx.context.traveler_profile == 'solo':
        return """
            Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people.
        """
    elif ctx.context.trip_type == 'cultural' and ctx.context.traveler_profile == 'family':
        return """
            Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations.
        """
    elif ctx.context.trip_type == 'business' and ctx.context.traveler_profile == 'executive':
        return """
            Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges.
        """
    else:
        return """
            Provide general travel recommendations based on popular destinations and activities.
        """
    

travel_agent = Agent(
    name="Smart Agent", 
    instructions=my_dynamic_instruction,
)

async def main():
    with trace("Learn Dynamic Instruction"):
        result = await Runner.run(
            travel_agent,
            "What are the best activities for my trip?",
            run_config=config,
            context=traveler # local context
            )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())