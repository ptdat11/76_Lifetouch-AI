import os
from dotenv import load_dotenv

load_dotenv()

# ==============================================================================
# API CONFIGURATION
# ==============================================================================
# This is a placeholder for your actual API interaction library.
# In a real-world scenario, you would use libraries like 'openai', 'google-generativeai', etc.
# For this handbook, we simulate the API calls.

# IMPORTANT: Set your API key in a .env file
# Example: YOUR_AI_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
API_KEY = os.getenv("API_KEY")
TEXT_API_URL = "https://api.thucchien.ai/chat/completions"
IMAGE_API_URL = "https://api.thucchien.ai/images/generations"

# ==============================================================================
# FILE & DIRECTORY CONFIGURATION
# ==============================================================================
# Defines the folder structure for the project.

# Input folder for the main creative brief
INPUT_DIR = "inputs"
BRIEF_FILE = os.path.join(INPUT_DIR, "creative_brief.txt")

# Output directory for all generated files
OUTPUT_DIR = "generated_outputs"

# Subdirectories within the output directory
ASSETS_DIR = os.path.join(OUTPUT_DIR, "assets")
BLUEPRINT_FILE = os.path.join(OUTPUT_DIR, "flyer_blueprint.json")
STYLE_GUIDE_FILE = os.path.join(OUTPUT_DIR, "style_guide.json")
FINAL_PDF_FILE = os.path.join(OUTPUT_DIR, "final_flyer.pdf")

# ==============================================================================
# PROJECT SETTINGS
# ==============================================================================
# General settings for the generation process.

# The archetype defines the overall structure and type of content to be generated.
# For this project, it's a 'tri_fold_flyer'.
PROJECT_ARCHETYPE = "tri_fold_flyer"
