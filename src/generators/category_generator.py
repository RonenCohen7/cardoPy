
from unicodedata import category

from models.category_model import CategoryModel



def generate_categories() -> list[CategoryModel]:

    categories = [
        CategoryModel(1,"Motorcycle"),
        CategoryModel(2,"off-Road"),
        CategoryModel(3,"Outdoor"),
        CategoryModel(4, "Cycling"),
        CategoryModel(5, "Helmets"),
        CategoryModel(6, "Accessories")
    ]

    return categories