# Tanglish Meme CTF

A simple Capture The Flag (CTF) web application with a Tanglish (Tamil + English) meme theme.

## Challenges
1. **Login Page**: Find the hidden login page (Hint: Check the source or guess standard paths).
2. **Admin Access**: The `/admin` page is protected by a WAF. You must bypass it using **Double URL Encoding**.

## Setup Instructions

1. **Install Node.js**: Download and install from [nodejs.org](https://nodejs.org/).
2. **Install Dependencies**:
   Open a terminal in this folder and run:
   ```bash
   npm install
   ```
3. **Start the Server**:
   ```bash
   node server.js
   ```
4. **Access the App**:
   Open your browser and go to `http://localhost:3000`.

## Solution (Spoilers!)
- **Login**: Go to `/login`. It looks like a 404 but contains memes.
- **Admin Bypass**:
  The server blocks `/admin`.
  To bypass, double URL encode the path characters.
  - Encode `a` -> `%61`.
  - Encode `%` -> `%25`.
  - Result: `/%2561dmin`.
  - Visit `http://localhost:3000/%2561dmin` to access the Admin panel.
- **Flag**: Click the "Machan Find Pannita" button on the admin page.

## Credits
Built with 💖 and Memes.
