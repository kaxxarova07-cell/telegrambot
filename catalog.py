from typing import Dict, Any

# Mock database of Apple devices
CATALOG: Dict[str, Any] = {
    "iphone": {
        "id": "iphone",
        "name": "iPhone 15 Pro",
        "price": 999,
        "description": "Titanium. So strong. So light. So Pro.",
        "colors": ["Natural Titanium", "Blue Titanium", "White Titanium", "Black Titanium"],
        "image_url": "https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/iphone-15-pro-model-unselect-gallery-2-202309_GEO_US?wid=5120&hei=2880&fmt=p-jpg&qlt=80&.v=1693010534574"
    },
    "macbook": {
        "id": "macbook",
        "name": "MacBook Pro 14\"",
        "price": 1599,
        "description": "Mind-blowing. Head-turning. M3 chip.",
        "colors": ["Space Black", "Silver"],
        "image_url": "https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/mbp14-spacegray-select-202310?wid=904&hei=840&fmt=jpeg&qlt=90&.v=1697230830200"
    },
    "ipad": {
        "id": "ipad",
        "name": "iPad Pro",
        "price": 799,
        "description": "Supercharged by M2.",
        "colors": ["Space Gray", "Silver"],
        "image_url": "https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/ipad-pro-model-select-gallery-2-202212_GEO_US?wid=5120&hei=2880&fmt=p-jpg&qlt=80&.v=1664409395914"
    },
    "watch": {
        "id": "watch",
        "name": "Apple Watch Series 9",
        "price": 399,
        "description": "Smarter. Brighter. Mightier.",
        "colors": ["Midnight", "Starlight", "Silver", "Pink", "Red"],
        "image_url": "https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/watch-card-40-s9-202309?wid=680&hei=528&fmt=png-alpha&.v=1693249089771"
    }
}
