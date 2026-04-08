from typing import Callable, Any, List, Tuple


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:

    def combined_spells(target: str, power: int) -> Tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combined_spells


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_power(target: str, power: int) -> Callable:
        return base_spell(target, power * multiplier)
    return amplified_power


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def guarded_spell(target: str, power: int) -> str:
        if condition(target, power) is True:
            return spell(target, power)
        else:
            return ("Spell fizzled")
    return guarded_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int) -> List[str]:
        return [spell(target, power) for spell in spells]
    return sequence


def main():
    def heal(target, power) -> str:
        return f"Heal restores {target} for {power} HP"

    def fireball(target, power) -> str:
        return f"Fireball hits {target} for {power} Damage"

    def thunderbolt(target, power) -> str:
        return f"Thunderbolt hits {target} for {power} Damage"

    def thunderbolt(target, power) -> str:
        return f"Thunderbolt hits {target} for {power} Damage"

    def freeze(target, power) -> str:
        return f"{target} Frozen for {power} Seconds"

    print("*" * 30)
    print("Testing spell combiner...")
    print("*" * 30)
    combined = spell_combiner(fireball, heal)
    print(f"\nCombined spell result: {combined('Dragon', 10)}\n")

    print("*" * 30)
    print("Testing power amplifier...")
    print("*" * 30)
    mega_fireball = power_amplifier(fireball, 3)
    print(f"\nOrginal: 10, Amplified: {mega_fireball('Goblin', 10)}\n")

    print("*" * 30)
    print("Testing conditional caster...")
    print("*" * 30)
    conditional = conditional_caster(lambda x, p: p >= 50, fireball)
    print(f"\n{conditional('priest', 50)}\n")

    print("*" * 30)
    print("Testing spell sequence...")
    print("*" * 30)
    wrath_sequence = spell_sequence([heal, fireball, thunderbolt, freeze])
    print(f"\nCasting spell wrath: {wrath_sequence('Priest', 50)}")


if __name__ == "__main__":
    main()
