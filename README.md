# MiniSecure-MCP (Privacy Guardian)

![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)
![Code Style: black](https://img.shields.io/badge/code%20style-black-000000.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A local, privacy-focused MCP (Model Context Protocol) server designed to run with Claude. This tool acts as a "privacy guardian," scanning your input for sensitive information *before* it's sent, helping you avoid accidentally sharing private data.

It can detect common patterns for emails, phone numbers, credit cards, SSNs, and even passwords, giving you the tools to check, redact, and learn about data privacy in real-time.

## Key Features

This server exposes several tools that can be used within Claude:

* **`scan_for_private_data`**: Scans a block of text and returns a detailed report of all sensitive data patterns found.
* **`redact_private_data`**: Finds and replaces all detected sensitive data with `[REDACTED]` placeholders.
* **`quick_privacy_check`**: Performs a fast check and returns a simple `true` or `false` if any private data is detected.
* **`add_custom_pattern`**: Allows you to add your own custom regex patterns for detection during the current session.
* **`privacy_education`**: Provides general tips and best practices for protecting your personal information online.

## How It Works

The server runs a lightweight Python script locally on your machine. When you use a tool in Claude, it sends the request to this local server. The server processes the text using a set of predefined regular expressions and returns the result to Claude. **Your data is processed locally and is not sent to any third party.**

## Installation

This project uses modern Python packaging with `pyproject.toml`. You can use `pip` or `uv` for installation. A virtual environment is strongly recommended.

**Prerequisites:**
* [Git](https://git-scm.com/downloads)
* [Python 3.9+](https://www.python.org/downloads/)

**Step-by-step Installation:**

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/ISOLATEDMAN/MiniSecure-MCP.git](https://github.com/ISOLATEDMAN/MiniSecure-MCP.git)
    cd MiniSecure-MCP
    ```

2.  **Create and activate a virtual environment:**
    This creates an isolated environment for the project's dependencies, which is a critical best practice.
    ```bash
    # Create the virtual environment
    python3 -m venv .venv

    # Activate it (macOS/Linux)
    source .venv/bin/activate
    
    # Activate it (Windows)
    # .\.venv\Scripts\activate
    ```
    Your terminal prompt should now start with `(.venv)`.

3.  **Install dependencies:**
    This command reads the `pyproject.toml` file and installs the required packages (like `mcp-fastmcp`) into your virtual environment. The `-e` flag installs it in "editable" mode, which is great for development.

    * **Using `pip`:**
        ```bash
        pip install -e .
        ```
    * **Using `uv` (recommended, faster):**
        If you don't have `uv`, install it with `pip install uv`.
        ```bash
        uv pip install -e .
        ```

## Usage: Integrating with Claude

To make these tools available in Claude, you need to create a `claude-tools.json` file in a specific location on your computer.

1.  **Find your Claude tools directory:**
    * **macOS:** `~/.config/claude-tools/`
    * **Windows:** `%APPDATA%\claude-tools\`
    * **Linux:** `~/.config/claude-tools/`

2.  **Create the `claude-tools.json` file:**
    Inside that directory, create a file named `claude-tools.json` and paste the following content into it.

    **Important:** You **must** replace `/path/to/your/clone/MiniSecure-MCP` with the actual, absolute path to where you cloned the repository on your machine.

    ```json
    {
      "mcpServers": {
        "privacy-guardian-server": {
          "command": "/path/to/your/clone/MiniSecure-MCP/.venv/bin/python",
          "args": [
            "/path/to/your/clone/MiniSecure-MCP/my_mcp_server.py"
          ],
          "info": {
            "displayName": "Privacy Guardian",
            "description": "A local server to scan, redact, and manage private information in your conversations.",
            "publisher": "Your Name"
          }
        }
      }
    }
    ```

3.  **Restart Claude:**
    Close and reopen the Claude desktop application. Your new "Privacy Guardian" tools should now be available for use!

## Tool Examples

Here's how you might use the tools in a conversation with Claude.

#### `scan_for_private_data`
> **User:** @Privacy Guardian scan_for_private_data "My email is test@example.com and my number is 123-456-7890."

> **Tool Output:**
> ```json
> {
>   "patterns_found": {
>     "EMAIL": [
>       "test@example.com"
>     ],
>     "PHONE_NUMBER": [
>       "123-456-7890"
>     ]
>   },
>   "sensitive_data_detected": true
> }
> ```

#### `redact_private_data`
> **User:** @Privacy Guardian redact_private_data "Send the invoice to j.doe@email.com, card number 4111-1111-1111-1111."

> **Tool Output:**
> ```json
> {
>   "redacted_text": "Send the invoice to [REDACTED], card number [REDACTED]."
> }
> ```

#### `quick_privacy_check`
> **User:** @Privacy Guardian quick_privacy_check "This text seems safe."

> **Tool Output:**
> ```json
> {
>   "private_data_found": false
> }
> ```

## Contributing

Contributions are welcome! If you have ideas for new patterns, features, or improvements, please feel free to:
1.  Open an issue on GitHub to discuss the change.
2.  Fork the repository and submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
