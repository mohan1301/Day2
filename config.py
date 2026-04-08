import os

# config.py - Sample configuration file for Git and Azure DevOps settings


# Example configuration dictionary
CONFIG = {
    'git_user_name': 'Your Name',
    'git_user_email': 'your.email@example.com',
    'azure_devops_org': 'your-organization',
    'azure_devops_project': 'your-project',
    'repo_path': os.path.dirname(__file__),  # Path to the current directory
    'branch': 'main'
}

# Function to get config value
def get_config(key):
    return CONFIG.get(key, None)