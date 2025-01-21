from typing import Optional
from schnapsen.game import Bot, PlayerPerspective, Move, GamePhase, TrumpExchange, Marriage
import pathlib
import random
from schnapsen.bots.minimax import MiniMaxBot
from schnapsen.bots.ml_bot import MLPlayingBot

class HybridBotTrump(Bot):
    def __init__(self, rng: random.Random, model_location: Optional[pathlib.Path] = None):
        super().__init__(name="HybridBotTrump")
        if model_location is None:
            base_dir = pathlib.Path(__file__).parent.parent
            model_location = base_dir / "ML_models" / 'test_model'
        
        self.delegate_phase1 = MLPlayingBot(model_location=model_location)
        self.delegate_phase2 = MiniMaxBot(rng)

    def get_move(self, perspective: PlayerPerspective, leader_move: Optional[Move]) -> Move:
        trump_suit = perspective.get_trump_suit()
        hand = perspective.get_hand()
        
        # Count trump cards in hand
        trump_cards = [card for card in hand if card.suit == trump_suit]
        trump_strength = sum(card.rank.value for card in trump_cards)
        
        possible_moves = perspective.valid_moves()
        
        # Separate moves by type
        trump_moves = []
        for move in possible_moves:
            if isinstance(move, Marriage):
                # Get the queen's suit (which is same as king's suit) in the marriage
                marriage_cards = move._cards()
                if marriage_cards[0].suit == trump_suit:
                    trump_moves.append(move)
            elif isinstance(move, TrumpExchange):
                trump_moves.append(move)
            else:  # Regular move
                if move.card.suit == trump_suit:
                    trump_moves.append(move)
        
        if perspective.get_phase() == GamePhase.TWO:
            # Get base move from minimax
            move = self.delegate_phase2.get_move(perspective, leader_move)
            
            if leader_move and trump_moves:
                # Filter for non-marriage trump moves when responding
                regular_trump_moves = [m for m in trump_moves 
                                     if not isinstance(m, Marriage) 
                                     and not isinstance(m, TrumpExchange)]
                if regular_trump_moves and trump_strength > 10:
                    return regular_trump_moves[0]
            return move
        else:
            # Get base move from ML bot
            move = self.delegate_phase1.get_move(perspective, leader_move)
            
            if not leader_move and trump_moves and trump_strength > 10:
                # Prioritize moves: Marriage in trump > Trump exchange > High trump card
                trump_marriages = [m for m in trump_moves if isinstance(m, Marriage)]
                if trump_marriages:
                    return trump_marriages[0]
                
                exchanges = [m for m in trump_moves if isinstance(m, TrumpExchange)]
                if exchanges:
                    return exchanges[0]
                
                regular_trump_moves = [m for m in trump_moves 
                                     if not isinstance(m, Marriage) 
                                     and not isinstance(m, TrumpExchange)]
                if regular_trump_moves:
                    return max(regular_trump_moves, key=lambda m: m.card.rank.value)
            
            return move