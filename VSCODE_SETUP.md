# Customer Segmentation Project - VS Code Setup

## 🚀 How to Run in VS Code

### Method 1: Using Debug Configuration (Recommended)
1. Open VS Code in this project folder
2. Press `F5` or go to **Run and Debug** (Ctrl+Shift+D)
3. Select **"Run Interactive Customer Segmentation"** from dropdown
4. Click the green play button or press `F5`

### Method 2: Using Tasks
1. Press `Ctrl+Shift+P` to open command palette
2. Type "Tasks: Run Task"
3. Select one of these options:
   - **"Run Customer Segmentation"** - Runs basic analysis
   - **"Run Interactive Segmentation"** - Runs with prompts
   - **"Install Dependencies"** - Installs required packages

### Method 3: Using Terminal
1. Open terminal in VS Code (`Ctrl+`` `)
2. Run one of these commands:
   ```bash
   python main.py                    # Basic analysis
   python run_interactive.py         # Interactive with prompts
   ```

## 📊 What Each Option Does

### Interactive Runner (`run_interactive.py`)
- **User-friendly prompts** to choose analysis type
- **Custom cluster numbers** (2-10 clusters)
- **Auto-detect optimal clusters**
- **Step-by-step progress** with emojis
- **Error handling** and validation

### Basic Runner (`main.py`)
- **Quick analysis** with 5 clusters
- **No prompts** - runs immediately
- **Good for testing** and automation

## 🛠️ VS Code Features Added

- **Debug configurations** for easy debugging
- **Task runner** for quick execution
- **Python settings** optimized for this project
- **Auto-formatting** and linting enabled

## 🎯 Quick Start
1. Open this folder in VS Code
2. Press `F5`
3. Select "Run Interactive Customer Segmentation"
4. Follow the prompts!

---
*Happy analyzing! 🎉*
