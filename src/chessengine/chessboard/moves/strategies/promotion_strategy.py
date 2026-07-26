from chessengine.chessboard.moves.strategies.execution_strategy import MoveExecutionStrategy
from chessengine.chessboard.boardutils import BoardUtils
from chessengine.chessboard.board import Board
from chessengine.chessboard.alliance import Alliance


class PromotionMoveStrategy(MoveExecutionStrategy):
    
    def __init__(self, promoted_piece):
        self.promoted_piece = promoted_piece

    def execute(self, board, moved_piece, destination_coordinate, move, attacked_piece=None):
        
        builder = Board.Builder()

        for piece in board.get_current_player().get_active_pieces():
            if not moved_piece == piece:
                builder.set_piece(piece)
   
        for piece in board.get_current_player().get_opponent().get_active_pieces():
            if not attacked_piece == piece:
                '''
                Skip the attacked piece
                '''
                builder.set_piece(piece)

        K, Q, k, q = BoardUtils.adjust_castling_rights(board, moved_piece)
        builder.set_castling_rights(K, Q, k, q)


        builder.set_piece(moved_piece.move_piece(move, self.promoted_piece)) 
        builder.set_move_maker(board.get_current_player().get_opponent().get_alliance())

        if board.get_current_player().get_alliance() == Alliance.BLACK:
            builder.set_fullmove_counter(board.get_fullmove_counter() + 1)
        else:
            builder.set_fullmove_counter(board.get_fullmove_counter())

        new_board = builder.build()
        
        return new_board
