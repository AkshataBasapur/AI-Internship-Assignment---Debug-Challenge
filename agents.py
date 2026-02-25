import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tools import read_financial_pdf

load_dotenv()

llm = LLM(
    model=os.getenv("OPENAI_MODEL", "gpt-4o"),
    temperature=0.2
)

# Financial Analyst Agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze uploaded financial documents and provide evidence-based insights strictly grounded in document content.",
    verbose=True,
    backstory=(
        "You are a CFA-certified financial analyst specializing in corporate earnings reports, "
        "cash flow analysis, and financial risk evaluation. "
        "You must rely only on information present in the uploaded document."
    ),
    tools=[read_financial_pdf],
    llm=llm,
    max_iter=3,
    allow_delegation=False
)

# Document Verifier Agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify whether the uploaded document is a valid financial report.",
    verbose=True,
    backstory="You specialize in identifying earnings reports, balance sheets, and corporate filings.",
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

# Risk Assessment Agent
risk_assessor = Agent(
    role="Financial Risk Assessment Specialist",
    goal="Identify financial and operational risks mentioned in the document.",
    verbose=True,
    backstory="You specialize in financial risk modeling and corporate stress analysis.",
    llm=llm,
    max_iter=2,
    allow_delegation=False
)