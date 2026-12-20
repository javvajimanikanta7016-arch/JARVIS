"""Manual Windows app-launch diagnostic; not run during test collection."""

if __name__ == "__main__":
    from automation.app_controller import AppController

    print("Launched:", AppController().open_app("notepad"))
