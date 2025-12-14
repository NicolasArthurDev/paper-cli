import typer
import time
import sys
import threading


class CLIView():

    def display_welcome(self):
        pass

    def with_loading(self, func, *args, **kwargs):
        result = [None]
        exception = [None]
        done = threading.Event()
        
        def worker():
            try:
                result[0] = func(*args, **kwargs)
            except Exception as e:
                exception[0] = e
            finally:
                done.set()
        
        frames = ["| |", "/ /", "==", "\ \ ", ]
        frame_idx = 0
        
        thread = threading.Thread(target=worker, daemon=True)
        thread.start()
        
        try:
            while not done.is_set():
                typer.echo(f"\r{frames[frame_idx]}", nl=False)
                sys.stdout.flush()
                frame_idx = (frame_idx + 1) % len(frames)
                time.sleep(0.1)
            
            thread.join()
            typer.echo("\r" + " " * 30 + "\r", nl=False)
            
            if exception[0]:
                raise exception[0]
            
            return result[0]
        except KeyboardInterrupt:
            typer.echo("\r" + " " * 30 + "\r", nl=False)
            raise