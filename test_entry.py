from pathlib import Path

artwork = Path(__file__).with_name("artwork.jpg")
assert artwork.is_file(), "Missing artwork.jpg"
assert 1000 <= artwork.stat().st_size <= 1048576, "Invalid artwork.jpg size"
print("OK")
