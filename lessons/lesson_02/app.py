"""
Lesson 02

The goal is a counter with a label, Increment button,
and Reset button—but we will build it one concept at a time.

"""

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer


class CounterApp(App):
    """
    A simple Textual app demonstrating the app class.
    """

    def compose(self) -> ComposeResult:
        """
        Compose the UI components of the app

        """
        yield Header()

        yield Footer()


if __name__ == "__main__":
    app = CounterApp()
    app.run()
