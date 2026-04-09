import time
import functools
from typing import Callable, Any

# --- 1. Spell Timer Decorator ---
def spell_timer(func: Callable) -> Callable:
    """Measures and prints the execution time of a spell."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"Spell completed in {end_time - start_time:.3f} seconds")
        return result
    return wrapper

# --- 2. Power Validator Decorator Factory ---
def power_validator(min_power: int) -> Callable:
    """A decorator factory that ensures a spell meets minimum power requirements."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # We assume the 'power' is the first argument for standalone functions
            # or the second argument for instance methods (self, power)
            power = args[0] if not hasattr(args[0], 'cast_spell') else args[1]
            
            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"
        return wrapper
    return decorator

# --- 3. Retry Spell Decorator ---
def retry_spell(max_attempts: int) -> Callable:
    """Retries a function if it raises an Exception."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(f"Spell failed, retrying... (attempt {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator

# --- 4. Mage Guild Class ---
class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Checks if a name is letters/spaces and >= 3 chars."""
        return len(name) >= 3 and all(c.isalpha() or c.isspace() for c in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        """Casts a spell if power is sufficient."""
        return f"Successfully cast {spell_name} with {power} power"

# --- Testing the Tower's Challenges ---
if __name__ == "__main__":
    # Test Timer
    @spell_timer
    def fireball():
        time.sleep(0.1)
        return "Fireball cast!"
    
    print("Testing spell timer...")
    print(f"Result: {fireball()}\n")

    # Test Retry
    @retry_spell(max_attempts=3)
    def unstable_spell():
        raise ValueError("Magic surge!")

    print("Testing retrying spell...")
    print(unstable_spell())

    # Test MageGuild
    print("\nTesting MageGuild...")
    guild = MageGuild()
    print(guild.validate_mage_name("Gandalf"))
    print(guild.validate_mage_name("G2"))
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))