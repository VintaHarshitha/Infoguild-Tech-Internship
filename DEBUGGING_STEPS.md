# Debugging Steps

## What Changed:
1. Added console logging to track API calls and responses
2. Added debug text to display product count on screen
3. Fixed useFocusEffect hook usage
4. Enhanced Flask headers for proper JSON response

## To See What's Happening:

### Step 1: Open Expo Console Logs
- In your terminal running `npm start`, look for console.log messages
- OR if on phone/emulator: Shake device → select "View debug remote JS"

### Step 2: Reload the Expo App
```bash
# In the Expo terminal:
# Press 'r' to reload
# OR Ctrl+C and `npm start` again
```

### Step 3: Look for These Logs:
```
Fetching from: http://192.168.1.13:5000/products
Response data: [...]
Response data type: object
Response data length: 4
```

### Step 4: Check Your Screen
You should see:
- Loading spinner briefly
- Then "DEBUG: 4 products loaded" at the top
- Then the list of 4 products below

## If You Still See "Loading Products..."
This means:
1. API call is NOT completing
2. OR response is empty
3. OR state isn't being updated

Try this test:

### Test Backend Directly from Terminal:
```bash
cd c:\Users\Subhkar\info\valetdesk-app

# Run this test script:
node test-api.js
```

Should show:
```
Status: 200
Data is Array: true
Data length: 4
```

## Common Issues:

| Symptom | Cause | Fix |
|---------|-------|-----|
| Still loading | API not responding | Check Flask is running, see logs |
| Shows "No products found" | Data received but products array empty | Check setProducts call in logs |
| ERROR alert | Network error | Verify 192.168.1.13:5000 is accessible |
| Products show but no images | Images 404 | Cloudinary URLs might be blocked |

## Make Sure:
✅ Flask server is running (`python app.py` in another terminal)
✅ Backend shows `"GET /products HTTP/1.1" 200` in logs
✅ Expo app is reloaded after these changes
✅ Console logs are visible

## Check Flask Terminal:
Should see requests like:
```
192.168.1.13 - - [29/Jan/2026 21:20:49] "GET /products HTTP/1.1" 200 -
```

If you don't see this, the Expo app isn't even reaching the backend!

---

**After making these changes, restart Expo and check the console logs!**
