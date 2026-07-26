from chessengine.chessboard.moves.none_move import NoneMove


class MoveFactory:
    def __init__(self):
        raise RuntimeError("MoveFactory should not be instantiated")
    
    @staticmethod
    def create_move(board, current_coordinate, destination_coordinate):
        from chessengine.chessboard.moves.none_move import NoneMove

        moves = []

        for move in board.get_all_legal_moves():
            if move.get_current_coordinate() == current_coordinate and move.get_destination_coordinate() == destination_coordinate:
                moves.append(move)
        
        if len(moves) == 1:
            return moves[0]

        if len(moves) > 1:
            # If there is more than 1 move, means that there are promotions
            return moves

        return NoneMove()