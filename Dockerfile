FROM texlive/texlive:latest

# Install Python and watchdog
RUN apt-get update && \
	apt-get install -y --no-install-recommends \
	python3 \
	python3-pip \
	&& pip3 install watchdog --break-system-packages && \
	apt-get clean && rm -rf /var/lib/apt/lists/*

# Copy the watch_latex.py script to a fixed location
COPY watch_latex.py /watch_latex.py

# Working directory for LaTeX projects
WORKDIR /workspace

# Default command: run the watch script from the fixed location
CMD ["python3", "/watch_latex.py"]