# github_setup.py - Git and GitHub Setup Helper
# This script helps beginners understand Git commands by printing instructions

def print_separator():
    """Print a visual separator line"""
    print("=" * 60)

def print_step(step_number, title):
    """Print a formatted step header"""
    print(f"\nStep {step_number}: {title}")
    print("-" * 40)

# Welcome message
print_separator()
print("        GIT & GITHUB SETUP GUIDE")
print_separator()

# Step 1: Check Git installation
print_step(1, "Check if Git is installed")
print("Run this command in your terminal:")
print("  git --version")
print("\nIf Git is not installed, download it from: https://git-scm.com/")

# Step 2: Configure Git
print_step(2, "Configure Git with your details")
print("Set your name and email (use your GitHub email):")
print("  git config --global user.name \"Your Name\"")
print("  git config --global user.email \"your.email@example.com\"")

# Step 3: Initialize a repository
print_step(3, "Initialize a Git repository")
print("Navigate to your project folder and run:")
print("  cd path/to/your/project")
print("  git init")

# Step 4: Stage and commit
print_step(4, "Stage and commit your files")
print("Add files to staging area:")
print("  git add .")
print("\nCommit the changes:")
print('  git commit -m "My first commit"')

# Step 5: Connect to GitHub
print_step(5, "Connect to GitHub")
print("1. Go to https://github.com and create an account")
print("2. Create a new repository on GitHub")
print("3. Link your local repo to GitHub:")
print("  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git")
print("\n4. Push your code to GitHub:")
print("  git push -u origin main")

# Step 6: Useful Git commands
print_step(6, "Useful Git commands for daily use")
commands = [
    ("git status", "Check the status of your files"),
    ("git log --oneline", "View commit history"),
    ("git branch", "List all branches"),
    ("git checkout -b new-branch", "Create and switch to a new branch"),
    ("git pull origin main", "Get latest changes from GitHub"),
]

for command, description in commands:
    print(f"  {command:35s} - {description}")

# Final message
print("\n" + "-" * 40)
print("✓ You now understand basic Git and GitHub commands!")
print_separator()
print("\nTip: Practice these commands daily to become comfortable with Git.")
print("Happy coding!")