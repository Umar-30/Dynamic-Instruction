# Requirement: Create a dynamic instructions system for a medical consultation agent that adapts based on user_type.

# Patient: Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring.
# Medical Student: Use moderate medical terminology with explanations. Include learning opportunities. 
# Doctor: Use full medical terminology, abbreviations, and clinical language. Be concise and professional.

import asyncio
from agents import Agent, RunContextWrapper,Runner, trace
from pydantic import BaseModel
from connection import config
import rich

class User_type(BaseModel):
    name: str  # patient, medical_student, doctor
    medical_condition: str  # e.g., diabetes, hypertension, etc.

# make instence 
personOne = User_type(
    name="Shahzen",
    medical_condition="Medical Student"
    )
#  dynamic instruction use with if, elif 
async def my_dynamic_instruction(ctx: RunContextWrapper[User_type], agent: Agent):
    if ctx.context.medical_condition == 'Patient':
        return"""
            Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring.
        """
    elif ctx.context.medical_condition == "Medical Student":
        return"""
            Use moderate medical terminology with explanations. Include learning opportunities.
        """
    elif ctx.context.medical_condition == "Doctor":
        return"""
           Use full medical terminology, abbreviations, and clinical language. Be concise and professional. 
        """
    
personal_agent = Agent(
    name="Smart Agent",
    instructions=my_dynamic_instruction,    
)

async def main():
    with trace("Learn Dynamic Instruction"):
        result = await Runner.run(
            personal_agent,
            "what cause of heigh blood presure?",
            run_config=config,
            context=personOne # local context
            )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())