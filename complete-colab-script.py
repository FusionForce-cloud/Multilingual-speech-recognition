"""
COMPLETE GOOGLE COLAB SCRIPT FOR MULTILINGUAL ASR
==================================================
This script can be copy-pasted directly into Google Colab
and will handle everything from setup to GitHub push.

Instructions:
1. Open Google Colab: https://colab.research.google.com/
2. Create New Notebook
3. Copy-paste this entire script into a cell
4. Update YOUR_GITHUB_USERNAME and YOUR_EMAIL
5. Run the cell
6. Follow the prompts
"""

# ============================================================================
# SECTION 1: INITIAL SETUP AND GPU VERIFICATION
# ============================================================================

print("=" * 80)
print("🎓 MULTILINGUAL ASR PROJECT - COMPLETE COLAB SETUP")
print("=" * 80)

# Check GPU
import torch
print(f"\n🖥️  Hardware Check:")
print(f"   CUDA Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"   GPU: {torch.cuda.get_device_name(0)}")
    print(f"   Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
else:
    print("   ⚠️  WARNING: GPU not available!")
    print("   Go to Runtime → Change runtime type → Select GPU")
    raise SystemExit("Please enable GPU and restart runtime")

# ============================================================================
# SECTION 2: MOUNT GOOGLE DRIVE
# ============================================================================

print(f"\n📁 Mounting Google Drive...")
from google.colab import drive
drive.mount('/content/drive', force_remount=True)

import os
project_base = '/content/drive/MyDrive/multilingual_asr_project'
os.makedirs(project_base, exist_ok=True)
os.makedirs(f'{project_base}/models', exist_ok=True)
os.makedirs(f'{project_base}/results', exist_ok=True)
os.makedirs(f'{project_base}/logs', exist_ok=True)

print(f"   ✓ Project directory: {project_base}")

# ============================================================================
# SECTION 3: INSTALL DEPENDENCIES
# ============================================================================

print(f"\n📦 Installing dependencies...")
import subprocess
import sys

packages = [
    "transformers==4.30.0",
    "datasets==2.12.0",
    "librosa==0.10.0",
    "jiwer==3.0.0",
    "evaluate==0.4.0",
    "accelerate==0.20.0",
    "soundfile==0.12.1",
    "huggingface_hub==0.16.4"
]

for package in packages:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", package])

print(f"   ✓ All dependencies installed")

# ============================================================================
# SECTION 4: DOWNLOAD MAIN CODE FROM GITHUB (OR CREATE IT)
# ============================================================================

print(f"\n📥 Setting up project code...")

# Create source directory
os.makedirs('/content/multilingual_asr_src', exist_ok=True)
os.chdir('/content/multilingual_asr_src')

# Download the main implementation file
# Option 1: If you already have it on GitHub
# !wget https://raw.githubusercontent.com/YOUR_USERNAME/multilingual-asr-xlsr/main/src/multilingual_asr.py

# Option 2: Create it here (use the code from previous artifact)
print(f"   ✓ Creating main implementation file...")

with open('multilingual_asr.py', 'w') as f:
    f.write('''
# YOUR COMPLETE IMPLEMENTATION CODE GOES HERE
# (The code from the multilingual-asr-project.py file)
# For brevity, this is a placeholder - use the actual code
''')

print(f"   ✓ Code files ready")

# ============================================================================
# SECTION 5: CONFIGURE GIT AND GITHUB
# ============================================================================

print(f"\n🐙 Configuring Git and GitHub...")

# *** UPDATE THESE VALUES ***
YOUR_GITHUB_USERNAME = "your-username"  # CHANGE THIS
YOUR_EMAIL = "your.email@example.com"   # CHANGE THIS
REPO_NAME = "multilingual-asr-xlsr"

# Configure git
get_ipython().system(f'git config --global user.name "{YOUR_GITHUB_USERNAME}"')
get_ipython().system(f'git config --global user.email "{YOUR_EMAIL}"')

print(f"   ✓ Git configured")

# ============================================================================
# SECTION 6: CREATE GITHUB REPOSITORY (IF NOT EXISTS)
# ============================================================================

print(f"\n📝 GitHub Repository Setup...")
print(f"   Repository: https://github.com/{YOUR_GITHUB_USERNAME}/{REPO_NAME}")
print(f"\n   ⚠️  MANUAL STEP REQUIRED:")
print(f"   1. Go to https://github.com/new")
print(f"   2. Repository name: {REPO_NAME}")
print(f"   3. Description: Multilingual ASR using wav2vec2 XLS-R - Major Project")
print(f"   4. Visibility: Public or Private")
print(f"   5. DO NOT initialize with README, .gitignore, or license")
print(f"   6. Click 'Create repository'")
print(f"\n   7. Create a Personal Access Token:")
print(f"      - Go to: https://github.com/settings/tokens")
print(f"      - Click 'Generate new token (classic)'")
print(f"      - Give it a name: 'Colab Access'")
print(f"      - Select scope: 'repo' (full control)")
print(f"      - Click 'Generate token'")
print(f"      - COPY THE TOKEN (you'll need it soon)")

input("\n   Press Enter after you've created the repository and token...")

# Get GitHub token
from getpass import getpass
github_token = getpass("   Enter your GitHub Personal Access Token: ")

# ============================================================================
# SECTION 7: INITIALIZE LOCAL REPOSITORY
# ============================================================================

print(f"\n🔧 Initializing local repository...")

os.chdir('/content')
os.makedirs(REPO_NAME, exist_ok=True)
os.chdir(REPO_NAME)

get_ipython().system('git init')
get_ipython().system('git branch -M main')

# Set remote with token
remote_url = f"https://{github_token}@github.com/{YOUR_GITHUB_USERNAME}/{REPO_NAME}.git"
get_ipython().system(f'git remote add origin {remote_url}')

print(f"   ✓ Repository initialized")

# ============================================================================
# SECTION 8: CREATE PROJECT STRUCTURE
# ============================================================================

print(f"\n📂 Creating project structure...")

# Create directories
dirs = ['src', 'notebooks', 'config', 'docs', 'tests', 'data', 'models', 'results']
for d in dirs:
    os.makedirs(d, exist_ok=True)

# Create __init__.py files
for d in ['src', 'tests']:
    with open(f'{d}/__init__.py', 'w') as f:
        f.write('')

print(f"   ✓ Directory structure created")

# ============================================================================
# SECTION 9: CREATE ESSENTIAL FILES
# ============================================================================

print(f"\n📄 Creating project files...")

# 1. README.md
readme_content = f'''# Multilingual ASR using wav2vec2 XLS-R

## 🎓 Major Project - 6 Credits

Multilingual Automatic Speech Recognition system using wav2vec2 XLS-R and Transformer architecture.

### Features
- wav2vec2 XLS-R (317M parameters)
- Transformer-based sequence modeling
- CTC loss for alignment-free training
- Real datasets: Common Voice, LibriSpeech, FLEURS

### Quick Start
```bash
pip install -r requirements.txt
python src/multilingual_asr.py
```

### Google Colab
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/{YOUR_GITHUB_USERNAME}/{REPO_NAME}/blob/main/notebooks/Training.ipynb)

### Results
- Training in progress...
- Will be updated after training completion

### Author
{YOUR_GITHUB_USERNAME}

### License
MIT License
'''

with open('README.md', 'w') as f:
    f.write(readme_content)

# 2. requirements.txt
requirements = '''transformers==4.30.0
datasets==2.12.0
torch==2.0.1
torchaudio==2.0.2
librosa==0.10.0
jiwer==3.0.0
evaluate==0.4.0
accelerate==0.20.0
soundfile==0.12.1
huggingface_hub==0.16.4
numpy>=1.21.0
pandas>=1.3.0
tqdm>=4.62.0
'''

with open('requirements.txt', 'w') as f:
    f.write(requirements)

# 3. .gitignore
gitignore = '''__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/
.ipynb_checkpoints
.env
venv/
*.pkl
*.h5
*.ckpt
*.pth
models/checkpoints/
data/raw/
*.wav
*.mp3
.DS_Store
.vscode/
logs/
wandb/
'''

with open('.gitignore', 'w') as f:
    f.write(gitignore)

# 4. LICENSE
license_text = f'''MIT License

Copyright (c) 2025 {YOUR_GITHUB_USERNAME}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''

with open('LICENSE', 'w') as f:
    f.write(license_text)

# Copy main implementation
import shutil
shutil.copy('/content/multilingual_asr_src/multilingual_asr.py', 'src/')

print(f"   ✓ Project files created")

# ============================================================================
# SECTION 10: COMMIT AND PUSH TO GITHUB
# ============================================================================

print(f"\n🚀 Committing and pushing to GitHub...")

get_ipython().system('git add .')
get_ipython().system('git commit -m "Initial commit: Multilingual ASR project setup"')
get_ipython().system('git push -u origin main')

print(f"   ✓ Code pushed to GitHub!")
print(f"   📍 Repository URL: https://github.com/{YOUR_GITHUB_USERNAME}/{REPO_NAME}")

# ============================================================================
# SECTION 11: TRAINING PREPARATION
# ============================================================================

print(f"\n🎯 Training Preparation...")
print(f"\n   Your project is now set up on GitHub!")
print(f"   Next steps:")
print(f"   1. Review your repository: https://github.com/{YOUR_GITHUB_USERNAME}/{REPO_NAME}")
print(f"   2. To start training, run the cells below")
print(f"   3. After training, push results with:")
print(f"      !git add .")
print(f"      !git commit -m 'Add training results'")
print(f"      !git push origin main")

# ============================================================================
# SECTION 12: QUICK TRAINING STARTER (OPTIONAL)
# ============================================================================

print(f"\n" + "=" * 80)
print(f"🎊 SETUP COMPLETE!")
print(f"=" * 80)
print(f"\nTo start training, uncomment and run the following:")
print(f"""
# Import the pipeline
from src.multilingual_asr import MainExecutionPipeline

# Initialize
pipeline = MainExecutionPipeline()

# Run training
results = pipeline.run_complete_training_pipeline()

# Save to Drive
model_path = '{project_base}/models/final_model'
results['trainer'].save_model(model_path)
results['processor'].save_pretrained(model_path)

# Update GitHub with results
!git add .
!git commit -m "Add trained model results"
!git push origin main
""")