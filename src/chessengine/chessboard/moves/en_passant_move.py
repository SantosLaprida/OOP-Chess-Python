
from abc import ABC

from chessengine.chessboard.moves.move import Move
from chessengine.chessboard.moves.strategies.en_passant_strategy import EnPassantMoveStrategy


class EnPassantMove(Move):

    def __init__(self, board, moved_piece, destination_coordinate, attacked_piece):
        super().__init__(board, moved_piece, destination_coordinate)
        self.attacked_piece = attacked_piece
        self.strategy = EnPassantMoveStrategy()

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self, self.attacked_piece)