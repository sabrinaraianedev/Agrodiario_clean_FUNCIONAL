class DeleteTalhaoInputDTO:
    def __init__(self, id: str):
        self.id = id


class DeleteTalhaoOutputDTO:
    def __init__(self, success: bool, message: str):
        self.success = success
        self.message = message
