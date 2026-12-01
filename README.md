# Burp Suite Custom Date Extension

A Python (Jython) extension for **Burp Suite Professional** that allows penetration testers to modify HTTP response `Date` headers by applying a user-defined date while preserving the original time returned by the target application.

The extension prompts the user to enter a custom date when loaded and automatically modifies matching HTTP response headers.

## Features

- **Custom Date Input:** Prompts the user to specify a date in `DD-MM-YYYY` format.
- **Target Time Preservation:** Retains the original `HH:MM:SS GMT` value from the target server's response.
- **Automatic Weekday Calculation:** Calculates the correct weekday for the selected date.
- **HTTP Response Modification:** Replaces the date portion of existing HTTP `Date` headers.
- **Burp Suite Integration:** Uses Burp's legacy Extender API and HTTP listener.
- **Jython Support:** Written in Python 2.7-compatible syntax for Jython.

## Example

**Original HTTP response:**

```http
HTTP/1.1 200 OK
Date: Tue, 01 Dec 2026 08:15:32 GMT
Content-Type: application/json
```

**User-defined date:**

```text
15-11-2025
```

**Modified HTTP response:**

```http
HTTP/1.1 200 OK
Date: Sat, 15 Nov 2025 08:15:32 GMT
Content-Type: application/json
```

The date is modified while the original target server time remains unchanged.

## Requirements

- Burp Suite Professional
- Java Runtime Environment supported by your Burp version
- Jython Standalone 2.7.3
- Python extension support through Burp's legacy Extender API

## Installation

### 1. Download Jython

Download the Jython Standalone JAR:

https://www.jython.org/download

### 2. Configure Jython in Burp Suite

1. Open Burp Suite.
2. Navigate to **Settings → Extensions → Python Environment**.
3. Configure the location of the Jython Standalone JAR.
4. Save the configuration.

### 3. Load the Extension

1. Navigate to **Extensions → Installed**.
2. Click **Add**.
3. Select Python as the extension type.
4. Browse and select `burp_custom_date.py`.
5. Click Next/Load.

### 4. Configure the Date

When the extension loads, a popup asks you to enter the date.

Example:

```text
15-11-2025
```

The extension will use this date for subsequent HTTP responses containing a valid Date header.

## Usage

1. Start Burp Suite.
2. Load the extension.
3. Enter your desired date.
4. Browse or test the target application.
5. Inspect the modified HTTP responses.

## Important Notes

- The extension modifies HTTP responses processed by Burp; it does not change the target server's actual system date or time.
- Only existing valid HTTP Date headers are modified.
- The original server time is preserved in GMT.
- Responses without a Date header are left unchanged.
- The extension uses Burp's legacy Python/Jython Extender API.
- Tool coverage depends on whether the relevant Burp component invokes the registered HTTP listener.

## Troubleshooting

### Failed to open Jython JAR file

If Burp reports:

```text
java.lang.Exception: Failed to open Jython JAR file
```

Check the following:

1. Verify that the Jython Standalone JAR was downloaded correctly.
2. Confirm that the configured JAR path is accessible.
3. Test the JAR using:

```powershell
java -jar jython-standalone-2.7.3.jar --version
```

4. Reconfigure the Jython path in Burp Suite.
5. Restart Burp Suite.

## Disclaimer

This extension is intended for authorized security testing, application debugging, and controlled testing environments.

Modifying HTTP response headers may affect application behavior, caching, date validation, and security testing results. Always ensure that testing is performed with appropriate authorization.

## Author

Security Research / VAPT Community

## License

MIT License
