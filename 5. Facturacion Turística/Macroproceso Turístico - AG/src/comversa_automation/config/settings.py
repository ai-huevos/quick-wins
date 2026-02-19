import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Base Paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
INPUT_DIR = Path(os.getenv("INPUT_DIR", BASE_DIR / "input"))
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", BASE_DIR / "output"))
ARCHIVE_DIR = Path(os.getenv("ARCHIVE_DIR", BASE_DIR / "archive"))
LOG_DIR = Path(os.getenv("LOG_DIR", BASE_DIR / "logs"))

# Ensure directories exist
for directory in [INPUT_DIR, OUTPUT_DIR, ARCHIVE_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# File Patterns
FILE_P112_PATTERN = "*[pP]112*"
FILE_D110_PATTERN = "*[dD]110*"
FILE_AD154_PATTERN = "*[aA][dD]154*"

# Column Signatures
SIG_P112 = {'ADULTS', 'CHILDREN', 'ARRIVAL'}
# Support both English and Spanish column names (use keywords for partial matching)
SIG_IDENTITY = {'NATIONALITY', 'NACIONALIDAD', 'IDENTIFICATIONNUMBER', 'IDENTIFICATION_NUMBER', 
                'PASAPORTE', 'DOCUMENTO', 'CARNET', 'EXTRANJERÍA'}
SIG_BILLING = {'FISCAL_BILL_NO', 'FISCALBILLNO', 'FT_DEBIT', 'CUF', 'AUTORIZACION'}

# Matching Configuration
FUZZ_THRESHOLD = int(os.getenv("FUZZ_THRESHOLD", 80))

# Logging Config
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
