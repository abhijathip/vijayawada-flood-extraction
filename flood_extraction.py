# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 17:10:13 2025

@author: abhijath.ip
"""

import rasterio
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage
from rasterio.features import sieve
from rasterio.enums import Resampling

# --------------- INPUT FILES (EDIT PATHS) ----------------- #
pre_flood_path = r'C:\Users\abhijath.ip\Desktop\GE\aoi_20240820_desc.tif'
post_flood_path = r'C:\Users\abhijath.ip\Desktop\GE\aoi_20240901_desc.tif'
output_mask_path = 'flood_extent_mask_sieved.tif'

# --------------- LOAD IMAGES ----------------- #
with rasterio.open(pre_flood_path) as pre_src:
    pre = pre_src.read(1).astype('float32')
    profile = pre_src.profile

with rasterio.open(post_flood_path) as post_src:
    post = post_src.read(1).astype('float32')

# --------------- COMPUTE dB DIFFERENCE ----------------- #
vh_diff = pre - post

# --------------- FLOOD DETECTION ----------------- #
# Empirical threshold: drop > 2.5 dB likely indicates flooding
threshold_db = 2.5
initial_mask = (vh_diff > threshold_db).astype(np.uint8)

# --------------- SIEVE: REMOVE PATCHES < 10 PIXELS ----------------- #
# This will remove noisy small blobs (islands of flood pixels)
structure = np.ones((3, 3), dtype=np.int8)  # 8-connectivity
labeled_array, num_features = ndimage.label(initial_mask, structure=structure)
pixel_count = np.bincount(labeled_array.ravel())
mask_size = 10

# Create sieved mask: keep only regions with ≥ 10 pixels
sieved_mask = np.where(pixel_count[labeled_array] >= mask_size, 1, 0).astype(np.uint8)

# --------------- SAVE OUTPUT ----------------- #
profile.update(dtype=rasterio.uint8, count=1)

with rasterio.open(output_mask_path, 'w', **profile) as dst:
    dst.write(sieved_mask, 1)

print("✅ Flood mask (sieved) saved to:", output_mask_path)

# --------------- OPTIONAL: VISUALIZE ----------------- #
plt.figure(figsize=(12, 4))
plt.subplot(1, 3, 1)
plt.title("Pre-flood VH")
plt.imshow(pre, cmap='gray')
plt.colorbar()

plt.subplot(1, 3, 2)
plt.title("Post-flood VH")
plt.imshow(post, cmap='gray')
plt.colorbar()

plt.subplot(1, 3, 3)
plt.title("Flood Mask (Sieved ≥10 px)")
plt.imshow(sieved_mask, cmap='Blues')
plt.colorbar()

plt.tight_layout()
plt.show()