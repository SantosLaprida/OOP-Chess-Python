from chessengine.chessboard.moves.strategies.execution_strategy import MoveExecutionStrategy
from chessengine.chessboard.boardutils import BoardUtils
from chessengine.chessboard.board import Board
from chessengine.chessboard.alliance import Alliance
from chessengine.pieces.pawn import Pawn


class EnPassantMoveStrategy(MoveExecutionStrategy):

    def execute(self, board, moved_piece, destination_coordinate, move, attacked_piece):
        builder = Board.Builder()

        for piece in board.get_current_player().get_active_pieces():
            if not moved_piece == piece:
                builder.set_piece(piece)    
   
        for piece in board.get_current_player().get_opponent().get_active_pieces():
            if not attacked_piece == piece:
                builder.set_piece(piece)

        print("destination coordinate: ", destination_coordinate)
        pawn = Pawn(destination_coordinate, moved_piece.get_piece_alliance())
        

        # moved_pawn = moved_piece.move_piece(move)
        # print(f"Moved pawn: {moved_pawn.get_piece_position()}")
        builder.set_piece(pawn)
        print(f"Moved pawn: {pawn.get_piece_position()}")
        builder.set_move_maker(board.get_current_player().get_opponent().get_alliance())

        if board.get_current_player().get_alliance() == Alliance.BLACK:
            builder.set_fullmove_counter(board.get_fullmove_counter() + 1)
        else:
            builder.set_fullmove_counter(board.get_fullmove_counter())

        new_board = builder.build()
        return new_board