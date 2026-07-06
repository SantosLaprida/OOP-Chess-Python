from chessengine.chessboard.moves.strategies.execution_strategy import MoveExecutionStrategy
from chessengine.chessboard.boardutils import BoardUtils
from chessengine.chessboard.board import Board
from chessengine.chessboard.alliance import Alliance



class PawnJumpMoveStrategy(MoveExecutionStrategy):


    def execute(self, board, moved_piece, destination_coordinate, move):

        builder = Board.Builder()
        for piece in board.get_current_player().get_active_pieces():
            
            if not moved_piece == piece:
                builder.set_piece(piece)
   
        for piece in board.get_current_player().get_opponent().get_active_pieces():
            builder.set_piece(piece)

        moved_pawn = moved_piece.move_piece(move)
        builder.set_castling_rights(board.white_can_castle_kingside, board.white_can_castle_queenside, 
                                    board.black_can_castle_kingside, board.black_can_castle_queenside)
        builder.set_piece(moved_pawn)
        builder.set_en_passant_pawn(moved_pawn)
        builder.set_move_maker(board.get_current_player().get_opponent().get_alliance())

        if board.get_current_player().get_alliance() == Alliance.BLACK:
            builder.set_fullmove_counter(board.get_fullmove_counter() + 1)
        else:
            builder.set_fullmove_counter(board.get_fullmove_counter())

        new_board = builder.build()
        return new_board