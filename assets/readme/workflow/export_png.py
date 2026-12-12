"""Rasterise the same self-contained SVG in Chrome or Edge with its fonts loaded."""
import base64
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.request
from io import BytesIO
from pathlib import Path

import websocket
from PIL import Image


def browser_path():
    candidates = [
        os.environ.get("PARAINK_BROWSER"),
        shutil.which("google-chrome"), shutil.which("chromium"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    return next(Path(b) for b in candidates if b and Path(b).is_file())


def export(filename, canvas, scale):
    w,h = canvas
    with tempfile.TemporaryDirectory(prefix="paraink-workflow-") as profile:
        proc = subprocess.Popen([str(browser_path()), "--headless", "--disable-gpu", "--disable-lcd-text",
                                 "--no-first-run", "--disable-extensions", "--remote-debugging-port=0",
                                 "--user-data-dir="+profile, "about:blank"],
                                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        conn = None
        try:
            port_file = Path(profile)/"DevToolsActivePort"
            for _ in range(200):
                try:
                    lines = port_file.read_text(encoding="ascii").splitlines()
                    if len(lines) >= 2:
                        port = int(lines[0])
                        break
                except (FileNotFoundError, PermissionError):
                    # Chromium may still hold the file exclusively on Windows.
                    pass
                time.sleep(.05)
            else:
                raise RuntimeError("Could not connect to the headless browser")
            tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
            tab = next(t for t in tabs if t["type"]=="page")
            conn = websocket.create_connection(tab["webSocketDebuggerUrl"],suppress_origin=True,timeout=20)
            serial = 0
            def call(method,**params):
                nonlocal serial
                serial += 1
                conn.send(json.dumps({"id":serial,"method":method,"params":params}))
                while True:
                    response = json.loads(conn.recv())
                    if response.get("id")==serial:
                        if "error" in response:
                            raise RuntimeError(response["error"])
                        return response["result"]
            call("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=scale,mobile=False)
            call("Page.navigate",url=filename.as_uri())
            for _ in range(100):
                loaded = call("Runtime.evaluate",expression="document.documentElement.localName==='svg' && document.readyState==='complete'")
                if loaded["result"].get("value"):
                    break
                time.sleep(.05)
            else:
                raise ValueError("SVG did not finish loading")
            ready = call("Runtime.evaluate",expression="document.fonts.ready.then(s => Array.from(s, f => f.status))",
                         awaitPromise=True,returnByValue=True)["result"]["value"]
            if not ready or any(status != "loaded" for status in ready):
                raise ValueError(f"Embedded font loading failed: {ready}")
            bounds = call("Runtime.evaluate", returnByValue=True, expression="""
                Array.from(document.querySelectorAll("text"), node => {
                    const b = node.getBoundingClientRect();
                    return [node.textContent, b.left, b.top, b.right, b.bottom];
                })
            """)["result"]["value"]
            for i, (label, left, top, right, bottom) in enumerate(bounds):
                if left < 0 or top < 0 or right > w or bottom > h:
                    raise ValueError(f"Label outside canvas: {label}")
                for other, x1, y1, x2, y2 in bounds[:i]:
                    if min(right, x2) > max(left, x1) and min(bottom, y2) > max(top, y1):
                        raise ValueError(f"Overlapping labels: {label} / {other}")
            call("DOM.enable")
            call("CSS.enable")
            doc = call("DOM.getDocument")["root"]["nodeId"]
            spans = call("DOM.querySelectorAll",nodeId=doc,selector="text, tspan")["nodeIds"]
            faces = set()
            for span in spans:
                for face in call("CSS.getPlatformFontsForNode",nodeId=span)["fonts"]:
                    if face["glyphCount"]:
                        if not face["isCustomFont"]:
                            raise ValueError(f"Unexpected font substitution: {face}")
                        faces.add(face["familyName"])
            shot = call("Page.captureScreenshot",format="png",fromSurface=True)
            image = Image.open(BytesIO(base64.b64decode(shot["data"]))).convert("RGB")
            if image.size!=(w*scale,h*scale):
                raise ValueError(f"Unexpected export size {image.size}")
            image.save(filename.with_suffix(".png"),dpi=(300,300))
            print(f"{image.size[0]} x {image.size[1]} px; fonts: {', '.join(sorted(faces))}")
        finally:
            if conn:
                try:
                    conn.send(json.dumps({"id":99999,"method":"Browser.close"}))
                finally:
                    conn.close()
            try:
                proc.wait(timeout=8)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
