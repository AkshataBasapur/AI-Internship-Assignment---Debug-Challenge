from crewai import Task
from agents import financial_analyst

analyze_financial_document = Task(
    description="""
    Analyze the uploaded financial document located at {file_path}.

    Extract:
    - Revenue trends
    - Net income
    - Operating margin
    - Cash flow performance
    - Debt levels
    - Key risk factors mentioned

    Provide:
    1. Executive summary
    2. Financial highlights
    3. Risk assessment
    4. Evidence-based investment outlook

    Use ONLY the information available in the document.
    Do NOT fabricate data.
    """,

    expected_output="""
    Executive Summary:

    Financial Highlights:
    - Revenue:
    - Net Income:
    - Operating Margin:

    Risk Assessment:

    Investment Outlook:
    """,

    agent=financial_analyst
)