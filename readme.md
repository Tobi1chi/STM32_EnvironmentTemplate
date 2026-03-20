# STM32 Environment Template

## Overview

This repo provides helper files for setting up a macOS STM32 Makefile-based workflow.

## Requirements

- Homebrew
- Python
- `gcc-arm-none-eabi` 12.3 only
- `openocd` and `stlink`
- `clangd`

Install the required tools:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python uv tree make bear openocd stlink
```

Install ARM GNU Toolchain 12.3 and make sure its `bin` directory is in `PATH`. Newer versions are not supported.

## Setup

1. Append the shell helpers to `~/.zshrc`:

   ```bash
   cat MacOS/zshrc.txt >> ~/.zshrc
   ```

2. Create `.clangd` in your project root:

   ```bash
   cat MacOS/clangd.txt > .clangd
   ```

3. Restart your terminal.

4. Make sure `clangd` is installed in your IDE.

## Usage

1. Put your user code in `usrlib/Src` and `usrlib/Inc`.

2. Copy `MacOS/makefile_parser.py` to the root of your STM32 project and run it:

   ```bash
   python3 makefile_parser.py
   ```

3. Paste the generated `C_SOURCES` and `C_INCLUDES` blocks into your `Makefile`.

`makefile_parser.py` scans the project and prints Makefile entries for source files and include directories. `zshrc.txt` adds `stm32flash` and `stm32run` for flashing and build-and-flash workflows.
