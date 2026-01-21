# 1. Standard Python modules
import time

# 2. Third party modules

# 3. Aquaveo modules
from xms.tool_core import Tool

# 4. Local modules
from xms.cool_tools.helpers.arguments import get_argument_value

class PrintCoolMessageTool(Tool):
    """A tool that prints a cool message to the XMS log."""

    def __init__(self):
        """Constructor."""
        super().__init__(name="Print a Cool Message")

    def initial_arguments(self):
        """Define initial arguments for the tool.

        Returns:
            List[Argument]: The list of initial arguments.
        """
        # Set up the dialog arguments
        args = [
            self.string_argument(
                name="Cool Message",
                description="The coolest message you can think of",
                value="Hello, XMS. This is a cool message!",
            )
        ]
        return args

    def run(self, arguments):
        """Run the tool."""
        self.logger.info("Let's see if your message is cool enough...")
        message = get_argument_value(arguments, "Cool Message")

        # Pause for dramatic effect
        time.sleep(2)

        if "cool" in message.lower():
            self.logger.info(f"Cool message received: {message}")
        else:
            self.fail(f"That message is not cool enough. It needs to be at least 20% cooler.")


def main():
     """Main function, for testing."""
     import os
     from xms.tool_gui.tool_dialog import ToolDialog
     from xms.guipy.dialogs.xms_parent_dlg import ensure_qapplication_exists
     from xms.tool.utilities.file_utils import get_test_files_path

     ensure_qapplication_exists()
     tool = PrintCoolMessageTool()
     arguments = tool.initial_arguments()
     tool_dialog = ToolDialog(None, tool, arguments, 'Print a Cool Message')
     if tool_dialog.exec():
         tool.run_tool(tool_dialog.tool_arguments)


if __name__ == "__main__":
     main()
