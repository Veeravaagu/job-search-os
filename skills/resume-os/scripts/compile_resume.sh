#!/bin/bash
# LaTeX Resume Compilation Script
# Compiles .tex file to PDF using pdflatex

set -e

if [ $# -eq 0 ]; then
    echo "Usage: $0 <tex-file>"
    exit 1
fi

TEX_FILE="$1"
BASE_NAME=$(basename "$TEX_FILE" .tex)
WORK_DIR=$(dirname "$TEX_FILE")

cd "$WORK_DIR"

echo "Compiling $TEX_FILE..."

# First pass
pdflatex -interaction=nonstopmode "$BASE_NAME.tex" > /dev/null 2>&1 || {
    echo "Error: First pdflatex pass failed"
    exit 1
}

# Second pass (for references, TOC, etc.)
pdflatex -interaction=nonstopmode "$BASE_NAME.tex" > /dev/null 2>&1 || {
    echo "Error: Second pdflatex pass failed"
    exit 1
}

# Clean up auxiliary files
rm -f "$BASE_NAME.aux" "$BASE_NAME.log" "$BASE_NAME.out"

if [ -f "$BASE_NAME.pdf" ]; then
    echo "Success: Generated $BASE_NAME.pdf"
else
    echo "Error: PDF not generated"
    exit 1
fi
