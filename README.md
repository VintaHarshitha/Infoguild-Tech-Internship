## Installation Guide

This project consists of two main folders:

- **Frontend**: A React Native (Expo) mobile application
- **Backend**: A Python Flask API for managing products

### Prerequisites

- Node.js and npm installed on your machine.
- Python and pip installed on your machine.
- Expo CLI and Git installed on your machine.


### Step 1: Clone the Repository

First, clone the repository to your local machine.

```sh
git clone https://github.com/VintaHarshitha/valetdesk-react-native-app.git
cd valetdesk-react-native-app
```



### Step 2 : Set Up the Backend

1. Navigate to the `Backend` folder and install the required Python packages.

    ```sh
    cd ../Backend
    pip install flask flask-cors
    ```

2. Run the Flask Server.

    ```sh
    python app.py
    ```

3. Backend will run on:
    ```sh
   http://192.168.1.13:5000
    ```



### Step 3 : Set Up the Frontend


1. Navigate to the `Frontend` folder.

    ```sh
    cd ../valetdesk-app
    npm install
    ```

2. Run the Expo app.

    ```sh
    npm start
    ```

3. Then:

```sh
Press a for Android emulator

Press i for iOS simulator

Or scan QR code using Expo Go app
```

### Step 4 : Test the Application

1. You should see:
```sh
Product list with images

Tap a product → detailed page with long description

Add new product using form

Images loaded from Cloudinary
```
