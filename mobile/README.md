# Python Learning Platform - Mobile App

This is a React Native wrapper for the Python Learning Platform web app, allowing you to view it in Expo Go on your phone.

## 📱 How to Use with Expo Go

### Step 1: Install Expo Go on Your Phone
- **iPhone**: Download from [App Store](https://apps.apple.com/app/expo-go/id982107779)
- **Android**: Download from [Google Play](https://play.google.com/store/apps/details?id=host.exp.exponent)

### Step 2: Make Sure Everything is Running

You need 3 things running:

1. **Backend Server** (port 8000)
   ```bash
   cd /home/user/PythonPath
   python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Frontend Web Server** (port 5000)
   ```bash
   cd /home/user/PythonPath/frontend
   npm run dev -- --host 0.0.0.0
   ```

3. **Expo Development Server**
   ```bash
   cd /home/user/PythonPath/mobile
   npm start
   ```

### Step 3: Connect Your Phone

**Make sure your phone and computer are on the SAME WiFi network!**

#### For iPhone:
1. Open Expo Go app
2. Tap "Scan QR Code"
3. Scan the QR code from your terminal

#### For Android:
1. Open Expo Go app
2. Tap "Scan QR Code"
3. Scan the QR code from your terminal

### Step 4: Enjoy!

The app should load and display your Python Learning Platform with the beautiful new dark theme!

## 🔧 Troubleshooting

### App won't load / shows error
- Make sure all 3 servers are running (backend, frontend, expo)
- Verify you're on the same WiFi network
- Check that the IP address in `App.js` matches your computer's IP:
  ```bash
  hostname -I
  ```
  Update the `WEB_APP_URL` constant if needed.

### Can't scan QR code
- Make sure you have good lighting
- Try typing the URL manually (shown in terminal)
- Use the "Enter URL manually" option in Expo Go

### Slow loading
- This is normal on first load
- The app is running your web app inside a native wrapper
- Subsequent loads should be faster

## 🚀 Future Improvements

To make this a standalone app (no servers needed):
1. Deploy backend to Railway/Render
2. Deploy frontend to Vercel/Netlify
3. Update `WEB_APP_URL` to point to deployed frontend
4. Build standalone app with `eas build`

---

**Made with [Claude Code](https://claude.com/claude-code)**
