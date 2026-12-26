import tkintermapview

# Create OfflineLoader instance
loader = tkintermapview.OfflineLoader(path="offline_tiles.db")

# Top-Left and Bottom-Right bounding box coordinates
top_left = (18.0, 83.0)
bottom_right = (17.0, 84.0)

# Pass values as positional arguments: (top_left, bottom_right, min_zoom, max_zoom)
loader.save_offline_tiles(top_left, bottom_right, 1, 12)

print("✅ Offline tiles downloaded and saved to offline_tiles.db successfully!")