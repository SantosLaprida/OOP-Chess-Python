import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from chessengine.chessboard.moves.en_passant_move import EnPassantMove
from chessengine.chessboard.board import Board
from chessengine.chessboard.moves.move_factory import MoveFactory
from chessengine.chessboard.moves.castle_move import CastleMove
from chessengine.chessboard.moves.none_move import NoneMove
from chessengine.chessboard.moves.normal_move import NormalMove
from chessengine.chessboard.moves.pawn_jump import PawnJumpMove
from chessengine.chessboard.boardutils import BoardUtils


# python strategy_test.py
def main():

    initial_board = Board.create_standard_board()
    print(initial_board)

    square = initial_board.get_square("g1")
    destination_square = initial_board.get_square("f3")

    print(f"Square g1 is occupied: {square.is_square_occupied()}")

    move = NormalMove(initial_board, square.get_piece(), destination_square.get_square_coordinate())

    new_board = move.execute()

    print("***********************************")
    print(new_board)

    move = PawnJumpMove(new_board, new_board.get_square("e7").get_piece(), new_board.get_square("e5").get_square_coordinate())

    new_board = move.execute()

    print("***********************************")
    print(new_board)
    

    
    fen = "rnbqkbnr/ppp2ppp/8/3pP3/3p4/8/PPP2PPP/RNBQKBNR w KQkq d6 0 4"
    print(f"FEN: {fen}")
    board = BoardUtils.fen_to_board(fen)
    fen = BoardUtils.generate_fen(board)
    print(f"FEN: {fen}")
    print(board)
    print(board.get_en_passant())

    move = EnPassantMove(board, board.get_square("e5").get_piece(), board.get_square(19).get_square_coordinate(), board.get_en_passant())
    b = move.execute()
    print(b)
    

    

if __name__ == '__main__':
    main()
    #ChessApp().run()
