from abc import ABC, abstractmethod

class BaseMarketplaceAdapter(ABC):
  name = "base"

  @abstractmethod
  def search(self, q: str, currency: str = "USD") -> list[dict]:
    """Return a list of normalized DTOs."""
    raise NotImplementedError
