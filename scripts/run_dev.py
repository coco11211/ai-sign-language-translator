"""
Development Runner Script
Run the application in development mode
"""

import sys
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'src'))

# Import and run main
from ai_sign_translator.main import main

if __name__ == '__main__':
    print("Running AI Sign Language Translator in development mode...")
    sys.exit(main())
