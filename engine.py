# engine.py

import chess
import chess.engine

class Engine:
    def __init__(self, path, depth=12):
        self.engine = chess.engine.SimpleEngine.popen_uci(path)
        self.depth = depth

    def analyse(self, board, time_limit, multipv):
        info = self.engine.analyse(
            board,
            chess.engine.Limit(time=time_limit),
            multipv=multipv
        )
        return info

    def quit(self):
        self.engine.quit()
