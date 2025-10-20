# Customer Segmentation Project - VS Code Quick Start Guide

## 🚀 How to Run in VS Code (3 Easy Ways)

### Method 1: Debug Configuration (RECOMMENDED)
1. **Open VS Code** in this project folder
2. **Press F5** or go to **Run and Debug** (Ctrl+Shift+D)
3. **Select "Run Interactive Customer Segmentation"** from dropdown
4. **Click the green play button** or press F5
5. **Follow the prompts** in the terminal

### Method 2: Command Palette
1. **Press Ctrl+Shift+P** to open command palette
2. **Type "Tasks: Run Task"**
3. **Select "Run Interactive Segmentation"**
4. **Follow the prompts**

### Method 3: Terminal
1. **Open terminal** in VS Code (Ctrl+`)
2. **Type:** `python run_interactive.py`
3. **Follow the prompts**

## 📊 What You'll See

The interactive runner will ask you to choose:

1. **Quick Analysis (5 clusters)** - Fast, standard analysis
2. **Custom Clusters** - You choose how many groups (2-10)
3. **Optimal Clusters** - Automatically finds the best number
4. **Exit** - Quit the program

## 🎯 Sample Output

```
============================================================
CUSTOMER SEGMENTATION ANALYSIS
============================================================
This tool analyzes mall customers and groups them into segments
based on their income and spending patterns.
============================================================

Choose Analysis Type:
1. Quick Analysis (5 clusters)
2. Custom Clusters (you choose number)
3. Optimal Clusters (auto-detect best number)
4. Exit

Enter your choice (1-4): 1

Running Quick Analysis with 5 clusters...

Starting analysis...
Loading customer data...
Loaded 20 customers
Exploring data...
[Data exploration output...]

CLUSTERING RESULTS:
----------------------------------------
Cluster 0: 4 customers
Cluster 1: 5 customers
Cluster 2: 2 customers
Cluster 3: 4 customers
Cluster 4: 5 customers

CLUSTER CHARACTERISTICS:
----------------------------------------
[Detailed statistics...]

Generating visualizations...
Analysis completed successfully!

Analysis completed! Check the generated plots.

Would you like to run another analysis? (y/n):
```

## 🛠️ VS Code Features Added

- **Debug configurations** for easy debugging
- **Task runner** for quick execution  
- **Python settings** optimized for this project
- **Auto-formatting** and linting enabled
- **Interactive prompts** with error handling

## 🎉 Ready to Go!

Your project is now fully set up for VS Code. Just press **F5** and start analyzing! 🚀
