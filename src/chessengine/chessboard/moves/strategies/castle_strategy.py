from chessengine.chessboard.moves.strategies.execution_strategy import MoveExecutionStrategy
from chessengine.chessboard.boardutils import BoardUtils
from chessengine.chessboard.alliance import Alliance
from chessengine.chessboard.board import Board
from chessengine.pieces.rook import Rook

class CastleMoveStrategy(MoveExecutionStrategy):


    def execute(self, board, moved_piece, destination_coordinate, move, castle_rook, castle_rook_destination):
        builder = Board.Builder()

        for piece in board.get_current_player().get_active_pieces():
            if not moved_piece == piece and not castle_rook == piece:
                builder.set_piece(piece)
   
        for piece in board.get_current_player().get_opponent().get_active_pieces():
            builder.set_piece(piece)

        if moved_piece.get_piece_alliance() == Alliance.WHITE:
            builder.set_castling_rights(False, False, board.black_can_castle_kingside, board.black_can_castle_queenside)
        else:
            builder.set_castling_rights(board.white_can_castle_kingside, board.white_can_castle_queenside, False, False)

        builder.set_piece(moved_piece.move_piece(move)) 
        rook = Rook(castle_rook_destination, castle_rook.get_piece_alliance())
        builder.set_piece(rook)
        rook.is_first_move = False
        builder.set_move_maker(board.get_current_player().get_opponent().get_alliance())

        if board.get_current_player().get_alliance() == Alliance.BLACK:
            builder.set_fullmove_counter(board.get_fullmove_counter() + 1)
        else:
            builder.set_fullmove_counter(board.get_fullmove_counter())
        new_board = builder.build()
        return new_board