#!/usr/bin/env python3
"""
LaTeX Resume Syntax Validator
Checks for common LaTeX errors before compilation
"""

import sys
import re

def validate_latex(filepath):
    """Validate LaTeX file for common errors"""
    errors = []
    warnings = []
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False
    
    # Check for balanced braces
    if content.count('{') != content.count('}'):
        errors.append(f"Unbalanced braces: {content.count('{')} open, {content.count('}')} close")
    
    # Check for \begin without \end
    begins = re.findall(r'\\begin\{(\w+)\}', content)
    ends = re.findall(r'\\end\{(\w+)\}', content)
    
    for env in set(begins):
        if begins.count(env) != ends.count(env):
            errors.append(f"Unmatched environment: \\begin{{{env}}} appears {begins.count(env)} times, \\end{{{env}}} appears {ends.count(env)} times")
    
    # Check for required document structure
    if '\\documentclass' not in content:
        errors.append("Missing \\documentclass")
    
    if '\\begin{document}' not in content:
        errors.append("Missing \\begin{document}")
    
    if '\\end{document}' not in content:
        errors.append("Missing \\end{document}")
    
    # Check for common typos
    if '\\usepackge' in content:
        warnings.append("Possible typo: \\usepackge (should be \\usepackage)")
    
    # Print results
    if errors:
        print("ERRORS:")
        for error in errors:
            print(f"  - {error}")
    
    if warnings:
        print("WARNINGS:")
        for warning in warnings:
            print(f"  - {warning}")
    
    if not errors and not warnings:
        print("✓ LaTeX syntax validation passed")
        return True
    
    return len(errors) == 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: validate_latex.py <tex-file>")
        sys.exit(1)
    
    filepath = sys.argv[1]
    if validate_latex(filepath):
        sys.exit(0)
    else:
        sys.exit(1)
