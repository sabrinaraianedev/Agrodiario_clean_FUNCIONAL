class DeleteFazendaInputDTO:
    def __init__(self, id: str):
        self.id = id


class DeleteFazendaOutputDTO:
    def __init__(self, success: bool, message: str):
        self.success = success
        self.message = message
