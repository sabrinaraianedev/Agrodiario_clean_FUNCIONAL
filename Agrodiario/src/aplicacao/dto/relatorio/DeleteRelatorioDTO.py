class DeleteRelatorioInputDTO:
    def __init__(self, id: str):
        self.id = id


class DeleteRelatorioOutputDTO:
    def __init__(self, success: bool, message: str):
        self.success = success
        self.message = message
