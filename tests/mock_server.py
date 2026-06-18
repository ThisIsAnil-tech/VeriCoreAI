import http.server
import socketserver
import threading
import urllib.parse
from core.utils.logger import log

PORT = 8085

class MockHandler(http.server.BaseHTTPRequestHandler):
    """
    Mock HTTP Server serving HTML pages for login, dashboard, search, and profile workflows.
    """
    def log_message(self, format, *args):
        # Override to suppress default console log flood
        log.debug(f"MockServer: {format % args}")

    def do_GET(self):
        url_parsed = urllib.parse.urlparse(self.path)
        path = url_parsed.path
        
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        if path == "/login":
            html = """
            <html>
            <head><title>Login Page</title></head>
            <body style="font-family: Arial, sans-serif; background: #f4f5f7; padding: 50px;">
                <div style="max-width: 400px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <h2>Login</h2>
                    <div id="flash" style="padding: 10px; margin-bottom: 15px; background: #ffe3e3; color: #d12c2c; border: 1px solid #fad1d1; border-radius: 4px; display:none;"></div>
                    <form action="/login-post" method="POST">
                        <div style="margin-bottom: 15px;">
                            <label>Username</label><br/>
                            <input type="text" id="username" name="username" style="width: 100%; padding: 8px; margin-top: 5px;"/>
                        </div>
                        <div style="margin-bottom: 15px;">
                            <label>Password</label><br/>
                            <input type="password" id="password" name="password" style="width: 100%; padding: 8px; margin-top: 5px;"/>
                        </div>
                        <div style="margin-bottom: 15px;">
                            <input type="checkbox" id="remember-me" name="remember-me"/> Remember Me
                        </div>
                        <button type="button" id="login-submit" onclick="submitForm()" style="width: 100%; padding: 10px; background: #0066cc; color: white; border: none; border-radius: 4px; cursor: pointer;">Login</button>
                    </form>
                </div>
                <script>
                    function submitForm() {
                        const u = document.getElementById("username").value;
                        const p = document.getElementById("password").value;
                        const flash = document.getElementById("flash");
                        if (u === "tomsmith" && p === "SuperSecretPassword!") {
                            window.location.href = "/dashboard?login=success";
                        } else if (u === "locked_user") {
                            flash.style.display = "block";
                            flash.textContent = "Your account has been locked.";
                        } else {
                            flash.style.display = "block";
                            flash.textContent = "Your username is invalid!";
                        }
                    }
                </script>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))

        elif path == "/dashboard":
            html = """
            <html>
            <head><title>Dashboard Page</title></head>
            <body style="font-family: Arial, sans-serif; display: flex; margin: 0; background: #f4f5f7;">
                <!-- Sidebar -->
                <div id="sidebar" style="width: 250px; background: #1a202c; color: white; min-height: 100vh; padding: 20px;">
                    <h3>VeriCore</h3>
                    <a href="/dashboard" id="nav-dashboard" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Dashboard</a>
                    <a href="/search" id="nav-search" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Search</a>
                    <a href="/profile" id="nav-profile" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Profile</a>
                </div>
                <!-- Main Content -->
                <div style="flex-grow: 1; padding: 30px;">
                    <div id="header" style="display: flex; justify-content: space-between; border-bottom: 1px solid #e2e8f0; padding-bottom: 15px; margin-bottom: 30px;">
                        <span id="profile-menu" onclick="document.getElementById('logout-link').style.display='block'" style="cursor: pointer; font-weight: bold;">Menu</span>
                        <a href="/login" id="logout-link" style="display: none; color: #e53e3e;">Logout</a>
                    </div>
                    
                    <div id="notification-success" class="notification success" style="display: none; padding: 15px; background: #c6f6d5; color: #22543d; margin-bottom: 20px; border-radius: 4px;">Data exported successfully.</div>

                    <div style="display: flex; gap: 20px; margin-bottom: 30px;">
                        <div id="total-users-card" style="background: white; padding: 20px; border-radius: 8px; flex: 1; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                            <h4>Total Users</h4>
                            <h2 id="total-users-value">1,245</h2>
                        </div>
                        <div id="revenue-card" style="background: white; padding: 20px; border-radius: 8px; flex: 1; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                            <h4>Revenue</h4>
                            <h2 id="revenue-value">$45,230</h2>
                        </div>
                    </div>

                    <div id="analytics-chart" style="background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 30px; text-align: center;">
                        <p style="color: #a0aec0;">[ Chart Visualization Loaded ]</p>
                    </div>

                    <button id="export-data-btn" onclick="document.getElementById('notification-success').style.display='block'" style="padding: 10px 20px; background: #3182ce; color: white; border: none; border-radius: 4px; cursor: pointer;">Export Report</button>
                    
                    <footer style="margin-top: 50px; text-align: center; color: #a0aec0;">
                        <span class="footer-copyright">© 2026 VeriCore Automation. All rights reserved.</span>
                    </footer>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))

        elif path == "/search":
            html = """
            <html>
            <head><title>Search Page</title></head>
            <body style="font-family: Arial, sans-serif; display: flex; margin: 0; background: #f4f5f7;">
                <div style="width: 250px; background: #1a202c; color: white; min-height: 100vh; padding: 20px;">
                    <h3>VeriCore</h3>
                    <a href="/dashboard" id="nav-dashboard" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Dashboard</a>
                    <a href="/search" id="nav-search" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Search</a>
                    <a href="/profile" id="nav-profile" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Profile</a>
                </div>
                <div style="flex-grow: 1; padding: 30px;">
                    <h2>Search Directory</h2>
                    <div style="display: flex; gap: 10px; margin-bottom: 20px;">
                        <input type="text" id="search-keyword" placeholder="Search items..." style="padding: 8px; width: 300px;"/>
                        <button id="search-submit" onclick="runSearch()" style="padding: 8px 15px; background: #3182ce; color: white; border: none; border-radius: 4px;">Search</button>
                    </div>
                    <div style="margin-bottom: 20px;">
                        <label>Sort By:</label>
                        <select id="search-sort">
                            <option>Price: Low to High</option>
                            <option>Price: High to Low</option>
                            <option>Newest Arrivals</option>
                        </select>
                        <label style="margin-left: 20px;"><input type="checkbox" id="filter-category-electronics"/> Electronics</label>
                    </div>

                    <div id="no-results" class="no-results-alert" style="display: none; padding: 15px; background: #feebc8; color: #c05621; border-radius: 4px;">No items found.</div>

                    <ul id="results-list" style="list-style: none; padding: 0;">
                        <!-- dynamic items -->
                    </ul>
                </div>
                <script>
                    function runSearch() {
                        const kw = document.getElementById("search-keyword").value.toLowerCase();
                        const list = document.getElementById("results-list");
                        const alert = document.getElementById("no-results");
                        list.innerHTML = "";
                        alert.style.display = "none";

                        const items = [
                            {name: "Professional Laptop Pro", cat: "electronics"},
                            {name: "Wireless Noise Cancelling Headphones", cat: "electronics"},
                            {name: "Ergonomic Office Chair", cat: "furniture"}
                        ];

                        const results = items.filter(item => item.name.toLowerCase().includes(kw));

                        if (results.length === 0) {
                            alert.style.display = "block";
                        } else {
                            results.forEach(res => {
                                const li = document.createElement("li");
                                li.className = "search-result-item";
                                li.style = "background: white; padding: 15px; margin-bottom: 10px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);";
                                li.textContent = res.name;
                                list.appendChild(li);
                            });
                        }
                    }
                </script>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))

        elif path == "/profile":
            html = """
            <html>
            <head><title>Profile Page</title></head>
            <body style="font-family: Arial, sans-serif; display: flex; margin: 0; background: #f4f5f7;">
                <div style="width: 250px; background: #1a202c; color: white; min-height: 100vh; padding: 20px;">
                    <h3>VeriCore</h3>
                    <a href="/dashboard" id="nav-dashboard" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Dashboard</a>
                    <a href="/search" id="nav-search" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Search</a>
                    <a href="/profile" id="nav-profile" style="color: white; text-decoration: none; display: block; margin: 15px 0;">Profile</a>
                </div>
                <div style="flex-grow: 1; padding: 30px; max-width: 600px;">
                    <h2>Profile Management</h2>
                    <div id="alert-success" class="alert alert-success" style="display: none; padding: 15px; background: #c6f6d5; color: #22543d; margin-bottom: 20px; border-radius: 4px;">Profile updated successfully.</div>
                    
                    <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 20px;">
                        <h4>Personal Details</h4>
                        <div style="margin-bottom: 10px;">
                            <label>First Name</label><br/><input type="text" id="first-name" value="John" style="width: 100%; padding: 8px;"/>
                        </div>
                        <div style="margin-bottom: 10px;">
                            <label>Last Name</label><br/><input type="text" id="last-name" value="Doe" style="width: 100%; padding: 8px;"/>
                        </div>
                        <div style="margin-bottom: 10px;">
                            <label>Phone</label><br/><input type="text" id="phone" value="+1-555-0199" style="width: 100%; padding: 8px;"/>
                        </div>
                        <div style="margin-bottom: 10px;">
                            <label>Bio</label><br/><textarea id="bio" style="width: 100%; padding: 8px;">Lead QA engineer</textarea>
                        </div>
                        <button id="save-profile-btn" onclick="triggerSuccess()" style="padding: 10px 15px; background: #3182ce; color: white; border: none; border-radius: 4px;">Save Profile</button>
                    </div>

                    <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 20px;">
                        <h4>Change Password</h4>
                        <div style="margin-bottom: 10px;">
                            <label>Old Password</label><br/><input type="password" id="old-password" style="width: 100%; padding: 8px;"/>
                        </div>
                        <div style="margin-bottom: 10px;">
                            <label>New Password</label><br/><input type="password" id="new-password" style="width: 100%; padding: 8px;"/>
                        </div>
                        <div style="margin-bottom: 10px;">
                            <label>Confirm Password</label><br/><input type="password" id="confirm-password" style="width: 100%; padding: 8px;"/>
                        </div>
                        <button id="change-password-btn" onclick="triggerSuccess()" style="padding: 10px 15px; background: #3182ce; color: white; border: none; border-radius: 4px;">Change Password</button>
                    </div>

                    <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 20px;">
                        <h4>Profile Picture</h4>
                        <input type="file" id="profile-picture-upload" style="margin-bottom: 10px;"/><br/>
                        <button id="upload-submit-btn" onclick="triggerSuccess()" style="padding: 5px 10px; background: #4a5568; color: white; border: none; border-radius: 4px;">Upload</button>
                    </div>

                    <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 20px;">
                        <h4>Security Questions</h4>
                        <select id="security-question" style="width: 100%; padding: 8px; margin-bottom: 10px;">
                            <option>What is your pet's name?</option>
                            <option>What is your mother's maiden name?</option>
                        </select>
                        <input type="text" id="security-answer" placeholder="Answer..." style="width: 100%; padding: 8px; margin-bottom: 10px;"/>
                        <button id="save-security-btn" onclick="triggerSuccess()" style="padding: 10px 15px; background: #3182ce; color: white; border: none; border-radius: 4px;">Save Security</button>
                    </div>

                    <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                        <h4>Email Status</h4>
                        <span id="email-status-text" style="font-weight: bold; color: #dd6b20;">Unverified</span><br/><br/>
                        <button id="verify-email-btn" onclick="showOTP()" style="padding: 5px 10px; background: #3182ce; color: white; border: none; border-radius: 4px;">Verify Email</button>
                        <div id="otp-section" style="display: none; margin-top: 15px;">
                            <input type="text" id="otp-code" placeholder="Enter OTP 123456" style="padding: 8px; margin-right: 5px;"/>
                            <button id="otp-submit-btn" onclick="submitOTP()" style="padding: 8px 15px; background: #48bb78; color: white; border: none; border-radius: 4px;">Submit</button>
                        </div>
                    </div>
                </div>
                <script>
                    function triggerSuccess() {
                        const alert = document.getElementById("alert-success");
                        alert.style.display = "block";
                        setTimeout(() => { alert.style.display = "none"; }, 3000);
                    }
                    function showOTP() {
                        document.getElementById("otp-section").style.display = "block";
                    }
                    def submitOTP() {
                        # Javascript syntax error check
                    }
                    function submitOTP() {
                        const val = document.getElementById("otp-code").value;
                        const status = document.getElementById("email-status-text");
                        if (val === "123456") {
                            status.textContent = "Verified";
                            status.style.color = "#2f855a";
                            document.getElementById("otp-section").style.display = "none";
                        }
                    }
                </script>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()


class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True


_server: ThreadedTCPServer = None
_server_thread: threading.Thread = None

def start_mock_server():
    """Starts the mock HTTP server in a daemon thread."""
    global _server, _server_thread
    if _server is not None:
        return
    
    _server = ThreadedTCPServer(("", PORT), MockHandler)
    _server_thread = threading.Thread(target=_server.serve_forever)
    _server_thread.daemon = True
    _server_thread.start()
    log.info(f"Mock server started on port {PORT} in background thread")

def stop_mock_server():
    """Stops the mock HTTP server."""
    global _server, _server_thread
    if _server:
        _server.shutdown()
        _server.server_close()
        _server = None
        _server_thread = None
        log.info("Mock server stopped")
