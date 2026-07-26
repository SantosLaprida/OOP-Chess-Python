
from abc import ABC

from chessengine.chessboard.move import Move
from chessengine.chessboard.moves.strategies.capture_strategy import CaptureMoveStrategy


class CaptureMove(Move):
    def __init__(self, board, moved_piece, destination_coordinate, attacked_piece):
        super().__init__(board, moved_piece, destination_coordinate)
        self.attacked_piece = attacked_piece
        self.strategy = CaptureMoveStrategy()

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self, self.attacked_piece)