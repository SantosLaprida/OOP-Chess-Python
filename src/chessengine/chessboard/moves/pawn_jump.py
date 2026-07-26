
from abc import ABC

from chessengine.chessboard.moves.move import Move
from chessengine.chessboard.moves.strategies.pawn_jump_strategy import PawnJumpMoveStrategy


class PawnJumpMove(Move):
    def __init__(self, board, moved_piece, destination_coordinate):
        super().__init__(board, moved_piece, destination_coordinate)
        self.strategy = PawnJumpMoveStrategy()

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self)