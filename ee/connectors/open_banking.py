# BSL 1.1 — Placeholder interface for Open Banking connectors (AIS/PIS).
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Account:
    id: str
    name: str
    iban: str

class OpenBankingConnector:
    def authenticate(self) -> None: ...
    def list_accounts(self) -> List[Account]: ...
    def fetch_transactions(self, account_id: str) -> List[Dict]: ...
