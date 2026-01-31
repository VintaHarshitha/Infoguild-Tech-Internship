from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = [
    {
        "id": 1,
        "name": "Sneakers",
        "price": 195,
        "description": "Running shoes",
        "longDescription": "High-performance running sneakers with breathable mesh, shock-absorbing sole, and ergonomic design for long-distance comfort.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/samples/shoe.jpg"
    },
    {
        "id": 2,
        "name": "Bag",
        "price": 80,
        "description": "Leather bag",
        "longDescription": "Premium leather bag with spacious compartments, durable stitching, and stylish design suitable for office and travel.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1715265129/samples/ecommerce/leather-bag-gray.jpg"
    },
    {
        "id": 3,
        "name": "Laptop",
        "price": 1200,
        "description": "High performance laptop",
        "longDescription": "Powerful laptop with Intel processor, 16GB RAM, SSD storage, long battery life, and high-resolution display for professional work.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769767749/64c4fb3e273d75524f4a8c2d-hp-stream-14-laptop-intel-celeron_wtbtbm.jpg"
    },
    {
        "id": 4,
        "name": "Headphones",
        "price": 150,
        "description": "Wireless headphones",
        "longDescription": "Noise-cancelling wireless headphones with deep bass, 30-hour battery life, and crystal-clear microphone.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769767823/GUEST_6037f8a0-df3b-427f-806e-160d5a0ddb4f_vh3w6s.jpg"
    },
    {
        "id": 5,
        "name": "Camera",
        "price": 300,
        "description": "Digital camera",
        "longDescription": "High-quality digital camera with advanced image sensor, optical zoom, and multiple shooting modes for capturing sharp photos and full HD videos in all lighting conditions.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769767212/obaz1wgc3mzrijrspfii_500x_pf2nru.jpg"
    },
    {

        "id": 6,
        "name": "Iphone",
        "price": 800,
        "description": "Latest Iphone",
        "longDescription": "Latest generation Iphone featuring a powerful processor, high-resolution display, advanced camera system, long-lasting battery, and seamless performance for everyday use.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769767458/Verizon-iPhone-16-Pro-Max-256GB-Natural-Titanium-Apple-Intelligence_10449961-9d7c-40ac-822f-9489353183f3.d5c0ec8346b7af6d56358b280d9efaaf_estfhk.jpg"
    },
    {
        "id": 7,
        "name": "Watch",
        "price": 20,
        "description": "High performance watch",
        "longDescription": "Durable and stylish high-performance watch with precise timekeeping, comfortable strap, and water-resistant design suitable for daily wear and outdoor activities.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/samples/ecommerce/analog-classic.jpg"
    },
    {
        "id": 8,
        "name": "Shoes",
        "price": 150,
        "description": "Comfortable shoes",
        "longDescription": "Ergonomically designed shoes with cushioned sole, breathable material, and sturdy grip for maximum comfort during long walks and daily activities.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/samples/ecommerce/shoes.jpg"
    },
    {
        "id": 9,
        "name": "T-Shirt",
        "price": 25,
        "description": "Daily wear T-Shirt",
        "longDescription": "Soft cotton daily wear T-shirt with lightweight fabric, modern fit, and durable stitching for long-lasting comfort and casual style.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769835370/us-standard-apparel-t-shirts-the-classic-t-shirt-42078779932913_aqth6b.png"
    },
    {
        "id": 10,
        "name": "Nike Cap",
        "price": 15,
        "description": "Branded cap",
        "longDescription": "Premium branded Nike cap made with breathable fabric, adjustable strap, and sporty design for outdoor use and casual fashion.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836167/1174635_1174635-Xblk_001_c3g6sy.jpg"
    },
    {
        "id": 11,
        "name": "Shirt",
        "price": 50,
        "description": "Professional Shirt",
        "longDescription": "Formal professional shirt crafted from high-quality fabric with a tailored fit, wrinkle resistance, and elegant design suitable for office and business meetings.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769835582/ZZST0164_200129_2007_H_c7920f12-efc6-4389-9ca3-cc43ebfb45c5_1000x_hxfx92.jpg"
    },
    {
        "id": 12,
        "name": "Sweater",
        "price": 45,
        "description": "Comfortable sweater",
        "longDescription": "Warm and cozy sweater made from soft knit fabric that provides insulation, comfort, and a stylish look for cold weather.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769835756/Split-Level-Pullover-Flat-1-blog-scaled_z93tql.jpg"
    },
    {
        "id": 13,
        "name": "Sweatshirt",
        "price": 60,
        "description": "Casual sweatshirt",
        "longDescription": "Casual sweatshirt with relaxed fit, premium fabric, and breathable material designed for everyday comfort and modern fashion.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836267/logo-sweatshirt-gray_1024x1024_fbgz36.jpg"
    },
    {
        "id": 14,
        "name": "Hoodie",
        "price": 80,
        "description": "White Hoodie",
        "longDescription": "Classic white hoodie made from soft fleece material, featuring a comfortable fit, adjustable drawstring hood, and front kangaroo pocket for casual wear.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836221/613atOHphVL._AC_UY1000__hlw5bq.jpg"
    },
    {
        "id": 15,
        "name": "Burberry Perfume",
        "price": 70,
        "description": "Premium Perfume",
        "longDescription": "Luxurious premium perfume with a sophisticated fragrance blend, long-lasting scent, and elegant packaging for special occasions.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836579/33bd73a8-ec22-49a7-ad37-a93221a26ca1_1.b8e6853f2513fe404bf60130f7c98458_tis0j9.jpg"
    },
    {
        "id": 16,
        "name": "Deconstruct Facewash",
        "price": 20,
        "description": "Vitamin C-Facewash",
        "longDescription": "Gentle vitamin C facewash that cleanses, brightens, and revitalizes the skin, leaving it fresh and glowing.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836762/Vit_C_B_Facewash_100_ml_-_Beige1st_Listing_tzz80n.jpg"
    },
    {
        "id": 17,
        "name": "Cetaphil Suncreen",
        "price": 30,
        "description": "SPF 50 Sunscreen",
        "longDescription": "Broad-spectrum SPF 50 sunscreen that provides effective protection against UVA and UVB rays, suitable for sensitive skin and daily use.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836853/Cetaphil-Sheer-Mineral-Sunscreen-Lotion-SPF-50-Fragrance-Free-3-oz_31c4fa0f-cbeb-43d0-84ae-168d51d38f5f.0783adf0de938f2148f6902345bfee3b_srngwt.jpg"
    },
    {
        "id": 18,
        "name": "CeraVe Moisturizer",
        "price": 35,
        "description": "Facial Moisturizing Lotion",
        "longDescription": "Hydrating facial moisturizing lotion with ceramides and hyaluronic acid that restores the skin's natural barrier and provides all-day moisture.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769836949/71XnEyxMwWL._AC_UF1000_1000_QL80__lctcuf.jpg"
    },
    {
        "id": 19,
        "name": "Warm Vanilla Sugar Body Mist",
        "price": 80,
        "description": "Fine Fragrance Mist",
        "longDescription": "Delightful fine fragrance mist with a warm vanilla sugar scent that leaves the skin lightly scented and refreshed.",
        "image": "https://res.cloudinary.com/dwwa0ltw5/image/upload/v1769837078/s-l1200_viygj9.png"
    }


]

@app.route("/", methods=["GET"])
def home():
    return jsonify(products)

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/products/<int:pid>", methods=["GET"])
def get_product(pid):
    for p in products:
        if p["id"] == pid:
            return jsonify(p)
    return jsonify({"error": "Not found"}), 404

@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()
    new_product = {
        "id": len(products) + 1,
        "name": data["name"],
        "price": data["price"],
        "description": data["description"],
        "longDescription": data.get("longDescription", data["description"]),
        "image": data.get("image", "https://via.placeholder.com/200")
    }
    products.append(new_product)
    return jsonify(new_product), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
