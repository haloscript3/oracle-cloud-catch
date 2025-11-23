# Oracle Cloud Free Instance Bot (Auto-Clicker)

This script is designed to automate the process of clicking the "Create"
button on Oracle Cloud when trying to provision "Always Free" instances
(Arm/Ampere or AMD). It helps bypass the "Out of Capacity" errors by
retrying automatically without manual intervention.

The bot utilizes Selenium to attach to an existing Chrome session via
Remote Debugging. This allows you to handle the login and MFA steps
manually and lets the bot handle the repetitive clicking.

## Technical Details

### Deep Scan Technical Description

The bot performs a hierarchical DOM scanning workflow:

1.  It first analyzes the main document structure (top-level DOM) to
    search for the target button element.
2.  If the element is not detected, the bot enumerates every available
    `iframe` within the page and recursively inspects their internal DOM
    trees.
3.  The click operation is executed within whichever document context
    (main DOM or nested iframe) the target element is successfully
    resolved.

## Prerequisites

You need Python installed. Install the required dependencies using pip:

``` bash
pip install selenium webdriver-manager
```

## Chrome Remote Debugging Commands

To run this bot, you must start Chrome with specific flags. Choose the
command for your operating system below.

### Windows

Ensure you create the folder
C:`\selenium`{=tex}`\ChromeProfile `{=tex}first.

    "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\selenium\ChromeProfile"

### macOS

Ensure you create the folder \$HOME/selenium/ChromeProfile first.

    /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222 --user-data-dir="$HOME/selenium/ChromeProfile"

## Setup & Usage Guide

### Step 1: Close Chrome Completely

Ensure all Google Chrome windows are closed.

Windows: Check Task Manager to ensure no chrome.exe processes are
running.

macOS: Right-click the Chrome icon in the dock and select "Quit".

### Step 2: Create the Profile Directory

Create the folder where Chrome will store the temporary profile data (if
it doesn't exist yet).

Windows: C:`\selenium`{=tex}`\ChromeProfile  `{=tex} macOS:
\~/selenium/ChromeProfile

### Step 3: Start Chrome in Debug Mode

Open your Terminal (CMD/PowerShell on Windows, Terminal on macOS) and
paste the command relevant to your OS from the commands section above.

A fresh Chrome window will open.

### Step 4: Configure Oracle Cloud Instance

In this new Chrome window, log in to your Oracle Cloud account.

Navigate to Instances -\> Create Instance.

Select your desired Shape (e.g., VM.Standard.A1.Flex) and Image.

Configure your SSH keys and networking settings.

Scroll down to the bottom of the page until the Create button is
visible.

### Step 5: Run the Bot

Once the browser is ready, run the Python script:

    python bot.py

The console should display: Connected to Chrome successfully.

## Configuration

You can adjust the following variables inside bot.py:

-   CHECK_INTERVAL = 125\
-   DEBUG_PORT (default: 127.0.0.1:9222)

## Disclaimer

This script is for educational and personal use only. Please ensure you
comply with Oracle Cloud's terms of service.
