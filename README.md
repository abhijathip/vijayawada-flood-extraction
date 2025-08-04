Flood Layer Extraction using Sentinel-1 Data

Case Study: Vijayawada and Surrounding Region

1. Introduction
Floods are among the most frequent and devastating natural disasters, causing significant socio-economic and environmental damage. Accurate and timely flood mapping is critical for effective disaster response and mitigation. Synthetic Aperture Radar (SAR) data, such as Sentinel-1 imagery, offers the advantage of cloud-penetrating capabilities, making it suitable for flood monitoring even under adverse weather conditions than optical data such as Sentinel 2. This study utilizes Sentinel 1 data to extract flood layers using pre- and post-flood images for the Vijayawada region.
2. Study Area
Vijayawada and its surrounding region in the Krishna River Basin, Andhra Pradesh, India is taken as the study area. This region is frequently affected by seasonal flooding due to its proximity to the Krishna River and heavy monsoon rains. The area is characterized by dense population, agricultural activity, and urban and rural settlements, making it crucial to monitor flood impacts accurately.
In early September 2024, Vijayawada, a city in Andhra Pradesh, India, experienced severe flooding triggered by exceptionally heavy rainfall that began on 31 August 2024. The floods resulted in at least 35 deaths in NTR district and significantly impacted approximately 270,000 people in Vijayawada alone. The disaster was characterized by over 29 cm (11 in) of rainfall in a single day, which overwhelmed the Krishna River and Budameru Rivulet. The flooding caused extensive damage to infrastructure, homes, and agricultural land. The extreme rainfall caused catastrophic flooding, severely damaging infrastructure, homes, and agricultural land.

3. Software’s and Data Used

The flood analysis workflow involved the following software tools and datasets:

•	Google Earth Engine (GEE): For downloading Sentinel-1 VH imagery (pre- and post-flood).
•	Python: For flood layer extraction, using libraries such as Rasterio, NumPy and Matplotlib.
•	QGIS: For visualization and further spatial analysis.
•	Data:
  • Sentinel-1 SAR VH polarization images (Level-1 GRD).
  • Pre-flood image: [20 August 2024]
  • Post-flood image: [01 September 2024] Both descending pass.

4. Methodology

The flood layer extraction process consisted of the following steps:
1. Data Preparation
   Data has been downloaded (pre- and post-flood VH images) using GEE, The code will take the flood date and area of interest as shape file. 
2. Image Processing in Python
   Read raster data using Rasterio library and computed the difference image (Post - Pre), the used threshold was 3.5 after trial and error method. The user can tweak threshold in accordance with his/her discretion.
3. Flood Detection
   The applied threshold on difference values will generate inundation map (e.g., ΔVH < -2 dB). The final layer is a binary flood mask which includes flood and non flood region.
4. Post-Processing
   Removed small speckles which is less than 10 pixels using a sieve filter and exported the final flood mask as GeoTIFF.
5. Results and Discussion
The final flood map clearly highlighted areas along the Krishna River and low-lying regions in and around Vijayawada as inundated. The change in VH backscatter effectively captured flooded zones appeared as darker in post-flood imagery due to reduced surface roughness and increased coverage.
The results validated the utility of Sentinel-1 VH imagery for rapid flood mapping, especially when optical data is unavailable due to cloud cover. Limitations include sensitivity to vegetation and urban structures and availability of data as Sentinel 1 revisit time is 12 days which may result in underestimation or misclassification. Further improvement can be achieved by integrating VV polarization or optical imagery when available.
