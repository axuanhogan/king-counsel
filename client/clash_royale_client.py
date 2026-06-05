import requests
from config import BaseConfig

class ClashRoyaleClient:
    @staticmethod
    def fetch_cards(cfg: BaseConfig) -> list[dict]:
        if not cfg.cr_api_token:
            raise RuntimeError(
                "Missing API token"
            )

        r = requests.get(
            f"{cfg.cr_api_base}/cards",
            headers = {"Authorization": f"Bearer {cfg.cr_api_token}"},
            timeout = 60,
        )
        r.raise_for_status()

        return r.json().get("items", [])

    @staticmethod
    def card_to_text(card: dict) -> str:
        parts = [
            f"Card Name：{card.get('name')}",
            f"Rarity：{card.get('rarity')}",
            f"Elixir Cost：{card.get('elixirCost')}",
        ]

        if "maxLevel" in card:
            parts.append(f"Max Level：{card['maxLevel']}")

        if card.get("iconUrls", {}).get("medium"):
            parts.append(f"Icon：{card['iconUrls']['medium']}")

        return " ｜ ".join(parts)
