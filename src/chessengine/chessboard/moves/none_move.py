
from chessengine.chessboard.moves.move import Move


class NoneMove(Move):
    def __init__(self):
        super().__init__(None, None, -1, None)

    def execute(self):
        raise RuntimeError("Cannot execute")