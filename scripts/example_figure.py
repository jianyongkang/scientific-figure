"""Explicit synthetic preview command, not a production data entry point."""
from .generate_examples import run
if __name__=='__main__':
    code,issues=run('M03');print(code,issues or 'OK')
