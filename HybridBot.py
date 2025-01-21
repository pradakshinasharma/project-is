from typing import Optional
from schnapsen.game import Bot, PlayerPerspective, Move, GamePhase
from schnapsen.bots.minimax import MiniMaxBot
from schnapsen.bots.ml_bot import MLPlayingBot
import pathlib
import random

class HybridBot(Bot):
    def __init__(self, rng: random.Random, model_location: Optional[pathlib.Path] = None):
        """
        Initialize the hybrid bot with both ML (Phase 1) and Minimax (Phase 2) capabilities
        
        :param rng: Random number generator
        :param model_location: Optional path to the trained ML model
        """
        super().__init__(name="HybridBot")
        # Initialize minimax bot for phase 2
        self.delegate_phase2 = MiniMaxBot(rng)
        
        # Handle ML bot model for phase 1
        if model_location is None:
            # Get the base directory (src/schnapsen)
            base_dir = pathlib.Path(__file__).parent.parent
            model_location = base_dir / "ML_models" / 'test_model'
            
        # Create ML bot for phase 1
        self.delegate_phase1 = MLPlayingBot(model_location=model_location)

    def get_move(self, perspective: PlayerPerspective, leader_move: Optional[Move]) -> Move:
        if perspective.get_phase() == GamePhase.TWO:
            return self.delegate_phase2.get_move(perspective, leader_move)
        else:
            return self.delegate_phase1.get_move(perspective, leader_move)