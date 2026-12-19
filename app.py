import psutil
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, ProgressBar, Label

class SysMon(App):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("CPU Usage")
        yield ProgressBar(total=100, id="cpu_bar")
        yield Label("RAM Usage")
        yield ProgressBar(total=100, id="ram_bar")
        yield Footer()

    def on_mount(self) -> None:
        # Run update_stats() every 1 second
        self.set_interval(1.0, self.update_stats)

    def update_stats(self) -> None:
        self.query_one("#cpu_bar", ProgressBar).progress = psutil.cpu_percent()
        self.query_one("#ram_bar", ProgressBar).progress = psutil.virtual_memory().percent

if __name__ == "__main__":
    SysMon().run()