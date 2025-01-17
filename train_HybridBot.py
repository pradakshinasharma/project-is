import pathlib
import random
from schnapsen.game import Bot, PlayerPerspective, GameState, SchnapsenGamePlayEngine
from schnapsen.bots.bully_bot import BullyBot
from schnapsen.bots.ml_bot import MLDataBot, train_ML_model

def train_bot():
    # Get the base directory (src/schnapsen)
    base_dir = pathlib.Path(__file__).parent.parent

    # Create directories for ML data and models
    ml_memories_dir = base_dir / 'ML_replay_memories'
    ml_models_dir = base_dir / 'ML_models'
    ml_memories_dir.mkdir(exist_ok=True)
    ml_models_dir.mkdir(exist_ok=True)

    # Set up paths for training data and model
    replay_memory_location = ml_memories_dir / 'test_replay_memory'
    model_location = ml_models_dir / 'test_model'

    # Create random number generators (using seeds for reproducibility)
    rng_bot = random.Random(42)
    rng_engine = random.Random(42)

    # Create a bot to learn from with required parameters
    bot_to_learn_from = BullyBot(
                # Depth of the search tree
        rand=rng_bot      # Random number generator for the bot
    )

    # Create the MLDataBot that will record the games
    data_bot = MLDataBot(
        bot=bot_to_learn_from,
        replay_memory_location=replay_memory_location
    )

    # Create a game engine
    engine = SchnapsenGamePlayEngine()
    
    # Play 100 games to collect training data
    number_of_games = 200
    print(f"Playing {number_of_games} games to collect training data...")
    
    for game_number in range(number_of_games):
        # Play a game, alternating between playing as player 1 and 2
        if game_number % 2 == 0:
            engine.play_game(data_bot, bot_to_learn_from, rng_engine)
        else:
            engine.play_game(bot_to_learn_from, data_bot, rng_engine)
        
        if (game_number + 1) % 10 == 0:
            print(f"Played {game_number + 1} games...")

    print("Finished collecting training data!")

    # Train the model using the collected data
    print("Training model...")
    train_ML_model(
        replay_memory_location=replay_memory_location,
        model_location=model_location,
        model_class="LR"  
    )

    print("Training completed! Model saved at:", model_location)

if __name__ == "__main__":
    train_bot()