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

network-traffic-analysis-python/
│
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
│
├── network_traffic_analysis.py
├── network_traffic_sample.csv
├── protocol_summary.csv
├── analysis_report.txt
│
├── dataset.png
├── analysis.png
└── protocol_chart.png

## Key Analysis
The project calculates:
- Total traffic records
- Average packet count
- Total bytes transferred
- Protocol-wise traffic distribution
- Protocol-wise statistical summaries

## Project Screenshots

### 1. Dataset Overview
![Dataset](dataset.png)

### 2. Protocol Analysis
![Protocol Analysis](analysis.png)

### 3. Network Traffic Visualization
![Protocol Chart](protocol_chart.png)

## Dataset
The project currently uses a small synthetic dataset created for learning and experimentation.

**Note:** This dataset does not represent real network activity and is not suitable for validating intrusion detection systems.

## How to Run

1. Clone the repository.
2. Install the required libraries:
   `pip install pandas numpy matplotlib`
3. Run the Python program:
   `python network_traffic_analysis.py`

## Conclusion

This project demonstrates basic network traffic analysis using Python, Pandas, and Matplotlib.

The analysis includes:
- Total network traffic records and bytes.
- Average packet count.
- Protocol distribution (TCP, UDP, ICMP).
- Identification of records with more than 25 packets.
- Protocol-wise summary exported to CSV.
- Automatic protocol distribution chart generation.

## Limitations

- The project uses a small synthetic dataset.
- The analysis does not use live network traffic.
- The threshold of 25 packets is an example, not a validated security rule.
- This project is for learning data analysis and does not function as a real intrusion detection system.

## Future Improvements

- Analyze larger datasets.
- Explore real, authorized network traffic datasets.
- Add more data visualizations.
- Explore basic anomaly detection techniques.

## Author
Jaichandran P.

GitHub: https://github.com/jaichandran608
