# Century21 Real Estate Web Scraper

A Python-based web scraping tool designed to extract real estate listing data from Century21.com. This project implements a two-phase scraping approach: first collecting property listing URLs, then efficiently scraping detailed property information using multiple browser tabs for optimal performance.

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [File Structure](#file-structure)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
- [Data Output](#data-output)
- [Technical Details](#technical-details)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Project Overview

This web scraper is specifically designed to extract real estate data from Century21.com, one of the largest real estate networks in the United States. The tool addresses the challenge of efficiently scraping large amounts of property data while respecting website performance and avoiding detection.

### Key Features

- **Two-Phase Scraping**: Separates URL collection from detailed data extraction
- **Multi-Tab Processing**: Uses 7 concurrent browser tabs for efficient data collection
- **Anti-Detection Measures**: Implements undetected Chrome driver to avoid bot detection
- **Robust Error Handling**: Includes timeout handling and graceful failure recovery
- **Structured Data Output**: Exports data in clean JSON format for easy analysis

### Design Philosophy

The project follows a simple, straightforward approach that prioritizes:
- **Reliability**: Robust error handling and timeout management
- **Efficiency**: Multi-tab processing to maximize throughput
- **Maintainability**: Clean, readable code with minimal dependencies
- **Simplicity**: Avoids over-engineering while maintaining functionality

## Architecture

The scraper operates in two distinct phases:

### Phase 1: URL Collection
1. Launches Chrome browser with anti-detection settings
2. Navigates to Century21.com and performs location-based search
3. Iterates through search result pages, collecting property listing URLs
4. Saves all collected URLs to `century21_links.json`

### Phase 2: Data Extraction
1. Loads saved URLs from the JSON file
2. Opens multiple browser tabs (7 concurrent tabs)
3. Distributes URLs across tabs for parallel processing
4. Extracts detailed property information from each listing
5. Saves structured data to `century21_data.json`

### System Flow Diagram

```
User Input (Location, Pages)
         ↓
    Phase 1: URL Collection
         ↓
   century21_links.json
         ↓
    Phase 2: Data Extraction
         ↓
   century21_data.json
```

## File Structure

```
Century21/
├── main.py                    # Main scraping script
├── century21_links.json      # Generated: Property listing URLs
├── century21_data.json       # Generated: Scraped property data
├── venv/                     # Python virtual environment
│   ├── pyvenv.cfg           # Virtual environment configuration
│   ├── Scripts/             # Python executables and activation scripts
│   └── Lib/
│       └── site-packages/   # Installed Python packages
└── README.md                # This documentation file
```

### File Descriptions

- **`main.py`**: The core scraping application containing both phases of the scraping process
- **`century21_links.json`**: JSON array containing all collected property listing URLs
- **`century21_data.json`**: JSON array containing detailed property information for each listing
- **`venv/`**: Python virtual environment containing all project dependencies

## Installation and Setup

### Prerequisites

- Python 3.13.3 (as configured in the virtual environment)
- Google Chrome browser installed on the system
- Windows 10/11 (based on the current environment)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```bash
   # If using git
   git clone <repository-url>
   cd Century21
   
   # Or simply download and extract the project files
   ```

2. **Activate the Virtual Environment**
   ```bash
   # On Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   
   # On Windows (Command Prompt)
   .\venv\Scripts\activate.bat
   ```

3. **Install Required Dependencies**
   ```bash
   pip install setuptools
   pip install undetected-chromedriver selenium
   ```

   **Note**: The `setuptools` package is required to resolve the `distutils` dependency issue that occurs with Python 3.12+.

4. **Verify Installation**
   ```bash
   python main.py
   ```

### Environment Configuration

The project uses a Python virtual environment with the following configuration:
- **Python Version**: 3.13.3
- **Virtual Environment**: Isolated from system packages
- **Dependencies**: Managed through pip

## Usage

### Basic Usage

1. **Run the Scraper**
   ```bash
   python main.py
   ```

2. **Enter Search Parameters**
   - **Location**: Enter the city, state, or area you want to search (e.g., "Dallas, TX")
   - **Number of Pages**: Specify how many search result pages to scrape

3. **Monitor Progress**
   - The script will display progress messages for each phase
   - URL collection progress shows pages processed and links found
   - Data extraction shows properties scraped with current/total counts

### Example Session

```
Enter a location to search for homes: Dallas, TX
How many pages do you want to scrape: 3
Searching for: Dallas, TX
Page 1: Found 20 listings
Page 2: Found 20 listings
Page 3: Found 15 listings

Total links scraped: 55
Saved 55 links to century21_links.json

[1/55] Scraped https://www.century21.com/property/...
[2/55] Scraped https://www.century21.com/property/...
...
Scraped 55 properties. Data saved to century21_data.json
```

### Advanced Usage

The script can be modified to:
- Change the number of concurrent tabs (modify `tab_count` variable)
- Adjust timeout values for different network conditions
- Modify CSS selectors if Century21.com updates their page structure
- Add additional data fields to extract

## Data Output

### URL Collection Output (`century21_links.json`)

```json
[
  "https://www.century21.com/property/218-n-texas-boulevard-103-denton-tx-76201-REN034659223",
  "https://www.century21.com/property/218-n-texas-boulevard-105-denton-tx-76201-REN034659230",
  ...
]
```

### Property Data Output (`century21_data.json`)

```json
[
  {
    "url": "https://www.century21.com/property/218-n-texas-boulevard-103-denton-tx-76201-REN034659223",
    "price": "$172,900",
    "specs": "2 beds • 2 baths • 955 sqft",
    "estimated_payment": "$ 861",
    "features": {
      "Age": "31-40 Years Old",
      "Appliances": "Dishwasher, Dryer, Garbage Disposer, Microwave, Range, Refrigerator, Washer",
      "Architecture Style": "Other",
      "Lot Size": "1.73 Acres"
    }
  }
]
```

### Data Fields

Each property record contains:
- **`url`**: Direct link to the property listing
- **`price`**: Listed property price
- **`specs`**: Basic specifications (bedrooms, bathrooms, square footage)
- **`estimated_payment`**: Estimated monthly payment
- **`features`**: Detailed property features and characteristics

## Technical Details

### Dependencies

- **`undetected_chromedriver`**: Chrome WebDriver that bypasses bot detection
- **`selenium`**: Web browser automation framework
- **`json`**: Built-in Python module for JSON data handling
- **`time`**: Built-in Python module for timing and delays

### Browser Configuration

The scraper uses Chrome with the following options:
- `--start-maximized`: Opens browser in maximized window
- `--disable-blink-features=AutomationControlled`: Hides automation indicators

### Performance Characteristics

- **Concurrent Processing**: 7 browser tabs for parallel data extraction
- **Request Throttling**: 1.5-second delay between requests to avoid overwhelming the server
- **Timeout Handling**: 20-second timeout for page loads and element detection
- **Memory Management**: Proper browser cleanup after completion

### Error Handling

The scraper includes comprehensive error handling:
- **TimeoutException**: Handles slow-loading pages and missing elements
- **StaleElementReferenceException**: Manages dynamic page content
- **Graceful Degradation**: Continues processing even if individual properties fail

## Troubleshooting

### Common Issues

#### 1. ModuleNotFoundError: No module named 'undetected_chromedriver'
**Solution**: Install the missing dependency
```bash
pip install undetected-chromedriver
```

#### 2. ModuleNotFoundError: No module named 'distutils'
**Solution**: Install setuptools (required for Python 3.12+)
```bash
pip install setuptools
```

#### 3. ChromeDriver Issues
**Symptoms**: Browser fails to launch or crashes
**Solutions**:
- Ensure Google Chrome is installed
- Update Chrome to the latest version
- Check if ChromeDriver is compatible with your Chrome version

#### 4. Timeout Errors
**Symptoms**: "Timed out loading listings" messages
**Solutions**:
- Check internet connection
- Increase timeout values in the code
- Try running during off-peak hours

#### 5. Empty Results
**Symptoms**: No data collected or empty JSON files
**Solutions**:
- Verify the search location exists on Century21.com
- Check if the website structure has changed
- Ensure CSS selectors are still valid

### Debugging Tips

1. **Enable Verbose Logging**: Add print statements to track execution flow
2. **Test with Single Page**: Set `num_pages = 1` for initial testing
3. **Check Network**: Monitor network requests in Chrome DevTools
4. **Validate Selectors**: Use browser console to test CSS selectors

### Performance Optimization

- **Adjust Tab Count**: Modify `tab_count` based on your system's capabilities
- **Tune Delays**: Adjust `time.sleep()` values for optimal performance
- **Monitor Resources**: Watch CPU and memory usage during execution

## Contributing

### Development Workflow

1. **Fork the Repository**: Create your own copy of the project
2. **Create Feature Branch**: Use descriptive branch names (e.g., `feature/add-data-validation`)
3. **Make Changes**: Implement your improvements or fixes
4. **Test Thoroughly**: Ensure the scraper works with various locations and page counts
5. **Submit Pull Request**: Provide clear description of changes

### Code Style Guidelines

- **Simplicity First**: Prefer simple, readable solutions over complex ones
- **Minimal Dependencies**: Avoid adding unnecessary packages
- **Clear Comments**: Document complex logic and important decisions
- **Error Handling**: Always include appropriate error handling

### Testing Protocol

Before submitting changes:
1. Test with different locations (cities, states, zip codes)
2. Test with various page counts (1, 5, 10+ pages)
3. Verify data quality and completeness
4. Check for memory leaks or performance issues

### Areas for Improvement

- **Data Validation**: Add validation for scraped data fields
- **Configuration File**: Externalize settings (timeouts, tab count, etc.)
- **Logging**: Implement proper logging instead of print statements
- **Database Integration**: Add option to store data in database
- **GUI Interface**: Create user-friendly interface for non-technical users

## License

This project is provided as-is for educational and research purposes. Please ensure compliance with Century21.com's Terms of Service and robots.txt when using this scraper. Users are responsible for respecting website policies and rate limits.

### Important Legal Notice

- **Terms of Service**: Always review and comply with Century21.com's Terms of Service
- **Rate Limiting**: Use reasonable delays between requests
- **Data Usage**: Respect any restrictions on data usage and redistribution
- **Commercial Use**: Verify licensing requirements for commercial applications

### Credits and Acknowledgments

- **Century21.com**: For providing the real estate data platform
- **Selenium Project**: For the web automation framework
- **Undetected ChromeDriver**: For anti-detection capabilities
- **Python Community**: For the robust ecosystem of web scraping tools

---

**Last Updated**: January 2025  
**Python Version**: 3.13.3  
**Dependencies**: undetected-chromedriver, selenium, setuptools
