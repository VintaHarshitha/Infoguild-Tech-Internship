---Installation Guide

This project consists of two main folders:

1.Backend: A Python Flask API for managing products

2.Frontend: A React Native (Expo) mobile application

---Prerequisites

Make sure you have the following installed:

1.Node.js and npm

2.Python and pip

3.Expo CLI

4.Git

Step 1: Clone the Repository

--Clone the repository to your local machine.

1.git clone https://github.com/yourusername/valetdesk-react-native-app.git

2.cd valetdesk-react-native-app

Step 2: Set Up the Backend

--Navigate to the backend folder and install dependencies.

1.cd backend

2.pip install flask flask-cors

--Run the Flask server:

python app.py

Backend will run on:

http://192.168.1.13:5000

--Backend APIs

GET    /products        -> Fetch all products  

GET    /products/<id>   -> Fetch single product  

POST   /products        -> Add new product  

Step 3: Set Up the Frontend

--Navigate to the frontend folder:

cd ../valetdesk-app

npm install

--Run the Expo app:

npm start

--Then:

Press a for Android emulator

Press i for iOS simulator

Or scan QR code using Expo Go app

Step 4: Test the Application

--You should see:

Product list with images

Tap a product → detailed page with long description

Add new product using form

Images loaded from Cloudinary
