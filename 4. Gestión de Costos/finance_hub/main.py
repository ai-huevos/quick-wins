import sys
import os
import logging
from config.logging_config import setup_logging
from src.core.validator import FileValidator

# Setup path to find local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    setup_logging()
    logger = logging.getLogger('main')
    logger.info("Finance Automation Hub Starting...")
    
    # Locate Data Root (Parent of 'finance_hub')
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logger.info(f"Base Directory: {base_dir}")
    
    # Run Validation
    logger.info("Phase 1: Validation")
    validator = FileValidator(base_dir)
    if validator.validate_all():
        logger.info("All files are valid. Ready for SAP Integration.")
    else:
        logger.error("Validation failed. Check logs.")

if __name__ == "__main__":
    main()
