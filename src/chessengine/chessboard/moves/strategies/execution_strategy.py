from abc import ABC, abstractmethod


class MoveExecutionStrategy(ABC):
    @abstractmethod
    def execute(self, board, moved_piece, destination_coordinate, **kwargs):
        pass
    