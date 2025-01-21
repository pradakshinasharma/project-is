from schnapsen.game import Bot, PlayerPerspective, Move, GamePhase, RegularMove, Marriage, TrumpExchange, Card
from schnapsen.bots.minimax import MiniMaxBot
from schnapsen.bots.ml_bot import MLPlayingBot
import pathlib
import random
from typing import Optional

class HybridBotEndgame(Bot):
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

    def is_endgame(self, perspective: PlayerPerspective) -> bool:
        """
        Determine if the game is in its final rounds.
        
        :param perspective: The current player's perspective
        :return: True if the game is in its final rounds, False otherwise
        """
        # Example condition: less than 5 cards left in the deck
        return len(perspective.get_hand()) <= 5

    def get_move(self, perspective: PlayerPerspective, leader_move: Optional[Move]) -> Move:
        if perspective.get_phase() == GamePhase.TWO:
            return self.delegate_phase2.get_move(perspective, leader_move)
        else:
            if self.is_endgame(perspective):
                return self.get_endgame_move(perspective, leader_move)
            return self.delegate_phase1.get_move(perspective, leader_move)

    def get_endgame_move(self, perspective: PlayerPerspective, leader_move: Optional[Move]) -> Move:
        """
        Get the move for the endgame strategy, focusing on high-value cards.
        
        :param perspective: The current player's perspective
        :param leader_move: The move made by the leader, if any
        :return: The chosen move
        """
        valid_moves = perspective.valid_moves()
        # Prioritize high-value cards
        high_value_move = max(valid_moves, key=lambda move: self.get_move_value(move))
        return high_value_move

    def get_move_value(self, move: Move) -> int:
        """
        Get the value of a move based on the cards involved.
        
        :param move: The move to evaluate
        :return: The value of the move
        """
        if isinstance(move, RegularMove):
            return move.card.rank.value
        elif isinstance(move, Marriage):
            return sum(card.rank.value for card in move._cards())
        elif isinstance(move, TrumpExchange):
            return move.jack.rank.value
        else:
            return 0