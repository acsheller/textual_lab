"""
Lesson 01

Demonstrates the app class

* `compose()`
* `Header`
* `Footer`
* `Static`
* Running the application
* Understanding the widget tree
"""

from textual.app import App, ComposeResult
from textual.widgets import Static, Header, Footer


class LessonOneApp(App):
    """
    A simple Textual app demonstrating the app class.
    """

    def compose(self) -> ComposeResult:
        """
        Compose the UI components of the app

        """
        yield Header()
        yield Static("Hello Textual!")
        yield Footer()


if __name__ == "__main__":
    app = LessonOneApp()
    app.run()
