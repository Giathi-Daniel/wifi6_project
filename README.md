# WiFi6 Project - COMP714 OMNeT++ Assignment

This project simulates Wi-Fi 6 (802.11ax) network scenarios using OMNeT++ and the INET Framework. It includes configurable parameters for advanced Wi-Fi 6 features and supports multiple network topologies.

## Project Structure

- **.ini files**: Simulation configuration files for different scenarios.
- **.ned files**: Network topology descriptions.
- **README_WiFi6_Config.md**: Details on Wi-Fi 6-specific parameters.
- **README_WIFI6.md**: Main project overview, parameter details, and usage examples.
- **.cpp/.h files**: Source code for any custom modules (if present).

## Requirements

- OMNeT++ version 6.2.0 or compatible
- INET Framework (tested with INET 4.5)

## Getting Started

1. Open the project in OMNeT++ IDE or your preferred editor.
2. Build the project using the provided Makefile.
3. Select and run a scenario (`omnetpp_scenario2.ini` to `omnetpp_scenario5.ini`) to test Wi-Fi 6 features.

## Wi-Fi 6 Parameter Details

You can enable or configure the following Wi-Fi 6 features in your `.ini` scenario files:

| Parameter         | Description                              | Example Value      |
|-------------------|------------------------------------------|--------------------|
| `enableOFDMA`     | Enable/disable OFDMA support             | `true` / `false`   |
| `enableMUMIMO`    | Enable/disable MU-MIMO support           | `true` / `false`   |
| `bssColor`        | Set BSS color for spatial reuse          | `5`                |
| `enableTWT`       | Enable/disable Target Wake Time          | `true` / `false`   |
| `axDataRates`     | Configure Wi-Fi 6 data rates (Mbps)      | `600,1200,2400`    |

## Example: Enabling Wi-Fi 6 Features in a Scenario

Add the following lines to your desired `.ini` file under the relevant module (e.g., `*.wlan[0].radio`):

```
*.wlan[0].radio.enableOFDMA = true
*.wlan[0].radio.enableMUMIMO = true
*.wlan[0].radio.bssColor = 5
*.wlan[0].radio.enableTWT = true
*.wlan[0].radio.axDataRates = "600,1200,2400"
```

## Running Simulations

You can run simulations via the OMNeT++ IDE or command line:

```sh
./wifi6_project.exe -f omnetpp_scenario2.ini -c General
```

## Notes

- Modify `.ini` files to experiment with different Wi-Fi 6 features and network setups.
- Use the provided Python scripts for result analysis and plotting.
- Refer to `README_WiFi6_Config.md` for more parameter usage details.

