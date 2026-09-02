import subprocess


class AppController:

    def __init__(self):
        self.apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        }

    def open_app(self, app_name):

        app_name = app_name.strip().lower()

        print(f"[AppController] Requested app: {app_name!r}")
        print(f"[AppController] Available apps: {list(self.apps.keys())}")

        if app_name in self.apps:
            print(
                f"[AppController] Launching: {self.apps[app_name]}"
            )

            subprocess.Popen(self.apps[app_name])

            return True

        print(
            f"[AppController] App not found: {app_name!r}"
        )

        return False