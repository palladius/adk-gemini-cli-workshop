#!/bin/bash

mkdir -p rag/ &&
    git clone https://github.com/google/adk-python rag/adk-python/ || echo already cloned probably..


echo 'ADK python downloaded under rag/adk-python/. Run `agy --add-dir rag` to let Antigravity CLI read this git-ignored directory (see WORKSHOP.md for more).'

# Clean: rm -rf rag/adk-python/
