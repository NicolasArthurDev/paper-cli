
import typer
import time

class CLIView():

    def display_welcome(self):
        return self.animate()

    def animate(self):
        """
        Runs a simple loading animation in the terminal.
        """
        frames = ["-", "\\", "|", "/"]
        for _ in range(20):  # Animate for 20 frames
            for frame in frames:
                # Clear the current line and move cursor to beginning
                typer.echo(f"\rLoading {frame}", nl=False)
                time.sleep(0.1)
        typer.echo("\rDone!        ") # Clear the line and print "Done!"