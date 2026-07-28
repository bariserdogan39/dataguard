# 🛡️ DataGuard — Network Log Analysis Tool

A network intrusion log analysis tool built with Python. Two versions are provided: one using **pandas** for high-level data analysis, and one using **pure Python (csv + collections)** for a lightweight, dependency-free approach.

---

## 📁 Project Structure

```
dataguard_project/
├── pandas_analysis.py          # Pandas-based analysis
├── analysis.py                 # Pure Python analysis
├── requirements.txt            # Python dependencies
└── README.md
```

---

## 🚀 Features

- Detects intrusion records from network logs (`Intrusion == 1`)
- Finds the **Top 5 attacker IPs** by frequency
- Finds the **Top 3 targeted ports** by frequency
- Exports results to a structured `write.json` file

---

## 🔧 Requirements

### For `pandas_analysis.py`
```bash
pip install -r requirements.txt
```

### For `analysis.py`
No external dependencies — uses only Python standard library (`csv`, `collections`, `json`, `argparse`).

---

## 💻 Usage

### Pandas version
```bash
python pandas_analysis.py --file your_log_file.csv
```

### Pure Python version
```bash
python analysis.py --file your_log_file.csv
```

---

## 📊 Output

Both scripts generate a `write.json` file with the following structure:

```json
{
    "Top_5_IPs": {
        "192.168.1.10": 120,
        "10.0.0.5": 98
    },
    "Top_3_ports": {
        "443": 210,
        "80": 155,
        "22": 89
    }
}
```

---

## 📂 Data

CSV dosyası repoya dahil edilmemiştir. Kendi log dosyanı sağlamalısın. Beklenen format:

| Column       | Description               |
|--------------|---------------------------|
| `Source_IP`  | Attacker's IP address     |
| `Port`       | Targeted port number      |
| `Intrusion`  | 1 = intrusion, 0 = normal |

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## 📄 License

[MIT](https://choosealicense.com/licenses/mit/)