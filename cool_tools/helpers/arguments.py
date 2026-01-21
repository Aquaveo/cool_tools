from xms.tool_core import Argument


def get_argument_value(arguments: list[Argument], name: str):
    """Get the value of an argument by name.

    Args:
        arguments (list[Argument]): The list of arguments.
        name (str): The name of the argument to find.

    Returns:
        The value of the argument if found, else None.
    """
    for arg in arguments:
        if arg.name == name:
            return arg.value
    return None