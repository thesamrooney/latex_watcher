import os
import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class LatexBuildHandler(FileSystemEventHandler):
    def __init__(self, workspace_dir):
        self.workspace_dir = workspace_dir
        self.last_event_time = 0
        self.debounce_interval = 1.0  # Seconds to wait before rebuilding

    def find_main_tex(self):
        """Find the main .tex file in the workspace directory."""
        viable_file = None
        for file in os.listdir(self.workspace_dir):
            if file.endswith('.tex'):
                viable_file = file  # Fallback to first .tex file found
                if file == "main.tex":
                    return file
        return viable_file

    def build_latex(self, tex_file):
        """Run latexmk to build the LaTeX project."""
        logger.info(f"Building LaTeX project: {tex_file}")
        try:
            result = subprocess.run(
                ['latexmk', '-pdf', '-interaction=nonstopmode', tex_file],
                cwd=self.workspace_dir,
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                logger.info(f"Successfully built {tex_file}")
            else:
                logger.error(f"Build failed for {tex_file}: {result.stderr}")
        except Exception as e:
            logger.error(f"Error during build: {str(e)}")

    def on_any_event(self, event):
        """Handle file system events."""
        # Ignore directories and temporary files
        if event.is_directory or event.src_path.endswith(('.aux', '.log', '.out', '.pdf', '.fls', '.fdb_latexmk')):
            return
        current_time = time.time()
        if current_time - self.last_event_time < self.debounce_interval:
            return  # Debounce rapid changes

        time.sleep(0.5) # debounce intermediate save formats

        self.last_event_time = current_time
        logger.info(f"Detected change in {event.src_path}")

        main_tex = self.find_main_tex()
        if main_tex:
            self.build_latex(main_tex)
        else:
            logger.error("No .tex file found in /workspace - waiting 1s and trying again")
            time.sleep(1)
            main_tex = self.find_main_tex()
            if main_tex:
                self.build_latex(main_tex)
            else:
                logger.error("No .tex file found after delaying!")

def main():
    workspace_dir = '/workspace'
    if not os.path.exists(workspace_dir):
        logger.error(f"Workspace directory {workspace_dir} does not exist")
        return

    event_handler = LatexBuildHandler(workspace_dir)
    observer = Observer()
    observer.schedule(event_handler, workspace_dir, recursive=True)
    observer.start()
    logger.info(f"Watching directory: {workspace_dir}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == '__main__':
    main()
