from typing import Optional
from schnapsen.game import Bot, PlayerPerspective, Move, GamePhase
from schnapsen.bots.minimax import MiniMaxBot
from schnapsen.bots.ml_bot import MLPlayingBot
import pathlib

class HybridBotProb(Bot):
    def __init__(self, model_location: Optional[pathlib.Path] = None):
        """
        Initialize the hybrid bot with both ML (Phase 1) and Minimax (Phase 2) capabilities
        """
        # Initialize minimax bot for phase 2
        self.delegate_phase2 = MiniMaxBot()
        # Handle ML bot model for phase 1
        if model_location is None:
            # Get the base directory (src/schnapsen)
            base_dir = pathlib.Path(__file__).parent.parent
            model_location = base_dir / "ML_models" / 'test_model'
            
        # Create ML bot for phase 1
        self.delegate_phase1 = MLPlayingBot(model_location=model_location)
         # Track cards played
        self.cards_played: List[Card] = []

    def get_move(self, perspective: PlayerPerspective, leader_move: Optional[Move]) -> Move:
        # Update cards played
        if leader_move:
            self.cards_played.append(leader_move.card)
        
        # Estimate opponent's hand
        opponent_hand_estimate = self.estimate_opponent_hand(perspective)
        
        if perspective.get_phase() == GamePhase.TWO:
            return self.delegate_phase2.get_move(perspective, leader_move)
        else:
            return self.delegate_phase1.get_move(perspective, leader_move)

    def estimate_opponent_hand(self, perspective: PlayerPerspective) -> List[Card]:
        all_cards = set(Card.get_all_cards())
        my_hand = set(perspective.get_hand())
        known_cards = set(self.cards_played)
        unknown_cards = all_cards - my_hand - known_cards
        
        # Simple probability calculation: assume all unknown cards are equally likely
        opponent_hand_size = perspective.get_opponent_hand_size()
        opponent_hand_estimate = random.sample(unknown_cards, opponent_hand_size)
        
        return opponent_hand_estimate