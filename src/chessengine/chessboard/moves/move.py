
from abc import ABC


class Move(ABC):
    def __init__(self, board, moved_piece, destination_coordinate):
        self.board = board
        self.moved_piece = moved_piece
        self.destination_coordinate = destination_coordinate

    def execute(self):
        return self.strategy.execute(self.board, self.moved_piece, self.destination_coordinate, self, self.attacked_piece)

    def get_moved_piece(self):
        return self.moved_piece

    def get_destination_coordinate(self):
        return self.destination_coordinate


    def __str__(self):
        return f"Move: {self.moved_piece.get_piece_position()} to {self.destination_coordinate}"