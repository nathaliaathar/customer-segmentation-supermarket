# Title: Set the project paths
# Explanation: Point the notebooks at the data, the models, and the report images.
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_DIR / "data"

# set the path to your project's data files below
RAW_DATA = DATA_DIR / "mall_customers.csv"

# set the path to your project's model files below
MODELS_DIR = PROJECT_DIR / "models"
PIPELINE_PATH = MODELS_DIR / "offer_groups_pipeline.pkl"
GROUPED_CUSTOMERS = DATA_DIR / "customers_with_offer_groups.csv"

# add any other paths you need below
REPORTS_DIR = PROJECT_DIR / "reports"
IMAGES_DIR = REPORTS_DIR / "images"
