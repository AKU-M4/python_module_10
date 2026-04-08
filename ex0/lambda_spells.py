def artifact_sorter(artifact: list[dict]) -> list[dict]:
    return sorted(artifact, key=lambda x: x['power'], reverse=True)

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x['power'] >= min_power, mages))

def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"* {s} *", spells))

def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    else:
        power = list(map(lambda x: x['power'], mages))
        return {
            "max_power": max(power),
            "min_power": min(power),
            "avg_power": round(sum(power) / len(power), 2)
        }
    

if __name__ == "__main__":
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85},
        {'name': 'Fire Staff', 'power': 92}
    ]
    sorted_artifacts = artifact_sorter(artifacts)
    print("Testing artifact sorter...")
    print(f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']} power) "
          f"comes before {sorted_artifacts[1]['name']} ({sorted_artifacts[1]['power']} power)")

    spells = ["fireball", "heal", "shield"]
    transformed = spell_transformer(spells)
    print("\nTesting spell transformer...")
    print(" ".join(transformed))
