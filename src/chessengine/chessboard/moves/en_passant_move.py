
from abc import ABC

from chessengine.chessboard.moves.en_passant_move import Move


class EnPassantMove(Move):
    def __init__(self, board, moved_piece, destination_coordinate, attacked_piece, strategy):
        self.board = board
        self.moved_piece = moved_piece
        self.destination_coordinate = destination_coordinate
        self.attacked_piece = attacked_piece
        self.strategy = strategy

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self, self.attacked_piece)