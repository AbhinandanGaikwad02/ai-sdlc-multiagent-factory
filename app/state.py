# app/state.py
from typing import TypedDict, Optional

class PipelineState(TypedDict):
    """
    The universal data storage object passed sequentially 
    across all 5 agents in the automated SDLC graph.
    """
    # Phase 1: User Request Input
    requirements: str
    
    # Phase 2: Core Artifact Generations
    user_stories: str
    design_docs: str
    
    # Phase 3: Human Gatekeeper Validation Check
    approved_by_human: bool
    human_feedback: Optional[str]
    
    # Phase 4 & 5: Downstream Code & Executions
    source_code: str
    test_cases: str
    test_report: str
