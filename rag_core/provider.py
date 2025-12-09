from abc import ABC, abstractmethod


class Provider(ABC):

  @abstractmethod
  def search(self, query, max_results):
    pass