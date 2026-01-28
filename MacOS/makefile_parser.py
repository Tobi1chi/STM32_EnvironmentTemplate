import os

def install_tools():
    """Install necessary CLI tools using Homebrew."""
    # This is kept for reference but not executed by default to avoid side effects during generation
    toollists = [
        'tree',
        'bear',
        'make',
        'openocd',
        'stlink',
        'uv',
        'python'
    ]
    oprstr = "brew install " + " ".join(toollists)
    print("Copy and paste the following command to install the tools:\n")
    print(oprstr)
    
def find_files_and_dirs(root_dir, ignore_dirs=['build', '.git', '.vscode', '.idea']):
    """
    Scan the project to find:
    1. All .c files for C_SOURCES
    2. All directories containing .h files (or specifically named Inc/Include) for C_INCLUDES
    """
    c_sources = []
    inc_dirs = set()

    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Modify dirnames in-place to skip ignored directories
        dirnames[:] = [d for d in dirnames if d not in ignore_dirs and not d.startswith('.')]
        
        rel_dir = os.path.relpath(dirpath, root_dir)
        if rel_dir == ".":
            rel_dir = ""

        # Check for .c files
        for f in filenames:
            if f.endswith('.c'):
                path = os.path.join(rel_dir, f) if rel_dir else f
                c_sources.append(path)
            elif f.endswith('.h'):
                # If a directory contains .h files, it's a candidate for includes.
                # The user specifically mentioned "Inc" folders, but often headers are in "Include" or root.
                # To be safe and comprehensive, if a folder has .h, it likely needs to be included.
                # However, strict adherence to "Inc" or "Include" naming might be cleaner.
                # Let's check if the folder name is Inc or Include, OR if it's a known structure.
                # For this request, I will add the directory if it contains .h files. 
                # This ensures we don't miss anything.
                inc_path = rel_dir if rel_dir else "."
                inc_dirs.add(inc_path)

    return sorted(c_sources), sorted(list(inc_dirs))

def format_makefile_var(var_name, items, prefix="", is_path=False):
    """
    Format a list of items into a Makefile variable assignment.
    """
    if not items:
        return f"{var_name} = \n"
    
    output = f"{var_name} =  \\\n"
    for i, item in enumerate(items):
        # For C_INCLUDES, we need -I prefix
        item_str = f"{prefix}{item}"
        
        # Check if it's the last item
        if i == len(items) - 1:
            output += f"{item_str}\n"
        else:
            output += f"{item_str} \\\n"
    return output

def main():
    root_dir = os.getcwd()
    print(f"Scanning directory: {root_dir} ...\n")
    
    c_sources, inc_dirs = find_files_and_dirs(root_dir)
    
    # Filter includes to prioritize "Inc" and "Include" folders if user wants specific behavior,
    # but generally including all folders with .h is safer for compilation.
    # However, to avoid clutter, let's stick to the user's likely intent:
    # "Include all Inc folders"
    # But often libraries have headers in the root of the library folder.
    # I will stick to the "directory contains .h file" rule as it is most robust.
    
    # Generate C_INCLUDES
    # Makefile expects -I prefix
    c_includes_block = format_makefile_var("C_INCLUDES", inc_dirs, prefix="-I")
    
    # Generate C_SOURCES
    c_sources_block = format_makefile_var("C_SOURCES", c_sources)
    
    print("-" * 40)
    print("COPY THE CONTENT BELOW INTO YOUR MAKEFILE")
    print("-" * 40)
    print("\n")
    
    print("#######################################")
    print("# source")
    print("#######################################")
    print("# C sources")
    print(c_sources_block)
    print("\n")
    
    print("#######################################")
    print("# C includes")
    print("#######################################")
    print(c_includes_block)
    print("\n")
    print("-" * 40)

if __name__ == "__main__":
    install_tools()
    main()
