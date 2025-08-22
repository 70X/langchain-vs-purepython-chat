.PHONY: build dev bash setup

EXTRA_PACKAGES ?= ""

# Build the Docker image
build:
	docker build -t langchain-vs-python-image .

# Run the project
dev:
	docker run -it -v $(PWD):/app langchain-vs-python-image

# Run a bash shell in the Docker container
bash:
	docker run -v $(PWD):/app --rm -it --entrypoint bash langchain-vs-python-image

# Set up the environment and install packages 
# only for the first time to create requirements.txt - it takes 10 minutes or so
setup:
	docker run --rm -it \
  -v ${PWD}:/app \
  langchain-vs-python-image \
  bash -c "set -e; pip install langchain langchain-community langchain-huggingface transformers torch $(EXTRA_PACKAGES) && pip freeze > requirements.txt"
