"""Create a bot in a separate .py and import them here, so that one can simply import
it by from schnapsen.bots import MyBot.
"""
from .rand import RandBot
from .alphabeta import AlphaBetaBot
from .rdeep import RdeepBot
from .ml_bot import MLDataBot, MLPlayingBot, train_ML_model
from .gui.guibot import SchnapsenServer
from .minimax import MiniMaxBot
from .bully_bot import BullyBot
from .HybridBot import HybridBot
from .HybridBotProb import HybridBotProb
from .train_HybridBot import train_bot
from .HybridBotTrump import HybridBotTrump
from .HybridBotEndgame import HybridBotEndgame
__all__ = ["RandBot", "AlphaBetaBot", "RdeepBot", "MLDataBot", 
           "MLPlayingBot", "train_ML_model", "SchnapsenServer", "MiniMaxBot", 
           "BullyBot","HybridBot","train_bot","HybridBotProb"
           ,"HybridBotTrump","HybridBotEndgame"]
