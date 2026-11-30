# Network Traffic Analysis Using Python

## About the Project
A beginner-friendly cybersecurity project that analyses network traffic data using Python, Pandas, NumPy, and Matplotlib.

This project explores network protocols, calculates traffic statistics, and visualizes network traffic patterns using a synthetic dataset.

## Objectives
- Analyse TCP, UDP, and ICMP protocols.
- Calculate packet and byte statistics.
- Understand network traffic distributions.
- Identify records exceeding a selected packet-count threshold.
- Generate statistical summaries and visualizations.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Google Colab

## Project Structure
```text
network-traffic-analysis-python/
│
├── network_traffic_sample.csv
├── network_traffic_analysis.py
├── analysis_report.txt
├── protocol_summary.csv
└── README.md
```

## Key Analysis
The project calculates:
- Total traffic records
- Average packet count
- Total bytes transferred
- Protocol-wise traffic distribution
- Protocol-wise statistical summaries

## Project Screenshots

### 1. Dataset Overview
![Dataset](screenshots/dataset.png)

### 2. Protocol Analysis
![Protocol Analysis](screenshots/analysis.png)

### 3. Network Traffic Visualization
![Protocol Chart](screenshots/protocol_chart.png)

## Dataset
The project currently uses a small synthetic dataset created for learning and experimentation.

**Note:** This dataset does not represent real network activity and is not suitable for validating intrusion detection systems.

## How to Run

1. Clone the repository.
2. Install the required libraries:
   `pip install pandas numpy matplotlib`
3. Run the Python program:
   `python network_traffic_analysis.py`

## Future Improvements
- Explore publicly available cybersecurity datasets.
- Implement statistical anomaly detection.
- Add more advanced visualizations.
- Compare traffic patterns across datasets.

## Author
Jaichandran P.

GitHub: https://github.com/jaichandran608
