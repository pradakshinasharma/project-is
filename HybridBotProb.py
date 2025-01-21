from typing import Optional, List
from schnapsen.deck import Card
from schnapsen.game import Bot, PlayerPerspective, Move, GamePhase
from schnapsen.bots.minimax import MiniMaxBot
from schnapsen.bots.ml_bot import MLPlayingBot
import pathlib
import random

class HybridBotProb(Bot):
    def __init__(self, rng: random.Random, model_location: Optional[pathlib.Path]) -> None:
        """
        Initialize the hybrid bot with both ML (Phase 1) and Minimax (Phase 2) capabilities
        """
        # Initialize minimax bot for phase 2
        self.delegate_phase2 = MiniMaxBot(rng)
        
        # Handle ML bot model for phase 1
        if model_location is None:
            # Get the base directory (src/schnapsen)
            base_dir = pathlib.Path(__file__).parent.parent
            model_location = base_dir / "ML_models" / 'test_model'
            
        # Create ML bot for phase 1
        self.delegate_phase1 = MLPlayingBot(model_location=model_location)
        # Store RNG
        self.rng = rng

    def get_move(self, perspective: PlayerPerspective, leader_move: Optional[Move]) -> Move:
        """Get the next move based on current game phase"""
        if perspective.get_phase() == GamePhase.TWO:
            return self.delegate_phase2.get_move(perspective, leader_move)
        else:
            return self.delegate_phase1.get_move(perspective, leader_move)

    def estimate_opponent_hand(self, perspective: PlayerPerspective) -> List[Card]:
        """
        Estimate the opponent's hand based on known information
        """
        # Get all cards we've seen so far
        seen_cards = set(perspective.seen_cards(leader_move=None))
        
        # Get known cards in opponent's hand
        known_opponent_cards = set(perspective.get_known_cards_of_opponent_hand())
        
        # Get our own hand
        my_hand = set(perspective.get_hand())
        
        # All unseen cards are possible cards in opponent's hand (excluding our own hand)
        possible_unknown_cards = seen_cards - my_hand - known_opponent_cards
        
        # Combine known opponent cards with a random selection of possible unknown cards
        opponent_hand_size = perspective.get_opponent_hand_size()
        num_unknown_cards = opponent_hand_size - len(known_opponent_cards)
        
        # Convert to list for sampling
        possible_unknown_cards_list = list(possible_unknown_cards)
        
        # Ensure we don't try to sample more cards than available
        num_unknown_cards = min(num_unknown_cards, len(possible_unknown_cards_list))
        sampled_unknown_cards = self.rng.sample(possible_unknown_cards_list, num_unknown_cards)
        
        # Combine known and sampled cards
        estimated_hand = list(known_opponent_cards) + sampled_unknown_cards
        
        return estimated_hand