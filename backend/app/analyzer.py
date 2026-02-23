import re
    # Order matters: check for syntax/indentation first
    if the.search(r"IndentationError", log, the.I):
        return "INDENTATION"
    if the.search(r"SyntaxError|Parse error", log, the.I):
        return "SYNTAX"
    if the.search(r"ImportError|ModuleNotFoundError|Cannot find module", log, the.I):
        return "IMPORT"
    if the.search(r"TypeError", log, the.I):
        return "TYPE_ERROR"
    if the.search(r"unused import|trailing whitespace|flake8", log, the.I):
        return "LINTING"
    
    return "LOGIC"
