
from abc import ABC

from chessengine.chessboard.moves.move import Move
from chessengine.chessboard.moves.strategies.normal_strategy import NormalMoveStrategy


class NormalMove(Move):
    def __init__(self, board, moved_piece, destination_coordinate):
        super().__init__(board, moved_piece, destination_coordinate)
        self.strategy = NormalMoveStrategy()

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self)


    
    