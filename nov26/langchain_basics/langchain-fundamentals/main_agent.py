from deepagents import create_deep_agent
from model import llm
from financial_sub_agent import financial_analyst
from compliance_agent import complaince_analyst

agent = create_deep_agent(
    model=llm,
    subagents=[
        financial_analyst,
        complaince_analyst
    ],
    system_prompt="""
    you are a procuremnt manager

    Delegate financial analysis to financial-analyst subagent

    Review the findings and provide a managemet sumary
    """
)


result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": """
            We need to purchase laptops

            Recommend the most suitable vendor
"""
        }
    ]
})
print(result["messages"][-1].text)