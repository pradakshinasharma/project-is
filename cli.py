import random
import pathlib
from typing import Optional
import click
from schnapsen.bots import MLDataBot, RandBot
from schnapsen.game import (Bot,
                            SchnapsenGamePlayEngine)
from schnapsen.bots.HybridBot import HybridBot
from schnapsen.bots.HybridBotProb import HybridBotProb
from schnapsen.bots.HybridBotTrump import HybridBotTrump
from schnapsen.bots.HybridBotEndgame import HybridBotEndgame
from schnapsen.bots.bully_bot import BullyBot
import time

@click.group()
def main() -> None:
    """Various Schnapsen Game Examples"""

@main.command()
def baseline_comparison():
    """Play a game between a HybridBot and a BullyBot."""
    # Use current time as base seed
    base_seed = int(time.time())
    print(f"Base seed for this session: {base_seed}")
    
    # Create RNG for bot initialization
    init_rng = random.Random(base_seed)
    
    model_location = pathlib.Path(__file__).parent.parent / "src" / "schnapsen" / "ML_models" / "test_model"
    print(f"Model location: {model_location}")
    
    # Initialize bots with different random seeds
    hybrid_bot = HybridBot(rng=random.Random(init_rng.randint(1, 100)), model_location=model_location)
    bully_bot = BullyBot(random.Random(init_rng.randint(1, 100)))
    
    engine = SchnapsenGamePlayEngine()
    hybrid_wins = 0
    total_games = 100
    
    for game_number in range(1, total_games + 1):
        # Generate unique seed for each game
        game_seed = init_rng.randint(1, 100)
        game_rng = random.Random(game_seed)
        
        if game_number % 2 == 0:
            bot1, bot2 = bully_bot, hybrid_bot
            hybrid_is_player_1 = False
        else:
            bot1, bot2 = hybrid_bot, bully_bot
            hybrid_is_player_1 = True
            
        winner_bot, points, score = engine.play_game(bot1, bot2, game_rng)
        if winner_bot == hybrid_bot:
            hybrid_wins += 1
            
        print(f"Game {game_number} (seed: {game_seed}): Winner={'HybridBot' if winner_bot == hybrid_bot else 'BullyBot'}")
        if game_number % 10 == 0:
            print(f"HybridBot has won {hybrid_wins} out of {game_number} games.")
            
    print(f"\nFinal Results: HybridBot won {hybrid_wins} out of {total_games} games.")


@main.command()
def hybridbot_mod1():
    """Play a game between a HybridBotProb and a BullyBot."""
    # Use current time as base seed
    base_seed = int(time.time())
    print(f"Base seed for this session: {base_seed}")
    
    # Create RNG for bot initialization
    init_rng = random.Random(base_seed)
    
    model_location = pathlib.Path(__file__).parent.parent / "src" / "schnapsen" / "ML_models" / "test_model"
    print(f"Model location: {model_location}")
    
    # Initialize bots with different random seeds
    hybrid_bot_mod1 = HybridBotProb(rng=random.Random(init_rng.randint(1, 100)), model_location=model_location)
    bully_bot = BullyBot(random.Random(init_rng.randint(1, 100)))
    
    engine = SchnapsenGamePlayEngine()
    hybrid_wins = 0
    total_games = 100
    
    for game_number in range(1, total_games + 1):
        # Generate unique seed for each game
        game_seed = init_rng.randint(1, 100)
        game_rng = random.Random(game_seed)
        
        if game_number % 2 == 0:
            bot1, bot2 = bully_bot, hybrid_bot_mod1
            hybrid_is_player_1 = False
        else:
            bot1, bot2 = hybrid_bot_mod1, bully_bot
            hybrid_is_player_1 = True
            
        winner_bot, points, score = engine.play_game(bot1, bot2, game_rng)
        if winner_bot == hybrid_bot_mod1:
            hybrid_wins += 1
            
        print(f"Game {game_number} (seed: {game_seed}): Winner={'HybridBot_mod1' if winner_bot == hybrid_bot_mod1 else 'BullyBot'}")
        if game_number % 10 == 0:
            print(f"HybridBot_mod1 has won {hybrid_wins} out of {game_number} games.")
            
    print(f"\nFinal Results: HybridBot_mod1 won {hybrid_wins} out of {total_games} games.")

@main.command()
def hybridbot_mod2():
    """Play a game between a HybridBotTrump and a BullyBot."""
    # Use current time as base seed
    base_seed = int(time.time())
    print(f"Base seed for this session: {base_seed}")
    
    # Create RNG for bot initialization
    init_rng = random.Random(base_seed)
    
    model_location = pathlib.Path(__file__).parent.parent / "src" / "schnapsen" / "ML_models" / "test_model"
    print(f"Model location: {model_location}")
    
    # Initialize bots with different random seeds
    hybrid_bot_mod2 = HybridBotTrump(rng=random.Random(init_rng.randint(1, 100)), model_location=model_location)
    bully_bot = BullyBot(random.Random(init_rng.randint(1, 100)))
    
    engine = SchnapsenGamePlayEngine()
    hybrid_wins = 0
    total_games = 100
    
    for game_number in range(1, total_games + 1):
        # Generate unique seed for each game
        game_seed = init_rng.randint(1, 100)
        game_rng = random.Random(game_seed)
        
        if game_number % 2 == 0:
            bot1, bot2 = bully_bot, hybrid_bot_mod2
            hybrid_is_player_1 = False
        else:
            bot1, bot2 = hybrid_bot_mod2, bully_bot
            hybrid_is_player_1 = True
            
        winner_bot, points, score = engine.play_game(bot1, bot2, game_rng)
        if winner_bot == hybrid_bot_mod2:
            hybrid_wins += 1
            
        print(f"Game {game_number} (seed: {game_seed}): Winner={'HybridBot_mod2' if winner_bot == hybrid_bot_mod2 else 'BullyBot'}")
        if game_number % 10 == 0:
            print(f"HybridBot_mod2 has won {hybrid_wins} out of {game_number} games.")
            
    print(f"\nFinal Results: HybridBot_mod2 won {hybrid_wins} out of {total_games} games.")

@main.command()
def hybridbot_mod3():
    """Play a game between a HybridBotEndgame and a BullyBot."""
    # Use current time as base seed
    base_seed = int(time.time())
    print(f"Base seed for this session: {base_seed}")
    
    # Create RNG for bot initialization
    init_rng = random.Random(base_seed)
    
    model_location = pathlib.Path(__file__).parent.parent / "src" / "schnapsen" / "ML_models" / "test_model"
    print(f"Model location: {model_location}")
    
    # Initialize bots with different random seeds
    hybrid_bot_mod3 = HybridBotEndgame(rng=random.Random(init_rng.randint(1, 100)), model_location=model_location)
    bully_bot = BullyBot(random.Random(init_rng.randint(1, 100)))
    
    engine = SchnapsenGamePlayEngine()
    hybrid_wins = 0
    total_games = 100
    
    for game_number in range(1, total_games + 1):
        # Generate unique seed for each game
        game_seed = init_rng.randint(1, 100)
        game_rng = random.Random(game_seed)
        
        if game_number % 2 == 0:
            bot1, bot2 = bully_bot, hybrid_bot_mod3
            hybrid_is_player_1 = False
        else:
            bot1, bot2 = hybrid_bot_mod3, bully_bot
            hybrid_is_player_1 = True
            
        winner_bot, points, score = engine.play_game(bot1, bot2, game_rng)
        if winner_bot == hybrid_bot_mod3:
            hybrid_wins += 1
            
        print(f"Game {game_number} (seed: {game_seed}): Winner={'HybridBot_mod3' if winner_bot == hybrid_bot_mod3 else 'BullyBot'}")
        if game_number % 10 == 0:
            print(f"HybridBot_mod3 has won {hybrid_wins} out of {game_number} games.")
            
    print(f"\nFinal Results: HybridBot_mod3 won {hybrid_wins} out of {total_games} games.")


if __name__ == "__main__":
    main()
