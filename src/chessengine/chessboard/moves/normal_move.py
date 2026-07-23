




from abc import ABC

from chessengine.chessboard.moves.move import Move


class NormalMove(Move):
    def __init__(self, board, moved_piece, destination_coordinate, strategy):
        self.board = board
        self.moved_piece = moved_piece
        self.destination_coordinate = destination_coordinate
        self.strategy = strategy

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self)