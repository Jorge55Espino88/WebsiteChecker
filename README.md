# Automated Website Uptime Monitor 🌐

A production-grade, asynchronous-ready Website Uptime Monitor built in Python. This utility parses batch target destinations via localized data sheets, spoofs browser connection headers to bypass basic CDN scrap blocks, and translates network diagnostics using optimized low-overhead mapping.

## 🚀 Key Features

* **High-Performance Status Mapping:** Replaces traditional iterative loops with direct enumeration mappings via the native `HTTPStatus` standard library, reducing lookups from $O(N)$ to $O(1)$ efficiency.
* **Defensive CSV Parsing:** Implements array boundary checks during data-stream reads, preventing common `IndexError` runtime crashes triggered by trailing whitespaces or broken rows.
* **Network Timeout & Fail-Safe Controls:** Integrates explicit connection thresholds (`timeout=10`) inside `requests` pipelines to prevent infinite socket hangs on unresponsive network hosts.
* **User-Agent Spoofing:** Integrates the `fake_useragent` engine to dynamically generate real-world browser footprints, reducing systemic request drops caused by automated bot mitigation filters.

## 🛠️ Technical Stack

* **Language:** Python 3.x
* **External Libraries:** `requests`, `fake_useragent`
* **Core Modules:** `csv`, `http` (Standard Library)
* **Concepts:** HTTP Status Protocols, Defensive File I/O, Network Exception Handling.

## 📦 Installation & Execution

1. Clone this repository:
   git clone [https://github.com/YOUR_USERNAME/uptime-monitor.git](https://github.com/YOUR_USERNAME/uptime-monitor.git)
2. Navigate to the project folder:
    cd uptime-monitor
3. Install dependencies:
    pip install requests fake-useragent
4. Create a websites.csv file in the root directory following this format:
    Google,google.com
GitHub,[https://github.com](https://github.com)
BrokenSite,[http://thisdomainisdown.xyz](http://thisdomainisdown.xyz)
5. Run the script
python main.py
