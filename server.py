from mcp.server.fastmcp import FastMCP
import os
import shutil
from pathlib import Path

# Initialize the MCP Server
mcp = FastMCP("My Linux File Organizer")

# TOOL 1: List files in a folder
@mcp.tool()
def list_files(folder_path: str) -> str:
    """
    Lists all files in a specific folder. 
    Args:
        folder_path: The full path to the folder (e.g., /home/biswajit/Downloads)
    """
    path = Path(folder_path)
    if not path.exists():
        return "Error: Folder not found."
    
    # Get all files (excluding hidden ones)
    files = [f.name for f in path.iterdir() if f.is_file() and not f.name.startswith('.')]
    return f"Files in {folder_path}: {', '.join(files)}"

# TOOL 2: Move a file
@mcp.tool()
def move_file(filename: str, source_folder: str, destination_folder: str) -> str:
    """
    Moves a file from one folder to another.
    """
    src = Path(source_folder) / filename
    dst = Path(destination_folder) / filename
    
    # Ensure destination folder exists
    Path(destination_folder).mkdir(parents=True, exist_ok=True)
    
    if not src.exists():
        return f"Error: File {filename} not found in {source_folder}"
        
    try:
        shutil.move(str(src), str(dst))
        return f"Successfully moved {filename} to {destination_folder}"
    except Exception as e:
        return f"Error moving file: {str(e)}"

if __name__ == "__main__":
    mcp.run()