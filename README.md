
# Todoist Helper

A simple desktop application for macOS that allows you to quickly create tasks in Todoist without opening the main application or website.

## Features

- **Quick Task Creation:** A minimal interface with fields for task title and description.
- **Project Selection:** A dropdown menu to select the Todoist project for the new task.
- **Due Date Picker:** A calendar widget to easily select a due date.
- **API Key Caching:** Securely saves your Todoist API token so you only have to enter it once.
- **Keyboard Shortcut Launch:** Can be configured to launch from a global keyboard shortcut.

## Setup and Installation

1.  **Clone or download the repository.**

2.  **Install Dependencies:** Open a terminal in the project directory and run the following command to install the necessary Python libraries:
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

To run the application, execute the following command in your terminal from the project directory:

```bash
python main.py
```

The first time you run the app, you will be prompted to enter your Todoist API token. You can find your token in the Todoist web app under **Settings** > **Integrations** > **API token**.

## How to Create a Keyboard Shortcut

You can launch this application with a custom keyboard shortcut from anywhere in macOS by creating a Quick Action.

### Part 1: Create a Quick Action with Automator

First, we'll wrap the Python script in an action that the system can run.

1.  **Find your Python executable path:** Open your **Terminal** and run the following command. This is needed to ensure the script runs with the correct version of Python.
    ```bash
    which python
    ```
    Copy the full path that it prints (e.g., `/usr/local/bin/python` or `/opt/homebrew/bin/python`).

2.  **Open Automator:** Find it in your `Applications` folder or search with Spotlight (`⌘ + Space`).

3.  **Create a New Document:** When prompted, click **New Document**.

4.  **Choose "Quick Action":** Select this document type and click **Choose**.

5.  **Configure the Quick Action:**
    *   At the top of the workflow area, set the dropdown "Workflow receives current" to **no input**.
    *   In the "in" dropdown, leave it as **any application**.

6.  **Add "Run Shell Script" Action:**
    *   In the library on the left, find the **Run Shell Script** action and drag it into the workflow area on the right.

7.  **Enter the Command:** In the **Run Shell Script** text box, paste the following command. **Important:** Replace `/path/to/your/python` with the actual path you copied in step 1.

    ```bash
    /path/to/your/python /Users/andrewrife/development/code/todoist-helper/main.py
    ```

8.  **Save the Quick Action:**
    *   Go to **File** > **Save**.
    *   Name it something descriptive, like `Launch Quick Todoist`, and click **Save**.

### Part 2: Assign a Keyboard Shortcut

Now we'll link your new Quick Action to a key combination.

1.  **Open System Settings:** Click the Apple menu  > **System Settings**.
2.  **Go to Keyboard:** Click on **Keyboard** in the sidebar.
3.  **Open Keyboard Shortcuts:** Click the **Keyboard Shortcuts...** button.
4.  **Select "Services":** In the window that appears, select **Services** from the left-hand menu.
5.  **Find Your Quick Action:** In the list on the right, scroll down to the **General** section. You should see the "Launch Quick Todoist" action you just created.
6.  **Add the Shortcut:**
    *   Click on your action in the list.
    *   Click the "Add Shortcut" button and press the key combination you want to use (e.g., `Control + Option + Command + T`).
7.  **Close the windows.**

Your keyboard shortcut is now active. Pressing it will launch the Todoist Helper application.
