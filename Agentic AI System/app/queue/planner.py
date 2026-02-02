def plan_task(task: str):
    """
    Breaks a complex task into steps
    """
    return [
        {"step": 1, "agent": "retriever", "task": "Fetch data"},
        {"step": 2, "agent": "analyzer", "task": "Analyze data"},
        {"step": 3, "agent": "writer", "task": "Generate report"}
    ]
