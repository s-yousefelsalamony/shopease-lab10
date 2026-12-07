from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository


class RepositoryFactory:
    @staticmethod
    def get_repository(repo_type):
        key = str(repo_type).strip().lower()
        if key == "user":
            return UserRepository()
        if key == "product":
            return ProductRepository()
        raise ValueError("Unknown repository type")
