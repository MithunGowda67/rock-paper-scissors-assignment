def tool(func):
    """
    Decorator to mark a function as an ADK tool.
    """
    func.is_tool = True
    return func