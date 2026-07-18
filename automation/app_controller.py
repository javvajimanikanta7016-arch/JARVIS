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

        if app_name in self.apps:
            subprocess.Popen(self.apps[app_name])
            return True

        return False