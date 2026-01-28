# STM32 Environment Template

## Preperations

### MacOs

1. Install Homebrew
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```


2. Install python (You can also install uv to manage python versions&packages)
   ```bash
   brew install python
   ```


3. Install uv (Optional)
   ```bash
   brew install uv
   ```


4. Install tree (This will be done automatically by the makefileparser.py)
   ```bash
   brew install tree
   ```

5. Install make (This will be done automatically by the makefileparser.py)
   ```bash
   brew install make
   ```

6. Install bear (This will be done automatically by the makefileparser.py)
   ```bash
   brew install bear
   ```

7. Install gcc-arm-none-eabi 12.3. The newer versions of gcc-arm-none-eabi are not supported(It's a bug...). Please make sure to add the bin folder to your PATH.

8. Install openocd and stlink
   ```bash
   brew install openocd stlink
   ```

9. Add the contents in zshrc.txt into ~/.zshrc, you can do this by running the following command:
   ```bash
   cat MacOs/zshrc.txt >> ~/.zshrc
   ```

10. Create a .clangd file in the root folder of the project. The contents of the file should be the same as the contents of clangd.txt.
   ```bash
   cat MacOs/clangd.txt > .clangd
   ```

11. Restart your terminal

12. Ensure you have download the clangd in your IDE

13. simply copy the makefile_parser.py to the root folder of your project and run it.

## Properties
1. The makefile_parser.py will parse the makefile and generate a compile_commands.json file.
2. The compile_commands.json file will be used by clangd to provide code completion and other features.
3. zshrc.txt provides some useful aliases and functions:
    1. "stm32flash" to flash the stm32 board
    2. "stm32run" to build and flash the stm32 board

## Usage
0. You need to put all of your personal files in "usrlib/". The folder structure should be like this:
    usrlib
        |
        |-Src
        |
        |-Inc

1. Run the makefile_parser.py

2. Following the instructions printed by makefile_parser.py to install the necessary tools and edit the makefile.

