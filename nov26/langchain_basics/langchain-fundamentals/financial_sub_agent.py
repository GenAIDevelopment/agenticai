from deepagents import create_deep_agent
from tools import get_vendor_quotations
from model import llm


financial_analyst = {
    "name": "financial-analyst",
    "description": """
    Evaluate vendor quotations
    compare prices and identify potential cost savings
    """,
    "system_prompt": """
    You are a financial analyst

    Retrieve vendor quotations using tools.
    Compare their commerical costs
    Return concise financial findings.

    Never invent quotation values
    """,
    "tools": [ get_vendor_quotations ], 
    "model": llm


}