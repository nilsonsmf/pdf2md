#!/bin/bash
set -e

APP_NAME="pdf2md"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

INSTALL_DIR="${HOME}/.local/share/${APP_NAME}"
BIN_DIR="${HOME}/.local/bin"
APP_DIR="${HOME}/.local/share/applications"
ICON_DIR="${HOME}/.local/share/icons/hicolor/256x256/apps"

echo "Installing ${APP_NAME}..."

# Create directories
mkdir -p "${INSTALL_DIR}"
mkdir -p "${BIN_DIR}"
mkdir -p "${APP_DIR}"
mkdir -p "${ICON_DIR}"

# Copy source files
cp -r "${SCRIPT_DIR}/src" "${INSTALL_DIR}/"
cp "${SCRIPT_DIR}/app.py" "${INSTALL_DIR}/"
cp "${SCRIPT_DIR}/requirements.txt" "${INSTALL_DIR}/"

# Create virtual environment
if [ ! -d "${INSTALL_DIR}/venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "${INSTALL_DIR}/venv"
fi

echo "Installing dependencies..."
"${INSTALL_DIR}/venv/bin/pip" install -r "${INSTALL_DIR}/requirements.txt" -q

# Create launcher script
cat > "${INSTALL_DIR}/${APP_NAME}" << 'LAUNCHER'
#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
source "${DIR}/venv/bin/activate"
exec python "${DIR}/app.py" "$@"
LAUNCHER
chmod +x "${INSTALL_DIR}/${APP_NAME}"

# Symlink to bin directory
ln -sf "${INSTALL_DIR}/${APP_NAME}" "${BIN_DIR}/${APP_NAME}"

# Create .desktop entry
cat > "${APP_DIR}/${APP_NAME}.desktop" << DESKTOP
[Desktop Entry]
Type=Application
Name=PDF to Markdown
Comment=Convert PDF documents to clean Markdown
Exec=${INSTALL_DIR}/${APP_NAME}
Icon=${APP_NAME}
Terminal=false
Categories=Office;Utility;
StartupWMClass=pdf2md
DESKTOP

# Create placeholder icon (1x1 transparent PNG as fallback)
mkdir -p "${ICON_DIR}"
if command -v python3 &>/dev/null; then
    python3 << PYICON
import struct, zlib

def create_png(path):
    width, height = 256, 256
    raw = b""
    for y in range(height):
        raw += b"\x00"
        for x in range(width):
            cx, cy = x - 128, y - 128
            dist = (cx*cx + cy*cy) ** 0.5
            if dist < 100:
                r, g, b, a = 41, 180, 250, 255
            elif dist < 120:
                r, g, b, a = 30, 30, 46, 255
            else:
                r, g, b, a = 0, 0, 0, 0
            raw += struct.pack("BBBB", r, g, b, a)

    def chunk(ctype, data):
        c = ctype + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xffffffff)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(raw))
    png += chunk(b"IEND", b"")

    with open(path, "wb") as f:
        f.write(png)

create_png("${ICON_DIR}/${APP_NAME}.png")
PYICON
fi

echo ""
echo "✓ ${APP_NAME} installed successfully!"
echo ""
echo "Run it with:  ${APP_NAME}"
echo "Or find 'PDF to Markdown' in your app launcher."
echo ""
echo "To uninstall: rm -rf ${INSTALL_DIR} ${BIN_DIR}/${APP_NAME} ${APP_DIR}/${APP_NAME}.desktop"
