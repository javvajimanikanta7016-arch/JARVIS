import subprocess


class AppController:
    def __init__(self):
        # These application mappings currently support Windows only.
        self.apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        }

    def open_app(self, app_name):
        executable = self.apps.get(app_name.strip().lower())
        if executable is None:
            return False
        try:
            subprocess.Popen(executable)
        except OSError:
            return False
        return True
