# GitHub Setup and Deployment Guide

## 📚 Complete Guide for Google Colab + GitHub Integration

This guide will help you run your multilingual ASR project on Google Colab and push it to GitHub with proper documentation.

---

## 🚀 Part 1: Google Colab Setup

### Step 1: Open Google Colab
1. Go to [Google Colab](https://colab.research.google.com/)
2. Sign in with your Google account
3. Click **File** → **New Notebook**

### Step 2: Enable GPU Runtime
```
1. Click Runtime → Change runtime type
2. Hardware accelerator: GPU
3. GPU type: T4, V100, or A100 (if available)
4. Runtime shape: High-RAM (if available)
5. Click Save
```

### Step 3: Verify GPU Access
```python
import torch
print(f"CUDA Available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0)}")
print(f"Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
```

### Step 4: Mount Google Drive
```python
from google.colab import drive
drive.mount('/content/drive')

# Create project directory
import os
os.makedirs('/content/drive/MyDrive/multilingual_asr_project', exist_ok=True)
```

### Step 5: Install Dependencies
```python
# Install all required packages
!pip install transformers==4.30.0 datasets==2.12.0 torch torchaudio
!pip install librosa jiwer evaluate accelerate soundfile huggingface_hub
```

### Step 6: Clone Your Code
```python
# Option 1: Upload files directly to Colab
from google.colab import files
uploaded = files.upload()  # Upload your .py files

# Option 2: Clone from GitHub (after you've pushed)
!git clone https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr.git
%cd multilingual-asr-xlsr
```

### Step 7: Run Training
```python
# Import and run your pipeline
from multilingual_asr import MainExecutionPipeline

pipeline = MainExecutionPipeline()
results = pipeline.run_complete_training_pipeline()
```

### Step 8: Save Results to Drive
```python
# Save trained model to Google Drive
model_save_path = '/content/drive/MyDrive/multilingual_asr_project/final_model'
results['trainer'].save_model(model_save_path)
results['processor'].save_pretrained(model_save_path)

print(f"✓ Model saved to: {model_save_path}")
```

---

## 🐙 Part 2: GitHub Setup and Push

### Step 1: Create GitHub Account
1. Go to [GitHub.com](https://github.com/)
2. Sign up for a free account
3. Verify your email address

### Step 2: Create New Repository
```
1. Click the '+' icon (top right) → New repository
2. Repository name: multilingual-asr-xlsr
3. Description: Multilingual ASR using wav2vec2 XLS-R - Major Project
4. Visibility: Public or Private
5. Initialize with: 
   ☑ Add a README file
   ☑ Add .gitignore (Python template)
   ☐ Choose a license (optional: MIT)
6. Click Create repository
```

### Step 3: Configure Git on Colab
```python
# Run in Colab cell
!git config --global user.name "Your Name"
!git config --global user.email "your.email@example.com"
```

### Step 4: Clone Your Repository
```python
# In Colab
!git clone https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr.git
%cd multilingual-asr-xlsr
```

### Step 5: Add Project Files
```bash
# Create project structure
!mkdir -p src notebooks config docs tests

# Copy your Python files
!cp /content/multilingual_asr.py src/
!cp /content/requirements.txt .
!cp /content/README.md .
```

### Step 6: Commit and Push Changes
```python
# Add all files
!git add .

# Commit changes
!git commit -m "Initial commit: Multilingual ASR project implementation"

# Push to GitHub
!git push origin main
```

### Step 7: Authenticate with GitHub (If Required)
```
If git push asks for credentials:

Option 1: Personal Access Token (Recommended)
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Select scopes: repo (full control)
4. Copy the token
5. Use token as password when pushing

Option 2: GitHub CLI
!pip install gh
!gh auth login
```

---

## 📦 Part 3: Complete Project Structure

### Create All Necessary Files

#### 1. Main Implementation (`src/multilingual_asr.py`)
```python
# Already created - your main code file
```

#### 2. Requirements File (`requirements.txt`)
```
transformers==4.30.0
datasets==2.12.0
torch==2.0.1
torchaudio==2.0.2
librosa==0.10.0
jiwer==3.0.0
evaluate==0.4.0
accelerate==0.20.0
soundfile==0.12.1
huggingface_hub==0.16.4
```

#### 3. Setup File (`setup.py`)
```python
from setuptools import setup, find_packages

setup(
    name="multilingual-asr-xlsr",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Multilingual ASR using wav2vec2 XLS-R and Transformer",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "transformers>=4.30.0",
        "datasets>=2.12.0",
        "torch>=2.0.1",
        "librosa>=0.10.0",
    ],
)
```

#### 4. License File (`LICENSE`)
```
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🔄 Part 4: Complete Workflow (Colab + GitHub)

### Workflow Script for Colab
```python
# ============================================
# COMPLETE WORKFLOW: COLAB TO GITHUB
# ============================================

# 1. Setup Environment
print("🔧 Step 1: Setting up environment...")
!nvidia-smi  # Check GPU
from google.colab import drive
drive.mount('/content/drive')

# 2. Install Dependencies
print("📦 Step 2: Installing dependencies...")
!pip install -q transformers datasets librosa jiwer evaluate accelerate soundfile

# 3. Clone GitHub Repository
print("🐙 Step 3: Cloning repository...")
!git clone https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr.git
%cd multilingual-asr-xlsr

# 4. Copy Code Files
print("📄 Step 4: Adding project files...")
# Upload your multilingual_asr.py file here

# 5. Train Model
print("🎯 Step 5: Training model...")
from src.multilingual_asr import MainExecutionPipeline
pipeline = MainExecutionPipeline()
results = pipeline.run_complete_training_pipeline()

# 6. Save Results
print("💾 Step 6: Saving results...")
save_path = '/content/drive/MyDrive/multilingual_asr_project/final_model'
results['trainer'].save_model(save_path)

# 7. Update Documentation
print("📝 Step 7: Updating documentation...")
# Add results to README.md

# 8. Commit and Push
print("🚀 Step 8: Pushing to GitHub...")
!git config --global user.name "Your Name"
!git config --global user.email "your.email@example.com"
!git add .
!git commit -m "Add trained model and results"
!git push origin main

print("✅ Complete! Check your GitHub repository.")
```

---

## 📊 Part 5: Adding Results and Documentation

### Update README with Results
```python
# In Colab, after training
results_md = f"""
## 📈 Training Results

### Model Performance
- **Final Training Loss**: {results['training_loss']:.4f}
- **Final Validation Loss**: {results['validation_loss']:.4f}
- **Best WER**: {results['best_wer']:.2f}%
- **Training Time**: {results['training_time']:.2f} hours

### Hardware Used
- **GPU**: {torch.cuda.get_device_name(0)}
- **Memory**: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB
- **Runtime**: Google Colab Pro

### Dataset Statistics
- **Training Samples**: {len(results['datasets']['train']):,}
- **Validation Samples**: {len(results['datasets']['validation']):,}
- **Test Samples**: {len(results['datasets']['test']):,}
"""

# Append to README
with open('README.md', 'a') as f:
    f.write(results_md)
```

---

## 🎯 Part 6: Best Practices

### 1. Regular Commits
```bash
# Commit frequently during development
git add .
git commit -m "Add data preprocessing module"
git push origin main
```

### 2. Use Branches for Features
```bash
# Create feature branch
git checkout -b feature/inference-engine

# Work on feature...

# Merge back to main
git checkout main
git merge feature/inference-engine
git push origin main
```

### 3. Save Checkpoints to Drive
```python
# During training, save checkpoints to Google Drive
checkpoint_dir = '/content/drive/MyDrive/multilingual_asr_project/checkpoints'
trainer.save_model(f'{checkpoint_dir}/checkpoint-{step}')
```

### 4. Document Everything
- Add docstrings to all functions
- Update README with latest results
- Create usage examples
- Add comments to complex code

### 5. Test Before Pushing
```python
# Run basic tests
def test_model_loading():
    from transformers import Wav2Vec2ForCTC
    model = Wav2Vec2ForCTC.from_pretrained('./final_model')
    assert model is not None
    print("✓ Model loading test passed")

test_model_loading()
```

---

## ✅ Part 7: Checklist

### Before Training
- [ ] GPU runtime enabled
- [ ] Google Drive mounted
- [ ] All dependencies installed
- [ ] Code uploaded/cloned
- [ ] Git configured

### After Training
- [ ] Model saved to Drive
- [ ] Results documented
- [ ] README updated
- [ ] All files committed
- [ ] Pushed to GitHub
- [ ] Repository is public/accessible

### Documentation
- [ ] README is complete
- [ ] Code is commented
- [ ] Requirements.txt updated
- [ ] Setup.py created
- [ ] License added
- [ ] .gitignore configured

---

## 🆘 Troubleshooting

### Issue: "CUDA out of memory"
```python
# Solution: Reduce batch size
training_config['per_device_train_batch_size'] = 4  # Instead of 8
training_config['gradient_accumulation_steps'] = 8  # Instead of 4
```

### Issue: "Git push rejected"
```bash
# Solution: Pull first, then push
git pull origin main
git push origin main
```

### Issue: "Package import error"
```python
# Solution: Reinstall specific package
!pip uninstall -y transformers
!pip install transformers==4.30.0
```

### Issue: "Colab disconnected"
```python
# Prevention: Keep browser tab active
# Or use this code to prevent timeout
from IPython.display import Javascript
Javascript('''
    function KeepAlive(){
        console.log("Keeping alive");
    }
    setInterval(KeepAlive, 60000);
''')
```

---

## 📞 Support

For issues:
1. Check Colab Runtime logs
2. Review GitHub Actions (if configured)
3. Consult package documentation
4. Open GitHub Issue in your repository

---

**🎉 You're all set! Happy coding!**