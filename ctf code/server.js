const express = require('express');
const path = require('path');
const app = express();
const PORT = 3000;

// Serve static files from 'public' directory
app.use(express.static('public'));

// Middleware to simulate WAF blocking /admin
app.use((req, res, next) => {
    // Decode path once to check for 'admin'
    const minimalDecode = decodeURIComponent(req.url);

    // Strict block on anything that looks like /admin in the first decode
    // Note: req.url includes query params, but here we just check start
    if (minimalDecode.startsWith('/admin') || req.url.startsWith('/admin')) {
        return res.status(403).send(`
            <html>
            <head><title>403 Forbidden</title></head>
            <body style="background:black; color:red; display:flex; justify-content:center; align-items:center; height:100vh; font-family:monospace;">
                <div style="text-align:center;">
                    <h1>403 Forbidden - Access Denied</h1>
                    <p>Yov! Inga enna velai? (Hey! What work here?)</p>
                    <p>Nee Admin illa! (You are not Admin!)</p>
                    <img src="https://media.tenor.com/images/12345/placeholder.gif" alt="Vadivelu Reaction" style="margin-top:20px; border-radius:10px;">
                </div>
            </body>
            </html>
        `);
    }
    next();
});

// Route for /login - serves Fake 404
app.get('/login', (req, res) => {
    res.status(404).sendFile(path.join(__dirname, 'public', '404.html'));
});

// Catch-all route to handle the double-encoded admin path
app.get('*', (req, res) => {
    // Manually decode the path a second time to uncover the hidden /admin
    // req.path is already decoded once by Express. 
    // If user sent /%2561dmin -> req.path is /%61dmin
    // decodeURIComponent('/%61dmin') -> /admin

    try {
        const currentPath = req.path;
        const doubleDecoded = decodeURIComponent(currentPath);

        if (doubleDecoded === '/admin' || doubleDecoded === '/admin/') {
            // Success! Serve the Admin Page with the Flag
            return res.send(`
                <!DOCTYPE html>
                <html lang="en">
                <head>
                    <meta charset="UTF-8">
                    <meta name="viewport" content="width=device-width, initial-scale=1.0">
                    <title>Admin Panel - Flag</title>
                    <link rel="stylesheet" href="/style.css">
                </head>
                <body class="admin-body">
                    <div class="container">
                        <h1>Machan! Nee Great!</h1>
                        <p>You found the hidden admin panel.</p>
                        
                        <div class="meme-card success-card">
                            <p>"Semma Dhoi! Kandupudichittan!"</p>
                            <button id="flagBtn" class="meme-btn" onclick="revealFlag()">Machan Find Pannita</button>
                            <div id="flagContainer" style="display:none; margin-top:20px;">
                                <code class="flag">memes{thanglish_memes_mass_la}</code>
                            </div>
                        </div>

                        <a href="/" class="back-link">Go Back Home</a>
                    </div>

                    <script>
                        function revealFlag() {
                            document.getElementById('flagContainer').style.display = 'block';
                            document.getElementById('flagBtn').innerText = "Flag Kidaichiruchu!";
                            alert("Super Machan! Here is your flag.");
                        }
                    </script>
                </body>
                </html>
            `);
        }
    } catch (e) {
        // Ignore decoding errors
    }

    // Default 404 for other routes (if not handled by static or above)
    // But since static is first, index.html is served at / if exists? 
    // Express static serves index.html at / by default.
    // For random paths:
    if (req.path === '/' || req.path === '/index.html') {
        return res.sendFile(path.join(__dirname, 'public', 'index.html'));
    }

    res.status(404).send(`
        <html>
        <body style="background:#1a1a1a; color:white; font-family:sans-serif; text-align:center; padding-top:50px;">
            <h1>404 - Not Found</h1>
            <p>Vada Poche! (Gone!)</p>
            <p>The page you are looking for does not exist.</p>
        </body>
        </html>
    `);
});

app.listen(PORT, () => {
    console.log(`Server running on http://localhost:${PORT}`);
});
