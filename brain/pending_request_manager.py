class PendingRequestManager:

    def __init__(self):
        self.request = None

    def set(self, request):
        self.request = request

    def get(self):
        return self.request

    def clear(self):
        self.request = None

    def has_pending(self):
        return self.request is not None