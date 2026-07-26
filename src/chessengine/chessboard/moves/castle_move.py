
from abc import ABC

from chessengine.chessboard.moves.move import Move
from chessengine.chessboard.moves.strategies.execution_strategy import MoveExecutionStrategy


class CastleMove(Move):
    def __init__(self, board, moved_piece, destination_coordinate, castle_rook, castle_rook_destination):
        super().__init__(board, moved_piece, destination_coordinate)
        self.castle_rook = castle_rook
        self.castle_rook_destination = castle_rook_destination
        self.strategy = MoveExecutionStrategy()

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, 
                                     self, self.castle_rook, self.castle_rook_destination)