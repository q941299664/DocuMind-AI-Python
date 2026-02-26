try:
    import fitz
    print(f"PyMuPDF version: {fitz.__version__}")
except ImportError:
    print("PyMuPDF (fitz) not found")

try:
    import fastapi
    print(f"FastAPI version: {fastapi.__version__}")
except ImportError:
    print("FastAPI not found")
